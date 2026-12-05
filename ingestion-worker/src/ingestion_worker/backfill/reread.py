"""The Backfill Tool's `reread` flow (issue #79, rules RR-1..RR-10 in
aidlc-docs/construction/plans/issue-79-gxs-pockets-triage-and-plan.md): re-read the stored statements of ONE bank with
the current extraction, keeping the owner's manual corrections.

`run` re-reads only statements that have no account sections yet (WR-53). When the extraction itself improves --
issue #79: every GXS pocket had been folded into the main account -- statements that were converted already must be
read again. This is `run`'s flow with a different choice of statements, and the same safety rails, in order:

    pre-flight -> scope -> PDF located in Drive BY CONTENT -> dry run -> sample read -> verified backup
    -> typed confirmation -> one-transaction wipe -> the wiped rows' vectors deleted -> ordinary re-ingest

Nothing is changed before the backup is verified AND the operator has typed the confirmation. A statement whose PDF
cannot be found in Drive with the same content is never wiped, because it could never be re-created. Afterwards
`finish --backup <folder>` re-applies the manual corrections and writes the report, exactly as after `run`.
"""

import logging
import time
from collections import defaultdict
from collections.abc import Callable
from contextlib import AbstractContextManager
from dataclasses import dataclass, field
from datetime import datetime

from sqlalchemy import Connection, text
from sqlalchemy.orm import Session

from ingestion_worker.accounts.normalize import (
    bank_key,
    identifier_is_a_name,
    normalize_identifier,
)
from ingestion_worker.backfill import duplicates as backfill_duplicates
from ingestion_worker.backfill import export
from ingestion_worker.backfill.service import (
    BackfillRefused,
    list_drive_pdfs,
    pre_flight,
    scoped_counts,
    start_reingest_run,
)
from ingestion_worker.backfill.tables import BACKED_UP_TABLES, REREAD_FOLDER_PREFIX
from ingestion_worker.clients import drive_client
from ingestion_worker.clients.drive_client import DriveFileRef
from ingestion_worker.duplicate_detection.service import compute_file_hash
from ingestion_worker.duplicates.cascade import delete_statements
from ingestion_worker.embedding import vector_store
from ingestion_worker.extraction import service as extraction
from ingestion_worker.orchestrator import pipeline

logger = logging.getLogger(__name__)

VECTOR_DELETE_BATCH = 500
VECTOR_DELETE_ATTEMPTS = 3
_REASON_LIMIT = 300  # a model error can carry a long JSON body; the operator needs its start, not all of it


@dataclass(frozen=True)
class LocatedStatement:
    """A chosen statement whose PDF is in the Drive folder now, with the same content (RR-2)."""

    statement_id: str
    bank_name: str
    content_hash: str
    processed_at: datetime
    file: DriveFileRef


@dataclass
class RereadPlan:
    bank: str
    located: list[LocatedStatement]
    kept_missing_pdf: list[dict]
    counts: dict[str, int]
    drive_pdf_count: int
    skip_plan: backfill_duplicates.SkipPlan = field(default_factory=backfill_duplicates.SkipPlan)

    @property
    def statement_ids(self) -> list[str]:
        return [s.statement_id for s in self.located]


@dataclass
class RereadOutcome:
    dry_run: bool
    backup_folder: str | None = None
    deleted: dict[str, int] = field(default_factory=dict)
    vectors_deleted: bool | None = None
    reingest_run_id: str | None = None
    not_recreated: list[dict] = field(default_factory=list)


def choose_statements(db: Session, bank: str, statement_ids: list[str] | None = None) -> list:
    """RR-1: every stored statement of `bank` (by bank key), oldest ingestion first, optionally narrowed."""
    key = bank_key(bank)
    rows = db.execute(
        text(
            "SELECT id::text AS id, drive_file_id, pdf_content_hash, bank_name, processed_at "
            "FROM bank_statements ORDER BY processed_at, id"
        )
    ).all()
    chosen = [r for r in rows if r.bank_name is not None and bank_key(r.bank_name) == key]
    if not chosen:
        raise BackfillRefused(f"no stored statement is from a bank matching {bank!r}; nothing was changed")
    if statement_ids:
        wanted = {s.strip().lower() for s in statement_ids}
        outside = sorted(wanted - {r.id for r in chosen})
        if outside:
            raise BackfillRefused(f"not statements of {bank!r}: {', '.join(outside)}; nothing was changed")
        chosen = [r for r in chosen if r.id in wanted]
    return chosen


def locate_pdfs(db: Session, chosen: list, drive_files: list[DriveFileRef]) -> tuple[list[LocatedStatement], list[dict]]:
    """RR-2: find each statement's PDF in the Drive folder and prove it by content. Returns (located, kept)."""
    in_folder = {f.id: f for f in drive_files}
    recorded: dict[str, list[str]] = defaultdict(list)
    for row in db.execute(
        text(
            "SELECT bank_statement_id::text AS statement_id, drive_file_id FROM ingestion_run_files "
            "WHERE bank_statement_id = ANY(CAST(:ids AS uuid[])) ORDER BY processed_at DESC, id"
        ),
        {"ids": [r.id for r in chosen]},
    ):
        recorded[row.statement_id].append(row.drive_file_id)

    located: list[LocatedStatement] = []
    kept: list[dict] = []
    for row in chosen:
        found = None
        for drive_id in dict.fromkeys([row.drive_file_id, *recorded[row.id]]):
            ref = in_folder.get(drive_id)
            if ref is None:
                continue
            try:
                content = drive_client.download_file(db, ref)
            except Exception as exc:  # any Drive failure stops the command before it changes anything
                raise BackfillRefused(f"could not download {ref.name} from Drive ({exc}); nothing was changed") from exc
            if compute_file_hash(content) == row.pdf_content_hash:
                found = ref
                break
        if found is None:
            kept.append({"id": row.id, "drive_file_id": row.drive_file_id, "bank_name": row.bank_name})
        else:
            located.append(LocatedStatement(row.id, row.bank_name, row.pdf_content_hash, row.processed_at, found))
    return located, kept


def plan_reread(db: Session, *, bank: str, statement_ids: list[str] | None, drive_files: list[DriveFileRef]) -> RereadPlan:
    located, kept = locate_pdfs(db, choose_statements(db, bank, statement_ids), drive_files)
    ids = [s.statement_id for s in located]
    return RereadPlan(
        bank=bank,
        located=located,
        kept_missing_pdf=kept,
        counts=scoped_counts(db, ids),
        drive_pdf_count=len(drive_files),
        skip_plan=backfill_duplicates.plan_skips(db, ids),
    )


def render_plan(plan: RereadPlan) -> str:
    c = plan.counts
    lines = [
        f"DRY RUN for re-reading the statements of {plan.bank!r} -- nothing has been changed.",
        f"  Statements that would be wiped and read again: {c['statements']}",
        f"  Transactions in them: {c['transactions']} (of which {c['manual_corrections']} manual category corrections, "
        "re-applied by `finish`; every other category is decided afresh)",
        "  Rows that depend on those transactions and would be DISCARDED:",
        f"    recategorization jobs: {c['recategorization_jobs']}",
        f"    recategorization proposals: {c['recategorization_proposals']}",
        f"    categorization disagreements: {c['categorization_disagreements']}",
        f"    recurring-payment matches: {c['recurring_payment_matches']} (re-derived by ingestion where they still apply)",
        f"  Statements KEPT because their PDF is not in Drive with the same content: {len(plan.kept_missing_pdf)}",
        f"  PDFs currently in the Drive folder: {plan.drive_pdf_count}",
    ]
    for kept in plan.kept_missing_pdf:
        lines.append(f"    kept: statement {kept['id']} (stored Drive file {kept['drive_file_id']})")
    lines += [f"    to re-read: {s.file.name}" for s in plan.located]
    lines += backfill_duplicates.render_plan(plan.skip_plan)
    return "\n".join(lines)


def _shown_name(identifier: str | None) -> str:
    """RR-4 (amended for WR-72): a pocket's whole name, so the owner can see whether two pockets kept their names apart;
    an account number's last four characters only."""
    if not identifier:
        return "(none)"
    return identifier if identifier_is_a_name(normalize_identifier(identifier) or "") else identifier[-4:]


def sample_read(db: Session, plan: RereadPlan) -> str:
    """RR-4: read the most recently ingested located statement with the current extraction; refuse if it fails."""
    sample = max(plan.located, key=lambda s: (s.processed_at, s.statement_id))
    result = extraction.extract_statement(drive_client.download_file(db, sample.file))
    if isinstance(result, extraction.ExtractionFailure):
        raise BackfillRefused(
            f"the sample read of {sample.file.name} failed, so nothing was changed: {result.reason[:_REASON_LIMIT]}"
        )
    if isinstance(result, extraction.NoActivity):
        return f"Sample read of {sample.file.name}: read, with no transactions on it."
    names = [_shown_name(s.account_identifier) for s in result.sections]
    return (
        f"Sample read of {sample.file.name}: {len(result.sections)} account(s) {names}, "
        f"{len(result.transactions)} transaction(s). Check this looks right before you confirm."
    )


def delete_vectors(transaction_ids: list[str], *, sleep: Callable[[float], None] = time.sleep) -> bool:
    """RR-8: delete only these transactions' search vectors, in batches, retrying each batch."""
    for start in range(0, len(transaction_ids), VECTOR_DELETE_BATCH):
        batch = transaction_ids[start:start + VECTOR_DELETE_BATCH]
        for attempt in range(1, VECTOR_DELETE_ATTEMPTS + 1):
            if vector_store.delete_embeddings(vector_store.TRANSACTIONS_COLLECTION, batch):
                break
            if attempt == VECTOR_DELETE_ATTEMPTS:
                return False
            sleep(2.0 * attempt)
    return True


def not_recreated(db: Session, plan: RereadPlan, run_id: str) -> list[dict]:
    """RR-9: every located statement whose content is not stored again after the re-ingest, with what the run recorded."""
    missing = []
    for s in plan.located:
        if db.execute(text("SELECT 1 FROM bank_statements WHERE pdf_content_hash = :h"), {"h": s.content_hash}).first():
            continue
        recorded = db.execute(
            text(
                "SELECT outcome::text AS outcome, coalesce(failure_reason, skip_reason) AS reason FROM ingestion_run_files "
                "WHERE ingestion_run_id = :r AND drive_file_id = :d ORDER BY processed_at DESC LIMIT 1"
            ),
            {"r": run_id, "d": s.file.id},
        ).first()
        missing.append(
            {
                "file": s.file.name,
                "outcome": recorded.outcome if recorded else "not seen by the run",
                "reason": ((recorded.reason or "") if recorded else "")[:_REASON_LIMIT],
            }
        )
    return missing


def run_reread(
    db: Session,
    *,
    bank: str,
    statement_ids: list[str] | None = None,
    dry_run: bool = False,
    snapshot: Callable[[], AbstractContextManager[Connection]],
    confirm: Callable[[str], str],
    out: Callable[[str], None] = print,
    sleep: Callable[[float], None] = time.sleep,
) -> RereadOutcome:
    """The `reread` command. `snapshot` yields the connection the backup is read from (the CLI gives a REPEATABLE READ
    connection); `confirm` is the typed-confirmation prompt."""
    reasons = pre_flight(db)
    if reasons:
        raise BackfillRefused("refusing to start:\n  - " + "\n  - ".join(reasons))
    plan = plan_reread(db, bank=bank, statement_ids=statement_ids, drive_files=list_drive_pdfs(db))
    out(render_plan(plan))
    if dry_run:
        return RereadOutcome(dry_run=True)
    if not plan.located:
        raise BackfillRefused("none of the chosen statements has its PDF in Drive with the same content; nothing was changed")

    out(sample_read(db, plan))

    ids = plan.statement_ids
    folder_name = export.backup_folder_name(prefix=REREAD_FOLDER_PREFIX)
    with snapshot() as conn:
        artifact = export.build_backup(
            conn,
            extra_manifest={
                "reread_bank": bank,
                "wipe_set_statement_ids": ids,
                "kept_missing_pdf": plan.kept_missing_pdf,
                "dry_run": plan.counts,
                "backed_up_tables": list(BACKED_UP_TABLES),
            },
        )
    location = export.upload_backup(db, artifact, folder_name)
    problems = export.verify_uploaded_backup(db, location, artifact)
    if problems:
        raise BackfillRefused("the backup could not be verified, so NOTHING was wiped:\n  - " + "\n  - ".join(problems))
    out(f"Backup verified by download and checksum: Drive backup folder '{location.folder_name}'.")

    phrase = f"RE-READ {len(ids)} STATEMENTS"
    if confirm(f"To proceed, type exactly: {phrase}\n> ").strip() != phrase:
        raise BackfillRefused("confirmation did not match; NOTHING was wiped.")

    registered = backfill_duplicates.pre_register(db, plan.skip_plan)
    deleted = delete_statements(db, ids)
    expected = plan.counts
    if deleted.counts["bank_statements"] != expected["statements"] or deleted.counts["transactions"] != expected["transactions"]:
        db.rollback()
        raise BackfillRefused(
            f"the wipe deleted {deleted.counts['bank_statements']} statements / {deleted.counts['transactions']} "
            f"transactions but the dry run said {expected['statements']} / {expected['transactions']}; it was rolled back."
        )
    db.commit()
    out(f"Wiped {deleted.counts['bank_statements']} statements and {deleted.counts['transactions']} transactions; "
        f"{registered} probable-duplicate copy(ies) registered to be skipped.")

    vectors_deleted = delete_vectors(deleted.transaction_ids, sleep=sleep)
    out(
        f"Search vectors of the {len(deleted.transaction_ids)} wiped transaction(s) deleted."
        if vectors_deleted
        else "WARNING: some search vectors of the wiped transactions could not be deleted. They are unused and harmless."
    )

    out(f"Re-reading. This reads the {len(ids)} statement(s) again and checks every other PDF in the folder, as an "
        "ordinary ingestion run does.")
    run = start_reingest_run(db)
    pipeline.process_run(db, run, backfill_mode=True)
    db.refresh(run)
    missing = not_recreated(db, plan, str(run.id))
    out(f"Re-read run finished with status '{run.status.value}'.")
    if missing:
        out(f"{len(missing)} statement(s) were NOT read back; the next ingestion run reads them again:")
        out("\n".join(f"  - {m['file']}: {m['outcome']}{': ' + m['reason'] if m['reason'] else ''}" for m in missing))
    out(f"Next: finish --backup {folder_name}")
    return RereadOutcome(False, folder_name, deleted.counts, vectors_deleted, str(run.id), missing)
