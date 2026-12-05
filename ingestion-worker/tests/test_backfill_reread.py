"""The Backfill Tool's `reread` (issue #79, RR-1..RR-10): re-read one bank's ALREADY CONVERTED statements with the
current extraction, end to end against a real PostgreSQL with an in-memory fake Drive. Extraction is mocked at the
model call (replies keyed by the PDF's content, so the order of reads does not matter), as are classification and the
vector store. Every value is synthetic.
"""

import json
from contextlib import nullcontext
from datetime import date, datetime
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest
from backfill_helpers import FakeDrive, add_txn, sha256, txn_json
from sqlalchemy import text
from transactagent_db.models import (
    Account,
    AccountKey,
    AccountType,
    BalanceAnchor,
    BankStatement,
    Category,
    CategorySource,
    IngestionRun,
    IngestionRunFile,
    IngestionRunFileOutcome,
    IngestionRunStatus,
    StatementAccount,
    Transaction,
    User,
)

from ingestion_worker.backfill import corrections, export, report, reread, service
from ingestion_worker.backfill.tables import BACKED_UP_TABLES

OCT, JUL, GONE, OCBC = b"GXS-OCT-PDF", b"GXS-JUL-PDF", b"GXS-GONE-PDF", b"OCBC-PDF"


def _gxs_reply(month: str) -> str:
    """What the fixed prompt now returns for a GXS statement: the main account plus two pockets."""
    day = f"2026-{month}-"
    return json.dumps({
        "bank_name": "GXS Bank", "currency": "SGD", "confidence": "high", "statement_date": f"{day}28",
        "sections": [
            {"account_identifier": "888-123456-7", "account_type": "deposit", "closing_balance": 1.0,
             "closing_balance_date": f"{day}28", "transactions": [txn_json("Interest Earned", f"{day}27", "0.02", "in")]},
            {"account_identifier": "Alpha Boost Pocket", "account_type": "deposit", "closing_balance": 200.0,
             "closing_balance_date": f"{day}28",
             "transactions": [txn_json("Base Interest earned", f"{day}25", "0.05", "in"),
                              txn_json("Base Interest earned", f"{day}26", "0.05", "in")]},
            {"account_identifier": "rainy day fund Boost Pocket", "account_type": "deposit", "closing_balance": 300.0,
             "closing_balance_date": f"{day}28", "transactions": [txn_json("Base Interest earned", f"{day}25", "0.07", "in")]},
        ],
    })


REPLIES = {OCT: _gxs_reply("10"), JUL: _gxs_reply("07")}


class Harness:
    """Four stored statements, all already converted (each has an account section):
    - GXS October: its PDF is in Drive under its own id; one manual correction on the main account's interest line,
      and the pockets' rows stored under the main account (what happened before #79);
    - GXS July: stored under a Drive id that is gone, but the same PDF is in Drive under a new id, which a run
      recorded as an exact copy of it;
    - GXS 'gone': no PDF in Drive at all (kept, never wiped);
    - OCBC: another bank (never touched)."""

    def __init__(self, db):
        self.db = db
        self.drive = FakeDrive()
        self.output: list[str] = []
        self.deleted_vectors: list[str] = []
        self.vector_ok = True
        self.model_reads: list[bytes] = []
        self.model_fails_for: set[bytes] = set()

        unsure = Category(name="UNSURE", active=True, is_reserved=True)
        interest, transfers = Category(name="Interest", active=True), Category(name="Transfers", active=True)
        user = User(username="owner", password_hash="x")
        db.add_all([unsure, interest, transfers, user])
        db.flush()
        self.categories = SimpleNamespace(interest=interest, transfers=transfers)

        main = Account(name="GXS Bank 4567", bank_name="GXS Bank", account_type=AccountType.DEPOSIT, currency="SGD")
        ocbc = Account(name="OCBC Bank 6001", bank_name="OCBC Bank", account_type=AccountType.DEPOSIT, currency="SGD")
        db.add_all([main, ocbc])
        db.flush()
        db.add_all([
            AccountKey(account_id=main.id, bank_key="gxs", account_identifier="8881234567", currency="SGD"),
            AccountKey(account_id=ocbc.id, bank_key="ocbc", account_identifier="501123456001", currency="SGD"),
            BalanceAnchor(account_id=main.id, balance=Decimal("5.00"), as_of_date=date(2026, 6, 30)),
        ])

        self.drive.add_pdf("gxs-oct", "gxs-2026-10.pdf", OCT)
        self.drive.add_pdf("gxs-jul-new", "gxs-2026-07.pdf", JUL)
        self.drive.add_pdf("ocbc-1", "ocbc-2026-10.pdf", OCBC)
        oct_ = self._statement("gxs-oct", OCT, "GXS Bank", main, "2026-11-02")
        jul = self._statement("gxs-jul-old", JUL, "GXS Bank", main, "2026-08-02")
        gone = self._statement("gxs-gone", GONE, "GXS Bank", main, "2026-06-02")
        ocbc_s = self._statement("ocbc-1", OCBC, "OCBC Bank", ocbc, "2026-11-03")

        self.manual = add_txn(db, oct_, interest, "Interest  Earned", date(2026, 10, 27), "0.02", direction="in",
                              source=CategorySource.MANUAL)
        for day in (25, 26):
            add_txn(db, oct_, interest, "Base Interest earned", date(2026, 10, day), "0.05", direction="in")
        add_txn(db, jul, interest, "Base Interest earned", date(2026, 7, 25), "0.05", direction="in")
        add_txn(db, gone, interest, "Base Interest earned", date(2026, 5, 25), "0.05", direction="in")
        add_txn(db, ocbc_s, transfers, "FAST PAYMENT", date(2026, 10, 9), "50.00", source=CategorySource.MANUAL)
        db.execute(text("UPDATE transactions t SET statement_account_id = sa.id FROM statement_accounts sa "
                        "WHERE sa.bank_statement_id = t.bank_statement_id"))

        old_run = IngestionRun(triggered_by_user_id=user.id, status=IngestionRunStatus.COMPLETED)
        db.add(old_run)
        db.flush()
        db.add(IngestionRunFile(ingestion_run_id=old_run.id, drive_file_id="gxs-jul-new", drive_file_name="gxs-2026-07.pdf",
                                outcome=IngestionRunFileOutcome.SKIPPED_DUPLICATE, bank_statement_id=jul.id))
        db.flush()
        self.ids = SimpleNamespace(oct=str(oct_.id), jul=str(jul.id), gone=str(gone.id), ocbc=str(ocbc_s.id),
                                   main=main.id, ocbc_account=ocbc.id, user=user.id)
        self.gxs_txn_ids = {str(i) for i in db.scalars(text(
            "SELECT t.id FROM transactions t WHERE t.bank_statement_id = ANY(CAST(:ids AS uuid[]))"),
            {"ids": [self.ids.oct, self.ids.jul]})}

    def _statement(self, drive_id, content, bank, account, processed_on):
        statement = BankStatement(drive_file_id=drive_id, pdf_content_hash=sha256(content), bank_name=bank,
                                  processed_at=datetime.fromisoformat(f"{processed_on}T01:00:00+00:00"))
        self.db.add(statement)
        self.db.flush()
        self.db.add(StatementAccount(bank_statement_id=statement.id, account_id=account.id))
        self.db.flush()
        return statement

    def _model(self, page_images, prompt):
        content = page_images[0]
        self.model_reads.append(content)
        if content in self.model_fails_for:
            raise RuntimeError("402 RESOURCE_EXHAUSTED: prepayment credits are depleted")
        return REPLIES[content]

    def _delete(self, collection, ids):
        if self.vector_ok:
            self.deleted_vectors.extend(ids)
        return self.vector_ok

    def reread(self, *, bank="GXS Bank", statements=None, dry_run=False, confirm="RE-READ 2 STATEMENTS"):
        with (
            self.drive.patched(),
            patch("ingestion_worker.embedding.vector_store._client", return_value=MagicMock()),
            patch("ingestion_worker.embedding.vector_store.delete_embeddings", side_effect=self._delete),
            patch("ingestion_worker.embedding.vector_store.recreate_transactions_collection") as recreate,
            patch("ingestion_worker.extraction.service._pdf_to_page_images", side_effect=lambda pdf: [pdf]),
            patch("ingestion_worker.extraction.service.extract_statement_raw", side_effect=self._model),
            patch("ingestion_worker.orchestrator.pipeline.classify_batch",
                  side_effect=lambda db, items: {d: "Interest" for d, _ in items}),
        ):
            outcome = reread.run_reread(
                self.db, bank=bank, statement_ids=statements, dry_run=dry_run,
                snapshot=lambda: nullcontext(self.db.connection()),
                confirm=lambda prompt: confirm, out=self.output.append, sleep=lambda s: None,
            )
            assert not recreate.called  # RR-8: the collection is never recreated
            return outcome

    def finish(self, folder):
        with self.drive.patched():
            location, artifact = export.load_backup(self.db, folder)
            result = corrections.apply_corrections(self.db, corrections.capture_corrections(artifact))
            data = report.build_report(self.db, artifact, result, self.drive.list_folder_pdf_files(None))
            report.save_report(self.db, location, data, report.render_report(data))
        return result, data

    def counts(self):
        return {t: self.db.execute(text(f'SELECT count(*) FROM "{t}"')).scalar_one() for t in BACKED_UP_TABLES}

    def statement_ids(self):
        return {str(i) for i in self.db.scalars(text("SELECT id FROM bank_statements"))}


@pytest.fixture
def h(db_session):
    return Harness(db_session)


class TestScope:
    def test_the_bank_is_matched_by_its_key_and_other_banks_are_never_chosen(self, h):
        chosen = reread.choose_statements(h.db, "gxs")
        assert {r.id for r in chosen} == {h.ids.oct, h.ids.jul, h.ids.gone}

    def test_a_bank_with_no_statements_refuses(self, h):
        with pytest.raises(service.BackfillRefused, match="no stored statement"):
            reread.choose_statements(h.db, "Trust Bank")

    def test_statements_narrow_the_scope(self, h):
        chosen = reread.choose_statements(h.db, "GXS Bank", [h.ids.oct.upper()])
        assert [r.id for r in chosen] == [h.ids.oct]

    def test_a_statement_of_another_bank_refuses_the_whole_command(self, h):
        with pytest.raises(service.BackfillRefused, match="not statements of"):
            reread.choose_statements(h.db, "GXS Bank", [h.ids.oct, h.ids.ocbc])


class TestLocatingByContent:
    def test_own_id_recorded_copy_and_missing_pdf(self, h):
        with h.drive.patched():
            located, kept = reread.locate_pdfs(h.db, reread.choose_statements(h.db, "GXS Bank"), h.drive.list_folder_pdf_files(None))

        assert {s.statement_id: s.file.id for s in located} == {h.ids.oct: "gxs-oct", h.ids.jul: "gxs-jul-new"}
        assert [k["id"] for k in kept] == [h.ids.gone]

    def test_a_file_whose_content_changed_is_not_the_statements_pdf(self, h):
        h.drive.add_pdf("gxs-oct", "gxs-2026-10.pdf", b"SOMETHING ELSE")
        with h.drive.patched():
            located, kept = reread.locate_pdfs(h.db, reread.choose_statements(h.db, "GXS Bank"), h.drive.list_folder_pdf_files(None))

        assert h.ids.oct not in {s.statement_id for s in located}
        assert h.ids.oct in {k["id"] for k in kept}


class TestDryRun:
    def test_shows_the_plan_changes_nothing_and_calls_no_model(self, h):
        before = h.counts()

        outcome = h.reread(dry_run=True)

        assert outcome.dry_run and h.counts() == before and h.model_reads == [] and h.deleted_vectors == []
        printed = "\n".join(h.output)
        assert "Statements that would be wiped and read again: 2" in printed
        assert "Transactions in them: 4 (of which 1 manual" in printed
        assert "KEPT because their PDF is not in Drive with the same content: 1" in printed
        assert "to re-read: gxs-2026-07.pdf" in printed


class TestRefusals:
    def test_a_failed_sample_read_stops_before_the_backup(self, h):
        h.model_fails_for = {OCT, JUL}
        before = h.counts()

        with pytest.raises(service.BackfillRefused, match=r"sample read .* failed"):
            h.reread()

        assert h.counts() == before and h.drive.folder_names() == [] and len(h.model_reads) == 1

    def test_a_wrong_confirmation_changes_nothing(self, h):
        before = h.counts()

        with pytest.raises(service.BackfillRefused, match="confirmation did not match"):
            h.reread(confirm="RE-READ 3 STATEMENTS")

        assert h.counts() == before and h.deleted_vectors == []

    def test_an_unverifiable_backup_changes_nothing(self, h):
        h.drive.corrupt_downloads_of = {"transactions.jsonl"}
        before = h.counts()

        with pytest.raises(service.BackfillRefused, match="could not be verified"):
            h.reread()

        assert h.counts() == before and h.deleted_vectors == []

    def test_a_wipe_that_differs_from_the_dry_run_is_rolled_back_and_nothing_is_read_again(self, h, monkeypatch):
        """RR-7: something changed between the dry run's counts and the wipe (simulated by a count that is one off)."""
        real = reread.scoped_counts
        monkeypatch.setattr(reread, "scoped_counts", lambda db, ids: {**real(db, ids), "transactions": real(db, ids)["transactions"] + 1})

        with pytest.raises(service.BackfillRefused, match="it was rolled back"):
            h.reread()

        assert h.deleted_vectors == [] and h.model_reads == [OCT]  # only the sample read: no vectors deleted, no re-read

    def test_refuses_to_start_while_a_run_is_active(self, h):
        h.db.add(IngestionRun(triggered_by_user_id=h.ids.user, status=IngestionRunStatus.RUNNING))
        h.db.flush()

        with pytest.raises(service.BackfillRefused, match="refusing to start"):
            h.reread()


class TestReread:
    def test_end_to_end_converted_statements_are_read_again_and_finish_restores_corrections(self, h):
        before = h.statement_ids()

        outcome = h.reread()

        # a verified backup under its own prefix, with what `finish` and `restore` read
        assert outcome.backup_folder.startswith("pre-reread-")
        assert set(h.drive.files_in(outcome.backup_folder)) == {f"{t}.jsonl" for t in BACKED_UP_TABLES} | {"manifest.json"}
        manifest = json.loads(h.drive.files_in(outcome.backup_folder)["manifest.json"])
        assert sorted(manifest["wipe_set_statement_ids"]) == sorted([h.ids.oct, h.ids.jul])
        assert manifest["reread_bank"] == "GXS Bank" and manifest["dry_run"]["statements"] == 2
        # the two located statements were re-created; the kept one and the other bank's are the ORIGINAL rows
        after = h.statement_ids()
        assert {h.ids.gone, h.ids.ocbc} <= after and not {h.ids.oct, h.ids.jul} & after and len(after) == len(before)
        assert outcome.not_recreated == []
        # each re-read statement now has the main account plus both pockets, the main account being the SAME account
        names = h.db.execute(text(
            "SELECT bs.drive_file_id, a.name, sa.closing_balance FROM statement_accounts sa "
            "JOIN bank_statements bs ON bs.id = sa.bank_statement_id JOIN accounts a ON a.id = sa.account_id "
            "WHERE bs.drive_file_id IN ('gxs-oct', 'gxs-jul-new') ORDER BY 1, 2")).all()
        assert [(d, n, str(b)) for d, n, b in names] == [
            ("gxs-jul-new", "GXS Bank 4567", "1.00"), ("gxs-jul-new", "GXS Bank Alpha Boost Pocket", "200.00"),
            ("gxs-jul-new", "GXS Bank rainy day fund Boost Pocket", "300.00"),
            ("gxs-oct", "GXS Bank 4567", "1.00"), ("gxs-oct", "GXS Bank Alpha Boost Pocket", "200.00"),
            ("gxs-oct", "GXS Bank rainy day fund Boost Pocket", "300.00"),
        ]
        assert h.db.query(Account).filter_by(name="GXS Bank 4567").one().id == h.ids.main
        assert h.db.query(BalanceAnchor).filter_by(account_id=h.ids.main).count() == 1  # balances untouched
        # every pocket row is under its pocket now
        pocket_rows = h.db.execute(text(
            "SELECT count(*) FROM transactions t JOIN statement_accounts sa ON sa.id = t.statement_account_id "
            "JOIN accounts a ON a.id = sa.account_id WHERE a.name LIKE '%Pocket'")).scalar_one()
        assert pocket_rows == 6
        # only the wiped transactions' vectors were deleted; the other bank's and the kept statement's were not
        assert set(h.deleted_vectors) == h.gxs_txn_ids
        # the re-read run was an ordinary run, left completed; the other bank's PDF was skipped as already stored
        run = h.db.get(IngestionRun, outcome.reingest_run_id)
        assert run.status == IngestionRunStatus.COMPLETED and run.files_processed_count == 2
        # the manual correction comes back with `finish` (its description had a double space: whitespace is collapsed)
        assert h.db.query(Transaction).filter_by(category_source=CategorySource.MANUAL).count() == 1  # OCBC's only
        result, data = h.finish(outcome.backup_folder)
        assert (result.captured, result.applied, result.unmatched) == (1, 1, [])
        restored = h.db.query(Transaction).filter_by(description="Interest Earned", transaction_date=date(2026, 10, 27)).one()
        assert restored.category_source == CategorySource.MANUAL and restored.category_id == h.categories.interest.id
        assert data["statements_wiped"] == 2 and data["statements_reingested"] == 2
        assert [k["id"] for k in data["statements_kept_missing_pdf"]] == [h.ids.gone]
        printed = "\n".join(h.output)
        assert (
            "Sample read of gxs-2026-10.pdf: 3 account(s) ['56-7', 'Alpha Boost Pocket', 'rainy day fund Boost Pocket'], "
            "4 transaction(s)"
        ) in printed
        assert f"Next: finish --backup {outcome.backup_folder}" in printed

    def test_only_the_chosen_statement_is_read_again(self, h):
        outcome = h.reread(statements=[h.ids.oct], confirm="RE-READ 1 STATEMENTS")

        after = h.statement_ids()
        assert h.ids.oct not in after and {h.ids.jul, h.ids.gone, h.ids.ocbc} <= after
        assert outcome.deleted["bank_statements"] == 1

    def test_a_statement_that_cannot_be_read_back_is_listed_and_the_rest_carry_on(self, h):
        h.model_fails_for = {JUL}  # the sample (most recently ingested) is October; July fails in the re-read itself

        outcome = h.reread()

        assert [m["file"] for m in outcome.not_recreated] == ["gxs-2026-07.pdf"]
        assert outcome.not_recreated[0]["outcome"] == "failed" and "RESOURCE_EXHAUSTED" in outcome.not_recreated[0]["reason"]
        assert "were NOT read back" in "\n".join(h.output)
        assert h.db.execute(text("SELECT count(*) FROM bank_statements WHERE drive_file_id = 'gxs-oct'")).scalar_one() == 1

    def test_a_vector_failure_is_reported_and_does_not_stop_the_re_read(self, h):
        h.vector_ok = False

        outcome = h.reread()

        assert outcome.vectors_deleted is False and outcome.not_recreated == []
        assert any("could not be deleted" in line for line in h.output)


class TestVectorBatches:
    def test_deletes_in_batches_and_retries_a_failed_batch(self):
        calls = []
        replies = iter([True, False, True, True])

        def delete(collection, ids):
            calls.append(len(ids))
            return next(replies)

        with patch("ingestion_worker.embedding.vector_store.delete_embeddings", side_effect=delete):
            assert reread.delete_vectors([str(i) for i in range(1200)], sleep=lambda s: None)

        assert calls == [500, 500, 500, 200]

    def test_gives_up_after_three_attempts(self):
        with patch("ingestion_worker.embedding.vector_store.delete_embeddings", return_value=False) as delete:
            assert not reread.delete_vectors(["a"], sleep=lambda s: None)
        assert delete.call_count == 3


class TestCommandLine:
    def test_reread_takes_a_bank_repeatable_statements_and_a_dry_run_switch(self):
        from ingestion_worker.backfill.__main__ import build_parser

        args = build_parser().parse_args(["reread", "--bank", "GXS Bank", "--statement", "a", "--statement", "b", "--dry-run"])
        assert (args.command, args.bank, args.statements, args.dry_run) == ("reread", "GXS Bank", ["a", "b"], True)
        plain = build_parser().parse_args(["reread", "--bank", "GXS Bank"])
        assert (plain.statements, plain.dry_run) == (None, False)

    def test_the_bank_is_required(self):
        from ingestion_worker.backfill.__main__ import build_parser

        with pytest.raises(SystemExit):
            build_parser().parse_args(["reread"])
