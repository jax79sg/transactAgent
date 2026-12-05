# Account Balance at a Point in Time (Epic 13) — Ingestion Worker Code Summary

Code Generation for the Ingestion Worker Service. Design: `../functional-design/` (WR-44..WR-56) and the plan `../../plans/ingestion-worker-account-balance-code-generation-plan.md`. Stories: US-13.1 (accounts from statements, several per PDF), US-13.6 (closing-balance capture), US-13.7 (the backfill).

## What was built

| Area | Files | What it does |
|---|---|---|
| Extraction contract | `extraction/schemas.py`, `prompts.py`, `service.py` (modified) | A statement holds **account sections** (identifier as printed, account type, currency, closing balance and date, transactions). Parsing is lenient: a flat reply is wrapped as one section; an unknown type, malformed balance, or malformed date degrades to unknown/absent and **never fails an extraction**. Existing safeguards kept: whole-document day/month swap, per-section chronological correction, balance-line exclusion, future-date drop, WR-2, zero-transactions (now across the whole statement), confidence gate. Closing balances get date validation with a fallback to the validated statement date, else the pair is dropped (WR-47). |
| Account Resolver | `accounts/normalize.py`, `repository.py`, `service.py` (new) | Pure normalization (`bank_key`, identifier, default name) and `resolve_sections`: key lookup or create, same-account sections collapsed, type rules, run-log lines. |
| Recording | `duplicate_detection/service.py` (modified) | `record_statement_accounts`: one `StatementAccount` per resolved section, carrying the closing balance. |
| Pipeline | `orchestrator/pipeline.py` (modified) | Resolve sections, record the statement and its sections, convert each transaction with **its section's currency**, one classification batch per file, persist each transaction with its section id. **A savepoint around each file** (see below). |
| Vector store / Drive | `embedding/vector_store.py`, `clients/drive_client.py` (modified) | `recreate_transactions_collection()`, `ensure_subfolder()`. |
| Backfill Tool | `backfill/` (new): `tables.py`, `export.py`, `service.py`, `corrections.py`, `restore.py`, `report.py`, `check_extraction.py`, `__main__.py` | `check-extraction` (read-only), `run`, `finish`, `restore`. |

## Deviations and refinements from the Functional Design (stated plainly)

1. **A savepoint per file, not a plain rollback** (a found gap, not a design change). Before this work, a file's writes were only flushed and `fail_run()` *committed*, so a file that failed unexpectedly had its half-written statement committed with the run's failed status, and its recorded content hash made it be skipped as a duplicate forever. A plain `db.rollback()` was tried first and would have discarded the whole outer transaction in tests; a SAVEPOINT around each file discards only the file in flight. A test proves it: with the savepoint removed, the test fails with an orphan account left behind.
2. **Closing-balance dates never trigger the whole-document day/month swap** (refines WR-46). Only transaction dates are evidence; a closing date follows the swap when transactions trigger it. Reason: one odd closing date must not be able to corrupt transaction dates that are otherwise correct.
3. **Excluded-line anchoring stays per section** (a limitation of WR-46). The existing `_correct_ambiguous_transaction_dates` helper keeps its signature (an existing test patches it), so for a multi-section PDF the statement-date anchor for administrative lines is validated against each section's own latest date, not the whole document's. For single-section PDFs (the usual case) behavior is identical to before.
4. **The completion report identifies what the backfill produced by id, not by timestamp** (refines WR-56). The backup lists every pre-existing statement and run-file, so anything not in it is new; this is exact and does not depend on the tool's clock agreeing with the database's. Found because the end-to-end test exposed the timestamp approach as fragile.
5. **After recreating the vector collection, *every* remaining transaction is queued for re-embedding** (generalizes WR-52, which said "kept statements"). The recreated collection is empty, so any transaction that still exists, including statements already converted in an earlier run, has lost its vector.
6. **15 raw bank names become 11 keys, not 10.** The earlier documents miscounted; the 11 listed keys were always correct, and the count is now fixed everywhere (Functional Design, plans) and asserted in a test.
7. **Backup export uses the database's own `to_jsonb(row)` / `jsonb_populate_recordset`**, so every column round-trips exactly with no hand-written type conversion (a plan addition). A restore round-trip test proves the tables come back identical.
8. **New read-only `check-extraction` command** (a plan addition, serving NFR-AB-3 and answering "which of my PDFs are multi-account" before anything is wiped).

## Test and verification results

- **Full Ingestion Worker suite: 467 passing** (305 existing + 162 new) against a real PostgreSQL 16; `ruff check src tests` (the scope CI uses) clean.
- **New tests**: extraction schema leniency and sections; every WR-44/46/47 rule; the 15 live bank names → 11 keys plus property tests (idempotence, never-empty key); the Account Resolver (create, link, two accounts at a bank, currency in the key, no-identifier fallback, a merged key honored later, collapse, type rules); `record_statement_accounts`; vector `recreate`; Drive `ensure_subfolder`; the pipeline (single-account, multi-account, flat reply, same account across statements, per-section currency, failed extraction, **mid-file failure leaves nothing behind**); and the Backfill Tool.
- **Backfill Tool rehearsal (in the test suite, real PostgreSQL + in-memory fake Drive)**: dry run changes nothing; the wipe is scoped to the wipe set and leaves a statement whose PDF is missing (and everything depending on it) untouched; end to end `run` → verified backup → wipe → vector recreation → reingest → `finish` (manual corrections re-applied, report with per-statement section counts, multi-account statement called out, report saved beside the backup); wrong confirmation, unverifiable backup, vector-store failure, and an active run all refuse with nothing changed; **an interrupted reingest is resumed by running again** without a second backup, and `finish` against the original backup still re-applies every correction; **`restore` puts every backed-up table back exactly** (compared row by row) including the run-file links; `check-extraction` writes nothing and its session rejects a write.
- **`docker compose build ingestion-worker`**: builds clean. The packaged CLI (`python -m ingestion_worker.backfill --help`) runs inside the new image in a throwaway container with no network, and resolves `/app/database/alembic.ini`. **The live worker container was not touched**: it still runs its original image.

## Duplicate statements: what is and is not recognized (asked by the user, 2026-10-03)

- **Recognized: byte-identical PDFs.** Duplicate detection is a SHA-256 of the file's raw bytes (`duplicate_detection/service.py`). A second Drive file with exactly the same bytes, whatever its name or Drive id, is skipped (`skipped_duplicate`) and creates no statement, account section, or transaction. In the live data this has fired: 3 Drive files were byte-identical copies of already-ingested statements (10 skip events across runs), and all 172 statements have distinct hashes. The Backfill Tool inherits this: the reingest skips identical copies the same way, and the completion report now lists them under "Byte-identical copies skipped as duplicates" instead of wrongly calling them "not ingested yet" (a defect found while answering this question, fixed with a test).
- **Not recognized: the same statement as a different file.** Anything that changes the bytes defeats the hash: downloading the same statement twice from the bank (PDF metadata or timestamps differ), a re-export, a scan, a print-to-PDF, removing a password. **There is no transaction-level or period-overlap check anywhere in the worker**, before or after this work. Two such files are ingested as two statements and their transactions are counted twice.
- **Evidence in the live data (read-only, 2026-10-03)**: two UOB statements, each with 5 transactions dated 2026-06-02 to 2026-06-30, and **all 5 transactions identical** (date, description, amount). That is almost certainly one June statement ingested twice from non-identical files; those 5 transactions are double-counted today in the dashboards. Six transaction keys in total appear in more than one statement; this pair accounts for the only sizeable overlap.
- **Effect on the balance feature**: an unrecognized duplicate in a deposit account would double-count its transactions in that account's balance. The closing-balance cross-check (US-13.6) would raise a discrepancy warning *if* the account has an anchor and the statements printed closing balances, which is the safety net, but nothing prevents the duplicate itself.
- **The Backfill Tool does not remove such duplicates**: both files have different hashes, so the reingest recreates both. `check-extraction` and the completion report do not yet flag probable duplicates (same bank and account, same period, mostly the same transactions).

## What was NOT verified (so it is not assumed)

- Nothing has been run against the **live database, your real Drive, the real Qdrant, or Gemini**. The extraction prompt's new sections shape has therefore **not yet been tried on a real statement**; that is exactly what `check-extraction` is for, and it is the first thing Build and Test should do (with your go-ahead).
- Qdrant's delete-and-create calls are exercised only against a mock client.
- The `cmd_*` command wrappers around `session_scope()` (which connect through the worker's own engine) are covered through their parts and the parser, not as a whole, because they need the real service environment.
- Resuming after the worker is *restarted* mid-reingest: worker startup recovery fails any run left `running`, which fails the backfill's run. The normal fallback applies (see the runbook), but this exact sequence is documented, not tested.

## Operator runbook (for the real run, later, with your explicit go-ahead)

All commands run through `docker compose` from the project root. **Stop the worker first** so its background work (embedding batches, nightly backup) cannot interleave, and **do not restart it until the reingest has finished** — worker startup recovery marks any run left `running` as failed.

1. **Look first, change nothing**: `docker compose stop ingestion-worker`, then
   `docker compose run --rm ingestion-worker python -m ingestion_worker.backfill check-extraction --limit 10`
   Compares the new extraction with what is stored for a sample spread across banks, and lists every multi-account PDF it sees. It writes nothing but calls Gemini once per PDF. Use `--all` to check every statement (172 Gemini calls). Do not go on if mismatches look wrong.
2. **The real run**: `docker compose run --rm ingestion-worker python -m ingestion_worker.backfill run`
   It refuses if any run or job is active, Drive or the vector store is unreachable, or there is no user. It prints the dry run, takes and **verifies** the backup (printing the Drive folder name, `pre-backfill-<UTC timestamp>`), then asks you to type exactly `WIPE <n> STATEMENTS`. Anything else changes nothing. After that it wipes, recreates the vector collection, and reingests every PDF; this takes as long as the original ingestion and uses proportionate Gemini and categorization quota.
3. **Finish**: `docker compose run --rm ingestion-worker python -m ingestion_worker.backfill finish --backup pre-backfill-<timestamp>`
   Re-applies the manual corrections from the backup, writes the completion report (printed, and saved as `completion-report.txt` and `.json` in the same Drive folder). Safe to run twice.
4. **Start the worker again**: `docker compose start ingestion-worker`. It re-embeds every transaction in the background.
5. **If the reingest is interrupted** (a crash, a closed terminal): run step 2 again; there is nothing left to wipe, so it goes straight to the reingest of the missing PDFs with no second backup. Or, with the worker running, use the app's normal "run ingestion". Then run `finish` with the **original** backup name.
6. **To undo** (before ingesting anything new that you care about): `docker compose run --rm ingestion-worker python -m ingestion_worker.backfill restore --backup pre-backfill-<timestamp>`, typing `RESTORE FROM <folder name>` when asked. It verifies the backup against its manifest first, replaces the backed-up tables in one transaction, and queues every transaction for re-embedding. Anything changed in those tables since the backup is lost.

## Refinement made before the real run (2026-10-05)

`check-extraction` on 10 real statements found 3 mismatches. Two (OCBC) were ordinary OCR variance between model runs. The third (MariBank) differed on all 52 transactions **only by line breaks** where the stored text has spaces. Because `finish` re-attached manual corrections by exact description, that alone would have lost every correction on such statements (the user has 794, 66 on MariBank). `backfill/corrections.py` now compares descriptions with whitespace collapsed (both sides; 142 stored descriptions contain a line break) and adds a strict, reported fallback (one leftover correction and one free row in the same statement, date, amount and direction; never over a different manual correction). On a real 3-statement sample the re-attached share rose from 9 to 15 of 16. Ten new tests (the worker suite is now 674), eight mutations each caught (the first run of the mutation check found a real gap — a stored description with its own line break — and a test was added). The completion report gains a "placed by date and amount" section. WR-55 carries the dated refinement.

## Amendment: issues #65-#70 (2026-11-15)

`accounts/normalize.py` gained `identifier_is_a_name`, `identifier_in_words` and a branch in `default_account_name` (issue #66, see `business-rules.md`). `tests/test_account_name_migration.py` runs migration 0022's SQL and the Python on a real database over 14 identifiers and requires them to agree. Matching is unchanged: `DBS`, `DBS / POSB` and `POSB` remain separate bank keys and the owner merges them (issue #65 is answered in the Frontend, which now tells the owner).

## Amendment: issue #79, re-reading one bank's statements (2026-12-05)

`run` re-reads only statements with no account sections. Issue #79 needed already-converted statements read again
(every GXS pocket had been folded into the main account), so the Backfill Tool gained `reread`
(`backfill/reread.py`, rules RR-1 to RR-10 in `aidlc-docs/construction/plans/issue-79-gxs-pockets-triage-and-plan.md`).
It is `run`'s flow with a different choice of statements: one bank's (by bank key, optionally narrowed with
`--statement`), each PDF **proven by content** in Drive (its own file id, or a file id an ingestion run recorded as an
exact copy of it). Before anything changes it reads one statement with the model and refuses if that read fails. The
backup goes to `pre-reread-<UTC timestamp>`; the confirmation is `RE-READ <n> STATEMENTS`. Only the wiped
transactions' search vectors are deleted (the collection is not recreated). Afterwards it lists any statement that
was not read back. `finish` and `restore` work on its backup unchanged. Tests: `tests/test_backfill_reread.py`
(20, real PostgreSQL, fake Drive); eight deliberate breakages of its safety rails are each caught.

What a re-read discards, besides the statements' own rows: recategorization jobs started by a manual correction on one
of its transactions, and their proposals (which are about other statements' transactions). The app shows only
pending proposals and nothing reads finished ones back, so losing finished ones changes no category and nothing on
screen. A pending one would be lost from the review panel; the dry run counts them.

### Runbook (with the owner's go-ahead; needs the fixed prompt deployed and the model API accepting calls)

1. Deploy the worker with the fixed prompt (merge the pull request, rebuild and recreate `ingestion-worker`).
2. `docker compose stop ingestion-worker`
3. **Look first, change nothing**: `docker compose run --rm ingestion-worker python -m ingestion_worker.backfill reread --bank "GXS Bank" --dry-run`
   Read-only (a READ ONLY transaction) and no model call. Shows what would be wiped, the manual corrections that
   `finish` will put back, what would be discarded, and any statement kept because its PDF is not in Drive.
4. **The re-read**, in a real terminal (the owner types the confirmation):
   `docker compose run --rm ingestion-worker python -m ingestion_worker.backfill reread --bank "GXS Bank"`
   It prints the sample read (accounts and transactions of the most recent statement): check it, because the
   confirmation comes after the verified backup. Then type exactly `RE-READ <n> STATEMENTS`.
5. If it lists statements that were not read back (for example the model API refused calls), they are read by the
   next ingestion run once the cause is fixed; run `finish` after that run too.
6. `docker compose run --rm ingestion-worker python -m ingestion_worker.backfill finish --backup pre-reread-<timestamp>`
7. `docker compose start ingestion-worker` (it embeds the new transactions in the background).
8. Check the accounts. If one statement's pockets came out wrong (a pocket name read with the wrong case can merge two
   pockets, see the plan's risks), re-read just that statement with `--statement <id>` and run `finish` with that
   re-read's backup. **From 1.4.2 (WR-72)** such a read is caught by extraction itself and read again with the
   escalation model, and the sample read prints pocket names in full, so check there that the names are apart.
9. To undo, before anything new is ingested: `restore --backup pre-reread-<timestamp>` (replaces the backed-up tables
   as a whole, exactly as for `run`).

## Amendment: issue #79 Part 3, two pockets read with the same name (2026-12-05, release 1.4.2)

The live re-read stored two pockets whose names differ only in case as one account (BR-37 kept one closing balance).
The resolver was right; the configured model returned the same name for both in 7 of 10 reads, so retries did not
help. WR-72 (`extraction/service.py`): `extract_statement` now reads once, and if two sections carry the same pocket
name and currency with different closing balances, reads again with `settings.gemini_escalation_model` (up to
`POCKET_CLASH_REREADS = 2`), else fails the file with a clear reason (never merged; the next run reads it again). The
model call and the interpretation of its reply are now two functions (`_read_statement`, `_interpret`) so the last raw
reply can be kept with the failure. `backfill/reread.py`: the sample read prints a pocket's whole name and only an
account number's last four characters (RR-4 amended). Tests: `tests/test_extraction_service.py::TestPocketNameClash`
(11), the re-read sample assertion; worker suite 815 passed, ruff clean; eleven deliberate breakages of the rule each
caught. Live check, read-only, with this code on the affected statement: twice the first read clashed and the
escalation model's first read came back right (every name, balance and row count).
