# Issue #79 "Missing bank accounts?": triage and plan

**Requested**: 2026-12-05, "Review and resolve issues." then "Review Gthub issues."
**Branch**: `79-gxs-pockets` (off `main` at 3ef3e7b)
**Depth**: minimal. A fix inside existing component boundaries (the Ingestion Worker's extraction prompt and the
Account Resolver's default name); no new component, data model or API. The repository is public, so this note holds
no account number, balance, pocket name or per-account count from the live data.

## What the owner saw

The Balances list shows the GXS main account and two GXS pocket accounts, but the latest GXS statements list more
pockets than that.

## What is true (read-only checks on 2026-12-05)

- A GXS monthly statement is **one PDF for one savings account** that holds a main account plus several named
  pockets ("... Boost Pocket"). Each pocket has its own heading, opening balance, table of rows and closing balance,
  and **no account number of its own**.
- Of the 22 GXS statements stored, only one (July 2025) was read as more than one account; that read created the two
  pocket accounts the owner sees. Every other month came back as **one** account, the main one. One more statement
  (July 2026, read before account sections existed) has no account at all.
- Cause: the extraction prompt allows a second account **only** where the statement shows "its own account number
  or its own account summary", and says an unsure split should be one entry. A pocket has neither a number nor a
  separate summary, so the model folded it away: in most months the pockets' rows were stored under the main
  account (so its history includes the pockets' interest and transfers), and in the latest month they were dropped
  entirely (only the main account's few rows were stored).
- Second, smaller defect: a pocket name is stored with its spaces removed (`normalize_identifier`), and the default
  account name is rebuilt from that by splitting at lower-to-upper case changes. A pocket named in lower-case words
  ("rainy day fund Boost Pocket" in the tests) would be named "rainydayfund Boost Pocket".

## Fix (this branch)

1. **Prompt** (`extraction/prompts.py`): a named pocket is a separate account. The main account and every pocket get
   their own entry, even a pocket whose only rows are interest; a pocket's identifier is its heading exactly as
   printed, spaces and letter case kept (two pockets whose names differ only in case are two pockets); its rows stay
   in its own entry and its closing balance is the one its own table ends on; a main-to-pocket transfer keeps both
   rows. The "wrongly invented split is worse than a missed one" guard stays for everything else.
2. **Name** (`accounts/normalize.py`, `accounts/service.py`): when the identifier is a name and the statement printed
   it with spaces, the default account name uses it as printed. The matching key is unchanged (spaces removed), so
   the pocket accounts that already exist are still found when a later statement prints their names with spaces.
3. **Tests**: naming (printed with and without spaces, names differing only in case, numbers unaffected), the
   resolver on a main account plus pockets, an existing pocket found again, and the prompt rules the resolver relies
   on. All synthetic values.

## Verified before the pull request

- Worker suite and ruff, as CI runs them.
- The new prompt run read-only (nothing written to statements, transactions or accounts) on three real GXS PDFs
  inside the running worker: each split into the main account plus every pocket, all rows kept, and in the latest
  month the closing balances add up to the statement's printed total. Two reads of the same PDF differed once in the
  case of a pocket name's first letter (see risks).
- A read-only comparison (the existing `check-extraction` tool, new prompt patched in) on a round-robin sample of
  14 statements across banks: the 9 that ran read back exactly the transactions stored, with the same accounts (the
  one real two-account statement still split in two, nothing else split). 4 could not run because the model API
  refused further calls (the Gemini project's prepaid credit ran out during the check); 1 has no PDF in Drive.

## Risks and limits

- **Letter case is read from page images and is not always stable.** When two pockets' names differ only in case and
  the model reads them the same, the resolver treats them as one account printed twice (BR-37): rows combined, first
  closing balance kept, a warning in the run log. The prompt now stresses case; a re-read that hits this is checked
  by hand.
- **A pocket is identified by its name.** A renamed pocket, or a new pocket that reuses a name, becomes a new
  account. The owner can merge accounts (Accounts, Merge).

## Not done here (needs the owner)

- **The 21 GXS statements already stored are not re-read by this change.** Their pocket rows stay under the main
  account until they are re-read. The existing backfill re-reads only statements that have no account and whose
  stored Drive file still exists. The one GXS statement with no account (July 2026) fails the second test: its stored
  Drive file id is gone and the same PDF is now in Drive under a new id, which the Drive scan skips as already
  stored. So the backfill would re-read no GXS statement, and a scoped re-read of chosen statements (matched by
  content, keeping manual corrections) is a follow-up for the owner to decide.
- Merging, releasing and deploying: only on the owner's request.

## Steps

- [x] Read the issue; check the live data and the latest statement (read-only).
- [x] Prompt fix, naming fix, tests.
- [x] Worker suite and ruff.
- [x] Read-only check of the new prompt on real GXS statements.
- [x] Read-only comparison on other banks' statements (9 of 14 ran; see above).
- [x] Push the branch and open the pull request (#81; refers to #79, does not close it, because stored statements
      still need re-reading).
- [x] Comment on #79 with what was found and what is left.

---

# Part 2: re-reading the stored statements (`backfill reread`)

**Requested**: 2026-12-05, "Yes, build it" (to: build a tool to re-read the stored GXS statements).
**Depth**: standard. A new command of the existing Backfill Tool (Ingestion Worker), built from its existing parts:
the verified backup, the typed confirmation, the shared delete cascade (WR-68), the ordinary re-ingest run in
backfill mode, and `finish` (manual corrections re-applied by statement content hash, completion report). No new
table, migration, API or screen. **Building it is not running it**: the real run changes live data and waits for the
owner's go-ahead (and for the Gemini credit to be topped up).

## Why the existing `run` cannot do it

`run` wipes only statements that have no account sections yet and whose stored Drive file id is still in the folder
(WR-53). Every GXS statement but one has sections, and that one's PDF is now in Drive under a new file id.

## Rules

| Id | Rule |
|---|---|
| RR-1 | **Scope.** `--bank NAME` chooses every stored statement whose bank name has the same bank key as `NAME` (the account-matching key: case, punctuation and generic words such as "Bank" ignored). `--statement ID` (repeatable) narrows it to those statements; an id outside the bank's statements refuses the whole command. No match refuses. |
| RR-2 | **The PDF must be in Drive, proven by content.** For each chosen statement the candidates are its own Drive file id and every Drive file id an ingestion run recorded against it (a file skipped as an exact copy records the statement it duplicates), newest first. The first candidate that is in the Drive folder now and whose SHA-256 equals the statement's stored content hash is its PDF. A statement with none is **kept** and listed, never wiped (it could not be re-created). A download error refuses the command. |
| RR-3 | **Dry run** (`--dry-run`): pre-flight (same refusals as `run`), scope, locating, the counts of what would be discarded (same as `run`) and the probable-duplicate skip plan, printed. Changes nothing (the session is read-only) and calls no model. |
| RR-4 | **Sample read before anything changes.** The most recently ingested located statement is read with the current extraction; if that read fails (for example the model API refuses calls) the command refuses before the backup. Printed: the number of accounts and transactions, and the last four characters of each account identifier. |
| RR-5 | **Backup.** The same verified backup as `run` (every backed-up table, downloaded back and checksummed), in a Drive folder named `pre-reread-<UTC timestamp>`, with the manifest keys `finish` and `restore` read (`wipe_set_statement_ids`, `kept_missing_pdf`, `dry_run`, `created_at`) plus `reread_bank`. |
| RR-6 | **Typed confirmation**: exactly `RE-READ <n> STATEMENTS`. Anything else changes nothing. |
| RR-7 | **Wipe**, in one transaction: the planned probable-duplicate skips are registered, then the shared cascade deletes the located statements and everything that depends on them; if it deleted a different number of statements or transactions from the dry run, it is rolled back and refused. Accounts, account keys and balances are never touched (BR-50). |
| RR-8 | **Search vectors.** Only the deleted transactions' vectors are deleted (in batches, up to three attempts); the collection is not recreated and no other transaction is re-embedded. A failure is reported, not fatal: unused vectors are harmless (as for the Statement Removal Handler). |
| RR-9 | **Re-ingest**: an ordinary run in backfill mode, as `run` does. Afterwards every wiped statement whose content was not re-created is listed with what the run recorded for its file; the next normal ingestion run reads it again (its hash is no longer stored), and `finish` can be run again then. |
| RR-10 | **Then** `finish --backup pre-reread-<timestamp>` re-applies the manual corrections and writes the report, and `restore --backup ...` undoes it, both exactly as for `run`. The runbook's rule applies: stop the worker first, start it after `finish`. |

## Steps

- [x] `backfill/reread.py` and the `reread` command; `backup_folder_name` takes the folder prefix.
- [x] Tests on a real PostgreSQL with the fake Drive (`tests/test_backfill_reread.py`, 20): scope and refusals,
      locating by content (a file re-uploaded under a new id, a changed file), dry run changes nothing and calls no
      model, sample-read refusal, wrong confirmation, unverifiable backup, a wipe that differs from the dry run, the
      end-to-end re-read of converted statements with `finish`, other banks and kept statements untouched, vectors
      deleted only for the wiped rows, a statement that fails to re-read is listed, vector batches, the command line.
- [x] Worker suite (802) and ruff; eight deliberate breakages of the safety rails each caught (the first pass missed
      the dry-run-count check; a test was added).
- [x] Dry run against the live data, read-only (READ ONLY transaction, no model call), with this branch's code in a
      one-off worker container: every GXS statement was located by content, the July 2026 one through the file id a
      run recorded as its exact copy; none had to be kept. No recategorization proposal it would discard is pending.
- [x] Runbook in the code summary (`construction/ingestion-worker/code/account-balance-summary.md`); push to PR #81 and update its text.

## What a re-read discards (checked on the live data)

Besides the statements' own rows, the shared cascade deletes recategorization jobs started by a manual correction on
one of their transactions, and those jobs' proposals, which are about other statements' transactions. On the live
data every such job is completed and every such proposal already approved, auto-applied or rejected. The app lists
only pending proposals and nothing reads finished ones back (no undo, no suppression of a rejected suggestion), so
deleting them changes no category and nothing on screen; the categories they applied stay on the transactions.

---

# Part 3: Two pockets read with the same name (WR-72)

**Requested**: 2026-12-05, "Cofe fix" (the owner chose the code fix, released as 1.4.2, over repairing one
statement directly in the database).
**Depth**: minimal-to-standard. One rule inside the existing Statement Extraction component, one setting, and a
clearer sample read in the re-read command. No new table, migration, API or screen.

## What the live re-read showed

One statement holds two pockets whose names differ only in the case of the first letter. The first live re-read and
two single-statement retries all stored them as one account, keeping one closing balance and losing the other
(BR-37 collapse; the resolver warned and carried on). Read-only checks with the live prompt:

- the account resolver matches names case-sensitively and is correct: given a read that keeps the two names apart, it
  links each to its own account (tested inside a rolled-back transaction);
- the configured model (`gemini-3.5-flash-lite`, called at its default temperature) returned the same name for both
  pockets in 7 of 10 reads of that statement; so retries are a poor fix;
- a hint appended to the prompt did not help (the read that parsed still gave the same name; the others broke the JSON);
- `gemini-3.5-flash` read the statement correctly 3 times in 3: both names, every closing balance and every row count
  matched the correct read.

## Rule

| Id | Rule |
|---|---|
| WR-72 | **Two accounts on one statement never share a pocket name.** After a read, a *name clash* is two sections whose account identifiers, normalized as the Account Resolver does, are the same **name** (words, not an account number: `identifier_is_a_name`), with the same currency, and whose closing balances (after WR-47 validation) are both present and differ (balance or date). Such a read would be merged by BR-37 with one balance lost, so it is not used: the statement is read again with the **escalation model** (setting `gemini_escalation_model`, env `GEMINI_ESCALATION_MODEL`, default `gemini-3.5-flash`), up to **2** more reads, and the first read that is a statement without a name clash is returned. If none is, extraction returns a failure whose reason names the clash and says nothing was stored, so the file is recorded as failed (never merged) and the next run reads it again, as for every failed file. Account numbers are excluded on purpose: a Trust Bank account has twice come back as two sections with the same number and different balances on ordinary statements, and that case is not changed here. |
| RR-4 (amended) | The sample read prints each account's whole name when it is a name (a pocket) and only the last four characters when it is a number, so the owner can see before confirming whether pockets kept their names apart. |

## Steps

- [x] Tests first (`tests/test_extraction_service.py`): a clash read again with the escalation model and that read
      used; a clash in every read is a failure with the reason, after exactly 3 reads; no re-read for: account numbers
      with different balances, names differing only in case, the same balance twice (one table split in two), a missing
      balance, different currencies; an escalation read that fails is followed by the next one. Sample-read output test.
- [x] `extraction/service.py` (WR-72), `config.py` (`gemini_escalation_model`), `docker-compose.yml` and
      `.env.example` (the variable), `backfill/reread.py` (RR-4).
- [x] Worker suite and ruff (815 passed); eleven deliberate breakages of the new rule each caught. Live read-only check
      with this code on the affected statement: the first read clashed twice, the escalation read was right both times.
- [x] Design docs: WR-72 in the Ingestion Worker business rules; code summary and runbook.
- [ ] Release 1.4.2 on the same pull request (VERSION, guide), CI green, merge, tag, deploy (worker; API and frontend
      rebuilt for the version), verify.
- [ ] Owner: re-read the affected statement once more (typed confirmation), then `finish`; check its accounts.

## Known limit

Escalation calls are recorded on the cost page at the configured model's prices (the cost settings hold one price
pair), so they are under-priced there; they happen only on a name clash.
