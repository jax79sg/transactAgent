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
