# AI-DLC State Tracking

## Project Information
- **Project Type**: Greenfield
- **Start Date**: 2026-07-31T12:04:15Z
- **Current Stage**: COMPLETE (OPERATIONS is a placeholder phase)

## Workspace State
- **Existing Code**: No
- **Reverse Engineering Needed**: No
- **Workspace Root**: /Volumes/1TB/projects/transactAgent

## Code Location Rules
- **Application Code**: Workspace root (NEVER in aidlc-docs/)
- **Documentation**: aidlc-docs/ only
- **Structure patterns**: See code-generation.md Critical Rules

## Extension Configuration
| Extension | Enabled | Decided At |
|---|---|---|
| Security Baseline | No | Requirements Analysis |
| Property-Based Testing | Partial (pure functions / serialization round-trips only) | Requirements Analysis |
| Resiliency Baseline | No | Requirements Analysis |

## Stage Progress
### 🔵 INCEPTION PHASE
- [x] Workspace Detection — Complete (2026-07-31T12:04:15Z)
- [x] Requirements Analysis — Complete & Approved (2026-08-01)
- [x] User Stories — Complete & Approved (2026-08-01, personas.md: 1 persona; stories.md: 5 epics / 24 stories)
- [x] Workflow Planning — Complete & Approved (2026-08-01)
- [x] Application Design — Complete & Approved (2026-08-01; 2 services: API Service + Ingestion Worker Service, sharing 1 DB, plus Frontend SPA; 12 components)
- [x] Units Generation — Complete & Approved (2026-08-01; 4 units: Database, API Service, Ingestion Worker Service, Frontend SPA; monorepo)

## INCEPTION PHASE: COMPLETE

### 🟢 CONSTRUCTION PHASE (per-unit loop)
Build order: Unit 1 Database -> Unit 2 API Service / Unit 3 Ingestion Worker Service -> Unit 4 Frontend SPA

#### Unit 1: Database
- [x] Functional Design — Complete & Approved (2026-08-01; 8 entities, 13 business rules, 4 state machines)
- [x] NFR Requirements — Complete & Approved (2026-08-01; PostgreSQL 16, Alembic, SQLAlchemy; Python 3.12+ locked in project-wide)
- [x] NFR Design — Complete & Approved (2026-08-01; auto-migrate w/ advisory lock, no separate broker)
- [x] Infrastructure Design — Complete & Approved (2026-08-01; postgres:16-alpine, bind mount, internal-only, healthcheck)
- [x] Code Generation — Complete & Approved (2026-08-01)

**UNIT 1: COMPLETE** (models.py patched 2026-08-01 during Unit 2 Code Generation — see audit.md: fixed a cross-cutting enum-storage bug found by actually running Unit 2's test suite; Unit 1's own 12 tests re-verified passing after the fix)

#### Unit 2: API Service
- [x] Functional Design — Complete & Approved (2026-08-01; JWT auth, 5 components' business logic, 10 API rules, DTOs)
- [x] NFR Requirements — Complete & Approved (2026-08-01; FastAPI, Uvicorn, Pydantic v2, PyJWT+passlib)
- [x] NFR Design — Complete & Approved (2026-08-01; CORS restricted, JWT dependency, /health, fail-fast migration)
- [x] Infrastructure Design — Complete & Approved (2026-08-01; port 7878, /health, corrected shared topology diagram)
- [x] Code Generation — Complete & Approved (2026-08-01; 41 tests passing, 3 real bugs found+fixed via actual execution)

**UNIT 2: COMPLETE**

#### Unit 3: Ingestion Worker Service
- [x] Functional Design — Complete & Approved (2026-08-01; Gemini extraction, OpenRouter categorization fallback, rapidfuzz similarity, statement-printed-SGD priority)
- [x] NFR Requirements — Complete & Approved (2026-08-01; Gemini+OpenRouter, rapidfuzz, Hypothesis; retroactively added OAuthCredential to Unit 1 + drive_connect to Unit 2, both re-verified passing)
- [x] NFR Design — Complete & Approved (2026-08-01; retry-with-backoff, 5 logical components)
- [x] Infrastructure Design — Complete & Approved (2026-08-01; no host port, file-based heartbeat healthcheck)
- [x] Code Generation — Complete & Approved (2026-08-01; 45/45 tests passing, 3 real bugs found+fixed via actual execution, 2 further design gaps caught+fixed)

**UNIT 3: COMPLETE**

#### Unit 4: Frontend SPA
- [x] Functional Design — Complete & Approved (2026-08-01; 5-page structure, sessionStorage, inline correction, URL-driven filter state)
- [x] NFR Requirements — Complete & Approved (2026-08-01; React, Tailwind+Radix, Chart.js, TanStack Query, fast-check)
- [x] NFR Design — Complete & Approved (2026-08-01; runtime config file, error boundary, 4 logical components)
- [x] Infrastructure Design — Complete & Approved (2026-08-01; port 8787, nginx multi-stage build, full topology finalized)
- [x] Code Generation — Complete & Approved (2026-08-01; 12/12 tests passing, 5 real bugs found+fixed via actual execution)

**UNIT 4: COMPLETE**

## ALL UNITS COMPLETE (2026-08-01)
Total: 12 (Database) + 46 (API Service) + 45 (Ingestion Worker) + 12 (Frontend) = 115 tests passing.

### Build and Test (after all units)
- [x] Build and Test — Complete (2026-08-01; full stack actually built + started + verified end-to-end; 115/115 unit tests + 4/4 integration scenarios passing; 2 more real bugs found+fixed via live containers — see build-and-test-summary.md for the full 13-bug list across the whole project)

## CONSTRUCTION PHASE: COMPLETE & APPROVED (2026-08-01)

## PROJECT STATUS: COMPLETE
(OPERATIONS phase is a placeholder per common/process-overview.md — deployment is docker-compose up, already covered in CONSTRUCTION.)

---

## Post-Completion Change: Recategorization Review Panel

Tracked separately from the original build above (base project status unchanged: COMPLETE). Artifacts use feature-scoped filenames so the original project-wide requirements/state history is preserved untouched.

- [x] Requirements Analysis — Complete & Approved (2026-08-02; `aidlc-docs/inception/requirements/recategorization-review-requirements.md`; 10 FRs, 4 NFRs; broadened sweep scope + hybrid auto-apply/review split resolved via one documented assumption)
- [x] User Stories — Complete & Approved (2026-08-02; `aidlc-docs/inception/user-stories/recategorization-review-stories.md`; Epic 6, 6 stories, US-6.1–US-6.6; personas.md unchanged; page named "Review" per flagged assumption)
- [x] Workflow Planning — Complete & Approved (2026-08-02; `aidlc-docs/inception/plans/recategorization-review-execution-plan.md`; Application Design EXECUTE, Units Generation SKIP, per-unit NFR Requirements/Design + Infrastructure Design SKIP, Code Generation + Build and Test ALWAYS; sequence Database → {Ingestion Worker, API Service} → Frontend)
- [x] Application Design — Complete & Approved (2026-08-02; updated `components.md`, `component-methods.md`, `services.md`, `component-dependency.md`, `application-design.md` in place with dated addenda; new Recategorization Review component in API Service; Categorization Engine extended; ASCII diagram width-verified after edit)

## INCEPTION PHASE (this feature): COMPLETE
- [ ] Construction (per affected unit: database, ingestion-worker, api-service, frontend) — pending
  - [x] Database — Functional Design: Complete & Approved (2026-08-02; `domain-entities.md` +RecategorizationProposal, `business-rules.md` BR-14..16, `business-logic-model.md` +status lifecycle)
  - [x] Database — Code Generation: Complete & Approved (2026-08-02; `models.py` +RecategorizationProposal, migration `0004_recategorization_proposals.py`, `test_models.py` +TestRecategorizationProposal 4 tests, 16/16 unit tests passing, migration live-verified against real Postgres incl. upgrade/downgrade/idempotent-reupgrade)

**UNIT: DATABASE — COMPLETE (for this feature)**
  - [x] Ingestion Worker Service — Functional Design: Complete & Approved (2026-08-02; WR-9/WR-10 added to `business-rules.md`, addenda to `business-logic-model.md`/`domain-entities.md`)
  - [x] Ingestion Worker Service — Code Generation: Complete & Approved (2026-08-02; `config.py` +threshold, `categorization/repository.py` +2 functions, `categorization/service.py` broadened, `pipeline.py` call-site update, 5 new/1 corrected test, 72/72 unit tests passing)

**UNIT: INGESTION WORKER SERVICE — COMPLETE (for this feature)**
  - [x] API Service — Functional Design: Complete & Approved (2026-08-02; AR-11..13 added, `ProposalDTO`+5 DTOs, Recategorization Review Component logic in `business-logic-model.md`)
  - [x] API Service — Code Generation: Complete & Approved (2026-08-02; new `recategorization/` module, 6 endpoints, `errors.py` +ProposalNotPendingError, `main.py` router registration, 18 new tests, 87/87 api-service unit tests passing, OpenAPI schema smoke-tested)

**UNIT: API SERVICE — COMPLETE (for this feature)**
  - [x] Frontend SPA — Functional Design: Complete & Approved (2026-08-02; ReviewPage/ProposalTable/BulkActionBar + NavBar badge added to `frontend-components.md`; polling/selection-state logic added to `business-logic-model.md`)
  - [x] Frontend SPA — Code Generation: Complete & Approved (2026-08-02; new `recategorization.ts` api client, `ReviewPage.tsx`, `NavBar.tsx` badge, `/review` route, 11 new tests, 47/47 frontend tests passing, clean `tsc`+`vite build`)

**UNIT: FRONTEND SPA — COMPLETE (for this feature)**
**ALL 4 UNITS COMPLETE (for this feature) — proceeding to Build and Test**

- [x] Build and Test — Complete (2026-08-02; `aidlc-docs/construction/build-and-test/recategorization-review-build-and-test-summary.md`; full stack rebuilt + redeployed, migration 0004 live-verified, real end-to-end flow verified against the live worker/API/frontend with isolated cleaned-up test fixtures, 1 real bug found and fixed [stale relationship in approve response] + 1 pre-existing out-of-scope bug flagged; 222/222 unit tests passing across all 4 units)

## CONSTRUCTION PHASE (this feature): COMPLETE

## FEATURE STATUS: COMPLETE — Recategorization Review Panel (Epic 6)

---

## Post-Completion Change: Nightly Transaction Backup to CSV

Tracked separately from the original build and from Epic 6 (base project status unchanged: COMPLETE). Feature-scoped filenames used.

- [x] Requirements Analysis — Complete & Approved (2026-08-08; `aidlc-docs/inception/requirements/nightly-backup-requirements.md`; 11 FRs, 4 NFRs; 2 rounds of clarifying questions resolved backup destination [separate dedicated Drive folder, not same-folder subfolder], retention semantics, missed-schedule catch-up, failure/notification behavior, and frontend panel placement on the Review page)
- [x] User Stories — Complete & Approved (2026-08-08; `aidlc-docs/inception/user-stories/nightly-backup-stories.md`; Epic 7, 4 stories US-7.1..7.4; personas.md unchanged, single existing persona reused)
- [x] Workflow Planning — Complete & Approved (2026-08-08; `aidlc-docs/inception/plans/nightly-backup-execution-plan.md`; Application Design EXECUTE, Units Generation SKIP, per-unit NFR Requirements/Design + Infrastructure Design SKIP, Code Generation + Build and Test ALWAYS; sequence Database → {Ingestion Worker Service, API Service} → Frontend SPA)
- [x] Application Design — Complete & Approved (2026-08-08; updated `components.md`, `component-methods.md`, `services.md`, `component-dependency.md`, `application-design.md` in place with dated addenda; new Backup Manager Component (Ingestion Worker) + Backup Status Component (API Service); Drive Connector Component extended with upload/create-folder/list/delete; ASCII diagram width-verified after edit)

## INCEPTION PHASE (this feature): COMPLETE
- [ ] Construction (per affected unit: database, ingestion-worker, api-service, frontend) — pending
  - [x] Database — Functional Design: Complete & Approved (2026-08-08; `domain-entities.md` +BackupRun, `business-rules.md` BR-17..18, `business-logic-model.md` +write-once lifecycle explanation)
  - [x] Database — Code Generation: Complete & Approved (2026-08-08; `models.py` +BackupRun/BackupRunOutcome/BackupRunFailureCategory, migration `0006_backup_runs.py`, `test_models.py` +TestBackupRun 6 tests, 24/24 unit tests passing, migration live-verified against real Postgres incl. upgrade/downgrade/idempotent-reupgrade; found+flagged pre-existing out-of-scope bug in migration 0005 against a fresh DB, spawned as separate task, not fixed here)

**UNIT: DATABASE — COMPLETE (for this feature)**
  - [x] Ingestion Worker Service — Functional Design: Complete & Approved (2026-08-08; WR-11..15 added to `business-rules.md`, new Backup Manager Component section + Drive Connector addendum in `business-logic-model.md`, `domain-entities.md` addendum)
  - [x] Ingestion Worker Service — Code Generation: Complete & Approved (2026-08-08; new `backup/` package [`repository.py`, `service.py`], `clients/drive_client.py` +4 methods, `config.py` +3 settings, `main.py` poll_once() third branch, 133/133 unit tests passing)

**UNIT: INGESTION WORKER SERVICE — COMPLETE (for this feature)**
  - [x] API Service — Functional Design: Complete & Approved (2026-08-08; AR-14 added, `BackupStatusResponse` DTO, Backup Status Component logic in `business-logic-model.md`)
  - [x] API Service — Code Generation: Complete & Approved (2026-08-08; new `backup/` module [`repository.py`, `service.py`, `schemas.py`, `router.py`], `main.py` router registration, `GET /backups/status`, 8 new tests, 113/113 api-service unit tests passing, OpenAPI schema smoke-tested)

**UNIT: API SERVICE — COMPLETE (for this feature)**
  - [x] Frontend SPA — Functional Design: Complete & Approved (2026-08-08; BackupStatusPanel addendum in `frontend-components.md`, polling-interval reasoning in `business-logic-model.md`)
  - [x] Frontend SPA — Code Generation: Complete & Approved (2026-08-08; new `api/backup.ts`, `types.ts` +BackupStatusResponse, `BackupStatusPanel` inline in `ReviewPage.tsx`, 5 new tests, 68/68 frontend tests passing, clean `tsc`+`vite build`)

**UNIT: FRONTEND SPA — COMPLETE (for this feature)**
**ALL 4 UNITS COMPLETE (for this feature) — proceeding to Build and Test**

- [x] Build and Test — Complete (2026-08-08; `aidlc-docs/construction/build-and-test/nightly-backup-build-and-test-summary.md`; full stack rebuilt + redeployed, migration 0006 live-verified, genuine live end-to-end verification against the real connected Google Drive account per explicit user confirmation [real backup upload, real retention deletion, real API status, real browser session] with full artifact cleanup afterward; 2 real bugs found and fixed [Drive OAuth scope too narrow for writes; no UI path to re-grant consent]; 1 pre-existing out-of-scope migration bug found and flagged, not fixed; 340/340 unit tests passing across all 4 units)

## CONSTRUCTION PHASE (this feature): COMPLETE

## FEATURE STATUS: COMPLETE — Nightly Transaction Backup (Epic 7)

---

## Post-Completion Change: Recurring Payments, Budget Alerts & Subscription Detection (Epic 8)

Tracked separately (base project status unchanged: COMPLETE). Feature-scoped filenames used. Working on git branch `feature/recurring-payments-budget-alerts` (created off `main` per user request, for easy rollback). No real payee names/amounts in any doc — user's real reference list stayed in chat only (public repo).

- [x] Requirements Analysis — Complete & Approved (2026-08-08; `aidlc-docs/inception/requirements/recurring-payments-requirements.md`; 14 FRs, 4 NFRs; 1 round of 9 questions + 1 targeted follow-up, all resolved — user granted standing blanket approval for stage-completion gates on this feature too)
- [x] User Stories — Complete & Approved (2026-08-08; `aidlc-docs/inception/user-stories/recurring-payments-stories.md`; Epic 8, 7 stories US-8.1..8.7; personas.md unchanged, single existing persona reused)
- [x] Workflow Planning — Complete & Approved (2026-08-08; `aidlc-docs/inception/plans/recurring-payments-execution-plan.md`; Application Design EXECUTE, Units Generation SKIP, per-unit NFR Requirements/Design + Infrastructure Design SKIP, Code Generation + Build and Test ALWAYS; sequence Database → {Ingestion Worker Service, API Service} → Frontend SPA)
- [x] Application Design — Complete & Approved (2026-08-08; updated `components.md`, `component-methods.md`, `services.md`, `component-dependency.md`, `application-design.md` in place with dated addenda; new Recurring Payment Manager Component (Ingestion Worker) + Recurring Payments Component (API Service); Categorization Engine's similarity matcher reused, not duplicated; ASCII diagram width-verified after edit)

## INCEPTION PHASE (Epic 8): COMPLETE
- [ ] Construction (per affected unit: database, ingestion-worker, api-service, frontend) — pending
  - [x] Database — Functional Design: Complete & Approved (2026-08-08; `domain-entities.md` +RecurringPayment/RecurringPaymentMatch/DetectionSuggestion, `business-rules.md` BR-19..23, `business-logic-model.md` +match lifecycle +is_trusted lifecycle)
  - [x] Database — Code Generation: Complete & Approved (2026-08-08; `models.py` +3 entities/3 enums, migration `0007_recurring_payments.py`, `test_models.py` +15 tests, 40/40 unit tests passing, migration live-verified against real Postgres incl. upgrade/downgrade/idempotent-reupgrade)

**UNIT: DATABASE — COMPLETE (for Epic 8)**
  - [x] Ingestion Worker Service — Functional Design: Complete & Approved (2026-08-08; WR-16..19 added to `business-rules.md`, new Recurring Payment Manager Component section + Categorization Engine addendum in `business-logic-model.md`, `domain-entities.md` addendum; due/overdue status computation explicitly deferred to API Service)
  - [x] Ingestion Worker Service — Code Generation: Complete & Approved (2026-08-08; new `recurring_payments/` package [`cycle.py`, `repository.py`, `service.py`], `similarity.py` +public `amounts_in_range`, `pipeline.py`/`main.py` wiring, 168/168 unit tests passing; retroactive Database addition [`DetectionScanRun`]; real case-sensitivity matching bug found+fixed)

**UNIT: INGESTION WORKER SERVICE — COMPLETE (for Epic 8)**
  - [x] API Service — Functional Design: Complete & Approved (2026-08-08; AR-15..20 added, 7 new DTOs, Recurring Payments Component logic in `business-logic-model.md`; status computation flagged as a necessary second implementation of the Worker's cycle-math, since the two services share no code)
  - [x] API Service — Code Generation: Complete & Approved (2026-08-08; new `recurring_payments/` module [`cycle.py`, `repository.py`, `service.py`, `schemas.py`, `router.py`], 12 new endpoints, 3 new errors, 168/168 api-service unit tests passing, OpenAPI schema smoke-tested; status model refined from 3 to 4 states + status algorithm corrected during implementation)

**UNIT: API SERVICE — COMPLETE (for Epic 8)**
  - [x] Frontend SPA — Functional Design: Complete & Approved (2026-08-08; Recurring Payments Dashboard-tab addendum in `frontend-components.md`, badge/invalidation reasoning in `business-logic-model.md`)
  - [x] Frontend SPA — Code Generation: Complete & Approved (2026-08-08; new `api/recurringPayments.ts`, `types.ts` +12 DTOs, `NavBar.tsx` +RecurringPaymentsBadge, `DashboardPage.tsx` +4th "Recurring Payments" tab, 11 new tests [3 NavBar + 8 DashboardPage], 81/81 frontend tests passing, clean `tsc`+`vite build`; 2 test-only bugs found+fixed [TanStack Query v5 mutationFn 2nd-arg assertion mismatch; mock-restore-before-beforeEach test-isolation bug], no application code affected)

**UNIT: FRONTEND SPA — COMPLETE (for Epic 8)**

**ALL 4 UNITS COMPLETE (for this feature) — proceeding to Build and Test**

## CONSTRUCTION PHASE (Epic 8): COMPLETE

- [x] Build and Test — Complete (2026-08-08; `aidlc-docs/construction/build-and-test/recurring-payments-build-and-test-summary.md`; full stack rebuilt and redeployed against the live running project [`docker compose build/up`], migrations 0007/0008 auto-applied to the real database via the app's own advisory-lock startup path — verified via `alembic_version`; 460 unit tests passing across all 4 units [40 Database + 168 Ingestion Worker + 171 API Service + 81 Frontend], zero regressions; live E2E verification against the real running stack using invented placeholder recurring payments only [never the user's real list], incl. a real, unprompted detection scan against the full real transaction history correctly identifying genuine recurring patterns; one real bug found+fixed [bulk-import's AR-19 per-row isolation was bypassed by FastAPI's own request-body validation on a malformed amount/due-day — fixed by typing `BulkImportRow`'s numeric-ish fields as raw strings, parsed and validated per-row in the service layer instead], fix re-verified live through the actual browser UI, all placeholder test data cleaned up afterward)

**Recurring Payments, Budget Alerts & Subscription Detection (Epic 8): COMPLETE** — on branch `feature/recurring-payments-budget-alerts`, not yet merged to `main`.

---

## Post-Completion Change: Similarity-Matching Normalization for Reference-Code Noise

Tracked separately (base project status unchanged: COMPLETE). Feature-scoped filenames used. Continuing on
git branch `feature/recurring-payments-budget-alerts`. Unrelated in scope to Epic 8 but touches the same
`similarity.py` module (only `find_best_match`/`token_sort_ratio` scoring — Epic 8 only reuses
`amounts_in_range`, unaffected).

- [x] Requirements Analysis — Complete & Approved (2026-08-11; `aidlc-docs/inception/requirements/similarity-matching-requirements.md`; 7 FRs, 3 NFRs; 1 round of 6 questions, all answered; one apparent tension between answers [Q1 general/bank-agnostic vs Q5 conservative] reconciled and documented as Assumption #1, flagged for user correction at review if wrong)
- [x] User Stories — Skipped (2026-08-11; pure internal accuracy fix, no new user-facing feature/workflow)
- [x] Workflow Planning — Complete & Approved (2026-08-11; `aidlc-docs/inception/plans/similarity-matching-execution-plan.md`; Application Design SKIP, Units Generation SKIP, per-unit [Ingestion Worker Service only] Functional Design EXECUTE, NFR Requirements/Design + Infrastructure Design SKIP, Code Generation + Build and Test ALWAYS; single-unit change, Database/API Service/Frontend SPA untouched)

## INCEPTION PHASE (this change): COMPLETE
- [ ] Construction (Ingestion Worker Service unit only) — pending
  - [x] Ingestion Worker Service — Functional Design: Complete & Approved (2026-08-11; WR-20 added to `business-rules.md`, addendum to `business-logic-model.md`'s Categorization Engine section; normalization pattern designed and live-validated against `rapidfuzz` — all 3 diagnosis examples now score 100.0 as same-payee pairs [up from the reported 81.7], AXS false-positive regression and CCY-conversion small-value regression both confirmed unaffected; `domain-entities.md` unchanged, no new/modified entity)

  - [x] Ingestion Worker Service — Code Generation: Complete & Approved (2026-08-11; `similarity.py` +`normalize_reference_noise`, `find_best_match` normalizes both sides; `test_similarity.py` +11 tests [7 direct normalization tests incl. 2 Hypothesis property tests, 4 `find_best_match` regression tests]; 179/179 unit tests passing [up from 168], zero regressions incl. AXS false-positive and CCY-conversion small-value tests; live diagnosis-example scores confirmed: NEO EMPIRE/WARBURG VENDING pairs now 100.0 [up from reported 81.7], cross-payee sanity check stays at 46.96)

**UNIT: INGESTION WORKER SERVICE — COMPLETE (for this feature) — proceeding to Build and Test**

**ALL UNITS COMPLETE (for this feature — only the Ingestion Worker Service unit was affected)**

## CONSTRUCTION PHASE (this feature): COMPLETE

- [x] Build and Test — Complete (2026-08-11; `aidlc-docs/construction/build-and-test/similarity-matching-build-and-test-summary.md`; `ingestion-worker` Docker image rebuilt + redeployed, container healthy; 179/179 unit tests passing; live in-container verification via `docker compose exec` reproducing the original NEO EMPIRE scenario — match found, score 100.0, up from the originally reported 81.7; no historical re-scan triggered, forward-only per FR-6; no integration/e2e/performance/contract tests needed — no API/DB/UI surface touched)

## FEATURE STATUS: COMPLETE — Similarity-Matching Normalization for Reference-Code Noise

---

## Post-Completion Change: Local Embedding-Based Semantic Similarity

Tracked separately (base project status unchanged: COMPLETE; Similarity-Matching Normalization above also
COMPLETE). Continuing on git branch `feature/recurring-payments-budget-alerts`. Layered on top of, and
possibly replacing/complementing, the just-shipped WR-20 fix — relationship to be resolved via clarifying
questions, not assumed.

- [x] Requirements Analysis — Complete & Approved (2026-08-11; `aidlc-docs/inception/requirements/embedding-similarity-requirements.md`; 11 FRs, 5 NFRs; 10-question round + 2 rounds of clarification — runtime identified as real product "oMLX" via WebSearch verification [not a scam domain], then a deployment-topology ambiguity it exposed [macOS-native, cannot containerize] resolved as a user-managed external endpoint, config-pointed; embedding-first with fuzzy-text/WR-20 fallback, applied across Categorization Engine + Recurring Payment Manager + Detection Scan; badge = processing-status only, not match-found; async/eventually-consistent; one-time historical backfill [explicit departure from this project's forward-only precedent]; AXS amount-gate protection explicitly carried over as a hard NFR, not weakened)

- [x] User Stories — Complete & Approved (2026-08-11; `aidlc-docs/inception/user-stories/embedding-similarity-stories.md`; Epic 9, 5 stories US-9.1..9.5; personas.md unchanged, single existing persona reused; assessment: Execute=Yes, new user-facing badge + complex cross-cutting business logic)

- [x] Workflow Planning — Complete & Approved (2026-08-11; `aidlc-docs/inception/plans/embedding-similarity-execution-plan.md`; Application Design EXECUTE, Units Generation SKIP; per-unit Functional Design EXECUTE for all 4 units; NFR Requirements/Design + Infrastructure Design EXECUTE for Ingestion Worker Service only, SKIP elsewhere; Code Generation + Build and Test ALWAYS; sequence Database → {Ingestion Worker Service, API Service} → Frontend SPA; Risk: Medium-High)

- [x] Application Design — Complete & Approved (2026-08-11; updated `components.md`, `component-methods.md`, `services.md`, `component-dependency.md`, `application-design.md` in place with dated addenda; 2 new Ingestion Worker Service components [Vector Store Client, Embedding Manager]; extended Categorization Engine + Recurring Payment Manager [embedding-first, fuzzy-text fallback]; Transaction Management Component + Frontend SPA extended for the badge; new `transactions.embedding_status` field + separate Vector DB datastore [Worker-only access]; fifth `poll_once()` branch; key design resolution documented: query-time transient embedding vs. storage-time async/batched embedding are two distinct operations, resolving the apparent FR-3/FR-6 tension; ASCII diagram width-verified after edit)

## INCEPTION PHASE (this change): COMPLETE

### 🟢 CONSTRUCTION PHASE (this change, per-unit loop)
Build order: Database → {Ingestion Worker Service, API Service} → Frontend SPA
- [ ] Construction — pending
  - [x] Database — Functional Design: Complete & Approved (2026-08-11; `domain-entities.md` +`Transaction.embedding_status`, `business-rules.md` BR-24, `business-logic-model.md` +lifecycle; no new entity, single field, no open questions)
  - [x] Database — Code Generation: Complete, awaiting review (2026-08-11; `models.py` +`EmbeddingStatus` enum +`Transaction.embedding_status`, migration `0009_transaction_embedding_status.py`, `test_models.py` +`TestTransactionEmbeddingStatus` 2 tests, 44/44 unit tests passing; migration live-verified against real Postgres incl. upgrade/downgrade/idempotent-reupgrade, all 6142 existing transactions backfilled to `pending` via server_default alone; 1 real bug found+fixed [`create_type` kwarg misplacement] via live execution, not unit tests)

**UNIT: DATABASE — COMPLETE (for this feature)**
  - [x] Ingestion Worker Service — Code Generation: Complete & Approved (2026-08-13; blanket approval; new `embedding/` package [client.py, vector_store.py, similarity.py, repository.py, service.py]; integrated into categorization/service.py, recurring_payments/service.py, main.py; retroactive Database addition `RecurringPayment.embedding_status` [BR-25, migration 0010]; 3 real design gaps found+fixed during implementation and corrected in business-rules.md/business-logic-model.md/Application Design docs [runDetectionScan doesn't call find_best_match at all — redesigned as an additive embedding group-merge pass; fuzzy/embedding score-scale mismatch — rescaled to 0-100; matchNewTransaction's per-payment fallback needed whole-operation semantics]; qdrant-client API verified live against a real temporary Qdrant container [query_points not deprecated search, UUID string point IDs]; `docker compose build ingestion-worker` verified clean; 233/233 unit tests passing [up from 179]; full live rebuild/redeploy/migration verification deferred to this feature's Build and Test stage)
  - [x] Ingestion Worker Service — Infrastructure Design: Complete & Approved (2026-08-13; blanket approval; new `vector-db` docker-compose service [qdrant/qdrant, no host port, bind-mounted volume]; found+fixed a real issue by actually pulling the image: it has neither wget nor curl, switched healthcheck to a bash /dev/tcp check; ingestion-worker gains QDRANT_*/EMBEDDING_* env vars + non-blocking depends_on; docker-compose.yml and .env.example updated directly)

**UNIT: INGESTION WORKER SERVICE — COMPLETE (for this feature) — proceeding to API Service**
  - [x] API Service — Functional Design: Complete & Approved (2026-08-13; blanket approval; AR-21 `embeddingStatus` read-only exposure on `TransactionDTO`; AR-22 `RecurringPayment.embedding_status` reset-to-pending on create/name-changing-update — closes the write-path gap flagged during Ingestion Worker Code Generation, Database `BR-25`)
  - [x] API Service — Code Generation: Complete & Approved (2026-08-13; blanket approval; `TransactionDTO` +`embedding_status` [3 construction sites updated together — transactions/router.py, recategorization/router.py, recurring_payments/service.py]; `update_recurring_payment` resets `embedding_status` to `pending` only on a `name`-changing update; `RecurringPaymentDTO` deliberately does not expose `embedding_status` [no UI purpose]; 4 new tests; 175/175 passing [up from 171]; OpenAPI schema smoke-tested [37 paths]; `docker compose build api-service` verified clean)

**UNIT: API SERVICE — COMPLETE (for this feature) — proceeding to Frontend SPA**
  - [x] Frontend SPA — Functional Design: Complete & Approved (2026-08-13; blanket approval; small quiet per-row badge inline in TransactionRow's Description cell reflecting `embeddingStatus`, no new column/component/polling — deliberately not competing for attention with the actionable nav badges)
  - [x] Frontend SPA — Code Generation: Complete & Approved (2026-08-13; blanket approval; `types.ts` +`embeddingStatus`; new `EmbeddingStatusBadge` inline in `TransactionRow`; found+fixed the field being required across 5 test-file mock-transaction construction sites before running anything [grepped `conversionUnavailable:` as a reliable anchor]; 2 new tests; 83/83 passing [up from 81]; clean `tsc -b` + `vite build`; `docker compose build frontend` verified clean)

**UNIT: FRONTEND SPA — COMPLETE (for this feature)**

**ALL 4 UNITS COMPLETE (for this feature) — proceeding to Build and Test**
  - [x] Ingestion Worker Service — NFR Design: Complete & Approved (2026-08-13; blanket approval; new no-retry/immediate-soft-fail resilience pattern [diverges from retry-with-backoff on purpose, FR-10], non-blocking Vector Store startup, 2 new logical components [EmbeddingClient, VectorStoreClient])
  - [x] Ingestion Worker Service — NFR Requirements: Complete & Approved (2026-08-13; blanket approval; Vector DB = Qdrant, embedding endpoint config kept separate from the existing categorization-LLM oMLX config, no-retry/soft-fail policy, tunables EMBEDDING_SIMILARITY_THRESHOLD/TOP_K/BATCH_SIZE/DIMENSIONS)
  - [x] Ingestion Worker Service — Functional Design: Complete & Approved (2026-08-13; blanket approval granted to continue through all remaining stages of this feature). Question 1 answered A [retroactive Database addition, unified poll mechanism]. Retroactively added `RecurringPayment.embedding_status` + Database `BR-25` + lifecycle section [Database unit, `domain-entities.md`/`business-rules.md`/`business-logic-model.md`]; corrected 3 Application Design docs [`components.md`, `component-methods.md`, `services.md`] where the original Epic 9 addenda were incomplete/imprecise (RecurringPayment backlog not covered by the poll-cycle due-check; `runDetectionScan`'s collection-targeting conflated with `matchNewTransaction`'s). Added WR-21..26 to `business-rules.md`; added Vector Store Client + Embedding Manager component sections plus addenda to Categorization Engine/Recurring Payment Manager sections in `business-logic-model.md`; added `Vector`/`EmbeddingUnavailable` transient DTOs to `domain-entities.md`)

## CONSTRUCTION PHASE (Local Embedding-Based Semantic Similarity, Epic 9): COMPLETE

- [x] Build and Test — Complete (2026-08-13; `aidlc-docs/construction/build-and-test/embedding-similarity-build-and-test-summary.md`; full stack rebuilt+redeployed via `docker compose up -d --build` against the real live stack [6142 real transactions, 14 real recurring payments]; migration 0010 live-verified [alembic_version=0010, both tables backfilled to pending]; new `vector-db` service healthy, both Qdrant collections confirmed created with size=768/Cosine via the live worker; graceful degradation with `EMBEDDING_BASE_URL` unset confirmed live over multiple poll cycles, zero errors; `GET /transactions` confirmed live returning `embeddingStatus`; AR-22 confirmed live in both directions [rename resets to pending; non-rename update leaves it untouched] using an invented placeholder payment, deleted afterward with zero leftover test data; frontend bundle confirmed shipping the badge's markup/testid; 538/538 unit tests passing across all 4 units [47+233+175+83]; real-embedding-endpoint happy path and browser-visual checks explicitly deferred — noted, not silently skipped)

**Local Embedding-Based Semantic Similarity (Epic 9): COMPLETE** — on branch `feature/recurring-payments-budget-alerts`, not yet merged to `main`.

---

## Post-Completion Change: Matching Precision Refinement

Tracked separately (base project status unchanged: COMPLETE; Epic 9 above also COMPLETE). Continuing on git
branch `feature/recurring-payments-budget-alerts`. A direct follow-up refinement to Epic 9 — changes when the
LLM classifier runs, what text gets embedded, matching thresholds/scoring, and adds a new disagreement-review
surface reusing the Epic 6 Review page pattern.

- [x] Requirements Analysis — Complete & Approved (2026-08-16; `aidlc-docs/inception/requirements/matching-precision-refinement-requirements.md`; 12 FRs, 5 NFRs; 1 round of 8 questions + 1 round of 2 clarifications, all resolved — LLM now classifies every transaction always [same local server, `OPENROUTER_MODEL` changed, concurrent calls]; price-bucket added to embedded text [configurable buckets, existing rows re-embedded]; `embedding_similarity_threshold` raised [exact value deferred to Code Generation]; LLM category used as a soft score-boost signal during matching [applies to both categorization and recurring-payment matching]; a genuine category disagreement [both signals confident, differ] becomes a new two-candidate reviewable item on the existing `/review` page, not a bare `UNSURE` transaction; exact schema for carrying two candidate categories deferred to Application Design)
- [x] User Stories — Skipped (2026-08-16; approved by user — backend algorithm/matching refinement, no new user-facing workflow beyond the Review-page extension already captured directly in requirements FR-MPR-10/11)
- [x] Workflow Planning — Complete & Approved (2026-08-16; `aidlc-docs/inception/plans/matching-precision-refinement-execution-plan.md`; Application Design EXECUTE, Units Generation SKIP, per-unit NFR Requirements/NFR Design/Infrastructure Design SKIP, Functional Design + Code Generation EXECUTE per unit, Build and Test ALWAYS; sequence Database → {Ingestion Worker Service, API Service} → Frontend SPA; Risk: Medium; user granted blanket approval for remaining stage-completion gates on this feature)
- [x] Application Design — Complete & Approved (2026-08-16; `aidlc-docs/inception/plans/matching-precision-refinement-application-design-plan.md`; updated `components.md`, `component-methods.md`, `services.md`, `component-dependency.md`, `application-design.md` in place with dated addenda; new `CategorizationDisagreement` entity [deliberately not an extension of `RecategorizationProposal`] + new `Transaction.llm_suggested_category_id` field; Categorization Engine gains `classifyBatch` [concurrent, called upfront per-file by the Ingestion Orchestrator] and `categorize()`'s signature/decision logic changes; Recategorization Review Component (API Service) extended with disagreement list/resolve/reject, no bulk actions; ASCII diagram width-verified programmatically after edit)

## INCEPTION PHASE (this change): further stages pending

### 🟢 CONSTRUCTION PHASE (this change, per-unit loop)
Build order: Database → {Ingestion Worker Service, API Service} → Frontend SPA
- [ ] Construction — pending
  - [x] Database — Functional Design: Complete & Approved (2026-08-16; `domain-entities.md` +`CategorizationDisagreement` entity +`Transaction.llm_suggested_category_id` field, `business-rules.md` BR-26..27, `business-logic-model.md` +`CategorizationDisagreement.status` lifecycle +`Transaction.category_source` addendum)
  - [x] Database — Code Generation: Complete & Approved (2026-08-16; `models.py` +`CategorizationDisagreement`/`CategorizationDisagreementStatus` +`Transaction.llm_suggested_category_id`, migration `0011_categorization_disagreements.py`, `test_models.py` +`TestTransactionLlmSuggestedCategory`/`TestCategorizationDisagreement` [5 tests], 52/52 unit tests passing [up from 47]; migration live-verified against the real running Postgres [copied into `transactagent-api` container, `alembic upgrade head`/`downgrade -1`/re-`upgrade head`, all clean; schema confirmed via `psql`; all 6142 real existing transactions confirmed `llm_suggested_category_id IS NULL` as expected; API container's `/health` unaffected throughout]

**UNIT: DATABASE — COMPLETE (for this feature)**
  - [x] Database — retroactive addition: migration `0012_reembed_after_price_bucket_text_change.py` (2026-08-16, during Ingestion Worker Functional Design, WR-32) — one-time data migration resetting all `completed` `embedding_status` rows back to `pending` so the existing poll mechanism re-embeds them with the new price-bucket text; no-op downgrade by design (see migration docstring)
  - [x] Ingestion Worker Service — Functional Design: Complete & Approved (2026-08-16; `business-rules.md` WR-27..32, `business-logic-model.md` +`classifyBatch`/`categorize()` decision-logic addenda to Categorization Engine + boost addendum to Recurring Payment Manager, `domain-entities.md` +`DisagreementInfo` +`CategorizationResult` fields)
  - [x] Ingestion Worker Service — Code Generation: Complete & Approved (2026-08-16; `config.py` +5 settings [`embedding_similarity_threshold` 0.75→0.82, `llm_classification_concurrency`, `embedding_price_bucket_boundaries`, `embedding_llm_agreement_boost`]; new `embedding/text.py` [`price_bucket_label`/`build_embedding_text`]; `categorization/service.py` +`classify_batch` [concurrent, deduped, `ThreadPoolExecutor`], `categorize()` signature/decision-logic rewrite [WR-28], `find_similar_transaction_via_embedding` +boost param, `recategorize_unsure_from_precedent`'s `_find_match` +boost; `categorization/repository.py` +`record_disagreement`; `orchestrator/pipeline.py` +upfront per-file `classify_batch` call, `_persist_transaction` +`llm_suggested_category_id` write +disagreement recording after flush; `embedding/service.py` + `recurring_payments/service.py` both switched to price-bucketed embedding text, `recurring_payments/service.py`'s embedding candidate search restructured to return raw scores [not a pre-filtered set] so the boost can be applied per-candidate; `.env.example` +4 new/changed vars; 19 new tests [`TestClassifyBatch` 4, `TestCategorize` disagreement/abstain branches +2, embedding-boost tests +2, `test_embedding_text.py` 9 new, recurring-payments boost tests +2], 252/252 unit tests passing [up from 233]; `docker compose build ingestion-worker` verified clean; full live rebuild/redeploy + migration application deferred to this feature's Build and Test stage)

**UNIT: INGESTION WORKER SERVICE — COMPLETE (for this feature)**
  - [x] API Service — Functional Design: Complete & Approved (2026-08-16; `business-rules.md` AR-23..27, `business-logic-model.md` Recategorization Review Component addendum, `domain-entities.md` +`DisagreementDTO`/`DisagreementPage`/`ResolveDisagreementRequest`)
  - [x] API Service — Code Generation: Complete & Approved (2026-08-16; `errors.py` +`DisagreementNotPendingError`/`InvalidResolutionCategoryError`; `recategorization/repository.py` +3 disagreement query functions; `recategorization/service.py` +`list_pending_disagreements`/`resolve_disagreement`/`reject_disagreement`, `get_pending_count` now sums proposals+disagreements; `recategorization/schemas.py` +3 DTOs; `recategorization/router.py` +3 endpoints [`GET /recategorization/disagreements`, `POST .../resolve`, `POST .../reject`]; 16 new tests [8 service-layer, 8 endpoint-level], 191/191 unit tests passing [up from 175]; OpenAPI schema smoke-tested [40 paths, up from 37]; `docker compose build api-service` verified clean)

**UNIT: API SERVICE — COMPLETE (for this feature)**
  - [x] Frontend SPA — Functional Design: Complete & Approved (2026-08-16; `frontend-components.md` +`DisagreementTable`/`DisagreementRow` addendum — a second, visually-separate table on the Review page, same convention `BackupStatusPanel` established; no bulk actions, per Application Design Decision 2)
  - [x] Frontend SPA — Code Generation: Complete & Approved (2026-08-16; `types.ts` +`DisagreementDTO`/`DisagreementPage`/`DisagreementStatus`; `api/recategorization.ts` +`listPendingDisagreements`/`resolveDisagreement`/`rejectDisagreement`; new `DisagreementTable` component inline in `ReviewPage.tsx` [own query/mutations/invalidation, renders nothing when empty, two "Use X" buttons + Reject, no checkbox/select-all]; `ReviewPage.test.tsx` +1 `beforeEach` default mock [so pre-existing proposal-focused tests are unaffected by the new always-on query] +7 new tests; 90/90 frontend tests passing [up from 83]; clean `tsc -b`+`vite build` [ran inside a `node:20-alpine` container after finding no local Node install]; `docker compose build frontend` verified clean)

**UNIT: FRONTEND SPA — COMPLETE (for this feature)**

**ALL 4 UNITS COMPLETE (for this feature) — proceeding to Build and Test**

## CONSTRUCTION PHASE (Matching Precision Refinement): COMPLETE

- [x] Build and Test — Complete (2026-08-16; `aidlc-docs/construction/build-and-test/matching-precision-refinement-build-and-test-summary.md`; full stack rebuilt + redeployed via `docker compose build`/`up -d --build` against the real live stack [6142 real transactions, 14 real recurring payments, 122 real pending proposals]; migrations 0011/0012 auto-applied and live-verified [schema shape via `psql \d`, data-reset backlog watched draining live from 0/6142 to 6142/6142 `completed`]; **mid-Build-and-Test design change**: live-testing against the user's real oMLX server (`gemma-4-26b-a4b-it-4bit`) surfaced a real concern with the original one-HTTP-call-per-description design — reworked `classify_batch` into a two-phase batched-prompt-then-individual-fallback design [batch size 10, concurrency 5, both configurable], per 3 new clarifying decisions; `matching-precision-refinement-requirements.md` [new Post-Approval Change section, FR-MPR-3 revised], Ingestion Worker `business-rules.md` [WR-27 revised], and the Application Design plan [Key Design Resolution 2 revised] all updated in place; new `openrouter_client.classify_descriptions_batch`/`llm_classifier.classify_batch_prompt`/`config.py` +`llm_classification_batch_size`; 16 new/reworked tests [new `test_llm_classifier.py` 11 tests, `test_openrouter_client.py` +2, `TestClassifyBatch` reworked +3 net], 268/268 ingestion-worker tests passing [up from 252]; live-verified against the real running oMLX server at 3 separate checkpoints [6-item single batch 1.04s, 12-item chunked `classify_batch` 2.52s using the real live category whitelist, final 3-item check against the rebuilt+redeployed image], all correctly classified; survived an unrelated mid-session Docker/oMLX host restart with zero data loss [bind-mounted volumes confirmed intact, re-embed backlog resumed and completed cleanly]; API Service live-verified with a real minted JWT [`GET /recategorization/disagreements`, pending-count, full resolve flow using an invented placeholder transaction+disagreement, `category_source='llm'` write-through confirmed, all placeholder rows deleted afterward with zero leftovers]; Frontend `docker compose build` clean, live-deployed bundle confirmed containing the new `DisagreementTable` markup via direct container inspection; all 5 containers healthy throughout, zero restarts, zero errors; **grand total 601/601 unit tests passing across all 4 units** [52 Database + 268 Ingestion Worker + 191 API Service + 90 Frontend], zero regressions)

**Matching Precision Refinement: COMPLETE** — on branch `feature/recurring-payments-budget-alerts`, not yet merged to `main`.

---

## Post-Completion Change: Configurable Application Settings

Tracked separately (base project status unchanged: COMPLETE; all prior post-completion changes above also COMPLETE). Continuing on git branch `feature/recurring-payments-budget-alerts`. Explicitly deferred out of Matching Precision Refinement's Build and Test stage (see that section above and `matching-precision-refinement-build-and-test-summary.md`) due to its distinct security/architecture surface: which settings are safe to expose vs. sensitive, a real config-write + container-restart mechanism (both `Settings` classes are env-var-backed pydantic objects read once at process start), and a likely Docker-socket access decision.

- [ ] Requirements Analysis — In Progress (2026-08-16; `aidlc-docs/inception/requirements/configurable-app-settings-questions.md` created with 8 questions — settings scope, restart-trigger architecture [Docker socket placement], value-persistence/reload mechanism, worker mid-poll-cycle restart timing, Settings page placement, validation strictness, change-history/audit-trail, and auth requirements for saving a setting. Discovered while reading code: both `config.py` files have no `env_file` configured [process-env-only, `.env` is compose-only]; `docker-compose.yml`'s `ingestion-worker.environment:` block is missing mappings for many already-existing settings [gap must be closed regardless of other answers]; no Docker-socket/restart code exists anywhere today. Round 1 answered 2026-08-16: Q1=C [full Expose + Advanced tables], Q2=C [no automation, manual restart banner+command], Q3=A [override file + plain `docker restart`], Q4=B [wait for poll cycle to finish], Q5=A [section on existing SettingsPage.tsx], Q6=A [strict validation], Q7=A [change history persisted+visible], Q8=B [extra confirmation step]. One contradiction detected [Q4 assumes automated restart, Q2 rules automation out] -- `configurable-app-settings-clarification-questions.md` created, 1 question, awaiting answer.
- Feature branch `feature/configurable-app-settings` created 2026-08-16 (from this worktree's HEAD, same commit as `feature/recurring-payments-budget-alerts`).
- [x] Requirements Analysis — Complete & Approved (2026-08-16; `aidlc-docs/inception/requirements/configurable-app-settings-requirements.md`; 10 FRs, 6 NFRs; 35 settings in scope [28 standard + 7 advanced], manual restart only [no Docker socket/automation], override file + `env_file` mechanism [not root `.env`], persisted change history, extra UI confirmation step)

- [x] User Stories — Complete & Approved (2026-08-16; `configurable-app-settings-user-stories-assessment.md` [Execute=Yes]; `configurable-app-settings-story-generation-plan.md` approved [all conventions inherited, one flagged naming assumption]; `configurable-app-settings-stories.md` generated — Epic 10, 4 stories [US-10.1..10.4] covering FR-CAS-1..10/NFR-CAS-1..6; `personas.md` unchanged). **Blanket approval granted for remaining stage-completion gates on this feature** — proceed without stopping except for genuine open questions/ambiguities.

- [x] Workflow Planning — Complete & Approved (2026-08-16; `configurable-app-settings-execution-plan.md`; Application Design EXECUTE, Units Generation SKIP, per-unit NFR Requirements/NFR Design SKIP, Functional Design EXECUTE per unit, Infrastructure Design EXECUTE [Ingestion Worker Service unit, covers both services' docker-compose blocks], Code Generation + Build and Test ALWAYS; sequence Database → {Ingestion Worker Service, API Service} → Frontend SPA; Risk: Medium-High)

- [x] Application Design — Complete & Approved (2026-08-16; blanket approval; `configurable-app-settings-application-design-plan.md`; updated `components.md`, `component-methods.md`, `services.md`, `component-dependency.md`, `application-design.md` in place with dated addenda; Configuration Component extended [no new component]; new `setting_changes` entity; busy/idle reuses existing `IngestionRun`/`RecategorizationJob` DB state, no new table; new shared file volume for the settings-override channel [forced by a startup-ordering constraint, not a preference]; 2 ASCII diagrams width-verified programmatically)
- [x] Units Generation — Skipped (2026-08-16; existing 4 units, no new one, per approved execution plan)

## INCEPTION PHASE (this change): COMPLETE

### 🟢 CONSTRUCTION PHASE (this change, per-unit loop)
Build order: Database → {Ingestion Worker Service, API Service} → Frontend SPA
- [ ] Construction — pending
  - [x] Database — Functional Design: Complete & Approved (2026-08-16; blanket approval; `domain-entities.md` +`SettingChange` entity, `business-rules.md` BR-28..29, `business-logic-model.md` +Non-Lifecycle Note)
  - [x] Database — Code Generation: Complete & Approved (2026-08-16; blanket approval; `models.py` +`SettingOwningService`/`SettingChange`, migration `0013_setting_changes.py`, `test_models.py` +`TestSettingChange` 5 tests, 57/57 unit tests passing, migration live-verified against real Postgres incl. upgrade/downgrade/idempotent-reupgrade, `/health` green throughout, 6142 real transactions untouched)

**UNIT: DATABASE — COMPLETE (for this feature)**
  - [x] Ingestion Worker Service — Functional Design: Complete & Approved (2026-08-16; blanket approval; `business-rules.md` WR-33 -- override-file-as-highest-precedence-source via `settings_customise_sources()`, empirically verified against pydantic-settings' real behavior rather than assumed; `extra='ignore'` also required, empirically verified)
  - [x] Ingestion Worker Service — Infrastructure Design: Complete & Approved (2026-08-16; blanket approval; new named `settings-override` Docker volume shared by both services; closed the pre-existing docker-compose env-mapping gap for all 35 settings)
  - [x] Ingestion Worker Service — Code Generation: Complete & Approved (2026-08-16; blanket approval; `config.py` +`SETTINGS_OVERRIDE_FILE`/`extra='ignore'`/`settings_customise_sources()`, new `test_config.py` 4 tests, 272/272 unit tests passing [up from 268]; `docker-compose.yml` +`settings-override` volume + closed env-mapping gap for all 35 settings; `.env.example` +23 previously-undocumented vars; `docker compose config`/`build ingestion-worker` verified clean)

**UNIT: INGESTION WORKER SERVICE — COMPLETE (for this feature)**
  - [x] API Service — Functional Design: Complete & Approved (2026-08-16; blanket approval; `business-rules.md` AR-28..33 -- full 35-setting allow-list table with type/range, 2 cross-field constraints, restart command, busy/idle advisory semantics, shared config-loading mechanism, write-ordering; `domain-entities.md` +7 DTOs)
  - [x] API Service — Code Generation: Complete & Approved (2026-08-16; blanket approval; new `app_settings/` package [catalog.py, validation.py, service.py, repository.py, router.py, schemas.py], 5 endpoints; `config.py` +AR-32 mechanism; `errors.py` +2 exceptions; setting count corrected 35->40 [real discrepancy found building the catalog against actual config.py fields, documented as a Post-Approval Change]; `gemini_model` shared-setting dual-restart-target design found+fixed; 236/236 unit tests passing [up from 191]; OpenAPI 44 paths [up from 40]; `docker compose build api-service` verified clean)

**UNIT: API SERVICE — COMPLETE (for this feature)**
  - [x] Frontend SPA — Functional Design: Complete & Approved (2026-08-16; blanket approval; `frontend-components.md` +Application Settings section addendum -- ApplicationSettingsSection, SettingRow, confirmation-dialog save flow, RestartGuidanceBanner with busy/idle polling, collapsed-by-default SettingHistoryList)
  - [x] Frontend SPA — Code Generation: Complete & Approved (2026-08-16; blanket approval; `types.ts` +6 DTOs, new `api/settings.ts`; `SettingsPage.tsx` +ApplicationSettingsSection/SettingRow/SettingConfirmDialog/RestartGuidanceList/SettingHistoryList; `SettingsPage.test.tsx` +5 tests [default mock added so pre-existing tests unaffected]; 95/95 frontend tests passing [up from 90]; clean `tsc -b`+`vitest run`+`docker compose build frontend` [ran inside a node:20-alpine container, no local Node])

**UNIT: FRONTEND SPA — COMPLETE (for this feature)**

**ALL 4 UNITS COMPLETE (for this feature) — proceeding to Build and Test**

## CONSTRUCTION PHASE (Configurable Application Settings): COMPLETE

- [x] Build and Test — Complete (2026-08-16; `aidlc-docs/construction/build-and-test/configurable-app-settings-build-and-test-summary.md`; merged into `feature/recurring-payments-budget-alerts` in the main checkout [/Users/jax/projects/transactAgent] and redeployed via `docker compose build`/`up -d --build` against the real live stack [6142 real transactions]; migration 0013 auto-applied and verified; core override mechanism live-verified end-to-end [real PUT -> real `docker restart transactagent-worker` -> confirmed new value in effect via container logs]; security boundary, validation, 40-setting count, history, and idle-state restart guidance all live-verified via real HTTP requests; deployed frontend bundle confirmed containing the new markup; full browser click-through blocked by a browser-automation-tool token-persistence quirk [not a product issue, reported honestly]; cleanup done [test setting reverted, worker restarted again, history rows kept per BR-28's append-only design, no placeholder user-data ever inserted]; 660/660 unit tests passing across all 4 units [57 Database + 272 Ingestion Worker + 236 API Service + 95 Frontend], zero regressions)

**Configurable Application Settings: COMPLETE** — merged into `feature/recurring-payments-budget-alerts` in the main checkout, not yet merged to `main`.

## Post-Delivery Correction (2026-08-16)

- [x] Fixed 3 real defects found from direct user verification: (1) never-overridden settings displayed a stale hardcoded default instead of the real deployed `.env` value [root cause: `api-service` had no visibility into Ingestion-Worker-owned env vars; fixed via a display-only Settings mirror fed the same docker-compose env vars]; (2) no per-setting description/category despite `.env.example` being well-organized [fixed: 7 categories + real descriptions sourced from `.env.example`/`config.py`, added to `SettingDTO`]; (3) `ai_assistant_max_transactions` was in-scope per the original Requirements but never implemented [added; true count 41, not 40]. Live-reverified against the real deployment (`openrouter_model`/`embedding_base_url` now correctly show real `.env` values). 663/663 unit tests passing [up from 660]. Full write-up: `configurable-app-settings-build-and-test-summary.md`'s "Post-Summary Correction" section.

---

## Post-Completion Change: Categorization Model Fine-Tuning

Tracked separately (base project status unchanged: COMPLETE; all prior post-completion changes above also COMPLETE).

- [x] Requirements Analysis — Complete & Approved (2026-08-17; `aidlc-docs/inception/requirements/categorization-model-finetuning-requirements.md`; 10 FRs, 6 NFRs). Real hardware mismatch found and resolved during this phase: the categorization LLM (`gemma-4-26b-a4b-it-4bit`) is served via oMLX on the same Mac, which has no CUDA GPU, so the originally-named Unsloth library (CUDA-only) cannot run there — resolved via user-proposed, independently-verified substitution with `mlx-tune` (MLX-native, Apple-Silicon, explicitly supports this exact model). Ground-truth dataset selection required investigating the real data model (`recategorization_proposals`/`categorization_disagreements` audit trails) since "human-approved similarity" isn't a distinct field — resolved to a real, queried, 1247-row (manual + human-approved-similarity) dataset. `categorization-model-finetuning-questions.md` (10 questions) + `categorization-model-finetuning-clarification-questions.md` (2 clarifications, both resolved) both fully answered.
- [x] User Stories — Skipped (2026-08-17; developer/ML tooling feature, no new user-facing functionality or personas; recommendation accepted implicitly on approval)
- [x] Workflow Planning — Complete & Approved (2026-08-17; `aidlc-docs/inception/plans/categorization-model-finetuning-execution-plan.md`; Application Design EXECUTE, Units Generation EXECUTE [new Unit 5: Model Training]; per-unit: Ingestion Worker Service [Functional Design + Code Generation only, NFR/Infra SKIP -- existing tech stack], Model Training [Functional Design + NFR Requirements + NFR Design + Infrastructure Design + Code Generation, all EXECUTE -- brand-new tech stack + a real infra decision: Postgres currently has no host port published]; sequence Ingestion Worker Service -> Model Training; Risk: Medium)
- [x] Application Design — Complete & Approved (2026-08-17; `categorization-model-finetuning-application-design-plan.md`; no blocking design questions -- approved requirements already resolved every open point; updated `components.md`, `component-methods.md`, `services.md`, `component-dependency.md`, `application-design.md` in place with dated addenda; new Model Training unit -- Dataset Curator + Fine-Tuning Trainer components; Categorization Engine extended for FR-CFT-9; first purely read-only Shared-DB consumer, width-verified ASCII diagram added). **Blanket approval granted for remaining stage-completion gates on this feature** — proceed without stopping except for genuine open questions/ambiguities.
- [x] Units Generation — Complete (2026-08-17; blanket approval; added **Unit 5: Model Training** to `unit-of-work.md`/`unit-of-work-dependency.md`/`unit-of-work-story-map.md` -- own directory `model-training/`, no docker-compose entry, first read-only unit dependency in the project)

## INCEPTION PHASE (this change): COMPLETE

### 🟢 CONSTRUCTION PHASE (this change, per-unit loop)
Build order: Ingestion Worker Service (Unit 3, scoped change) → Model Training (Unit 5, new)
- [ ] Construction — pending
  - [x] Ingestion Worker Service — Functional Design: Complete (2026-08-17; blanket approval; `business-rules.md` WR-34, `business-logic-model.md` Categorization Engine addendum)
  - [x] Ingestion Worker Service — Code Generation: Complete (2026-08-17; blanket approval; real discovery during implementation corrected the Functional Design's assumption -- `converted_amount_sgd` wasn't actually available at the original `classifyBatch` call site, since currency conversion ran later in the pipeline; fixed by reordering conversion to run upfront per transaction, reused rather than recomputed at persist time; `classify_batch`/`classify_batch_prompt`/`classify`/`classify_description`/`classify_descriptions_batch` all gain an amount parameter; `_format_amount_sgd` renders unavailable conversion as "unknown"; 276/276 unit tests passing [up from 272]; `docker compose build ingestion-worker` verified clean)

**UNIT: INGESTION WORKER SERVICE — COMPLETE (for this feature)**
  - [x] Model Training — Functional Design: Complete (2026-08-17; blanket approval; `domain-entities.md`, `business-rules.md` MTR-1..9, `business-logic-model.md`; real gap found and resolved -- MTR-7, no on-demand-classification endpoint exists anywhere in this codebase, resolved via an independent oMLX HTTP call rather than a new endpoint)
  - [x] Model Training — NFR Requirements: Complete (2026-08-17; blanket approval; `nfr-requirements.md`, `tech-stack-decisions.md`; platform constraint identified -- mlx-tune needs Metal, no Docker path exists on this Mac at all)
  - [x] Model Training — NFR Design: Complete (2026-08-17; blanket approval; `nfr-design-patterns.md`, `logical-components.md`)
  - [x] Model Training — Infrastructure Design: Complete (2026-08-17; blanket approval; `infrastructure-design.md`, `deployment-architecture.md`; resolved the Postgres-no-host-port gap via a loopback-only `127.0.0.1:5433` mapping, applied to `docker-compose.yml` and live-verified)
  - [x] Model Training — Code Generation: Complete (2026-08-17; blanket approval; full `model-training/` unit created, 29/29 tests passing; real correction found via installed-package signature verification -- Gemma 4 requires mlx-tune's VLM API path (`FastVisionModel`/`VLMSFTTrainer`), not the plain-text path the README quick start and this feature's earlier design docs assumed; real live curation run against production DB produced 1,245 real training examples)

**UNIT: MODEL TRAINING — COMPLETE (code + tests; live fine-tuning smoke test deferred, see build-and-test-summary)**

**ALL 2 UNITS COMPLETE (for this feature) — proceeding to Build and Test**

## CONSTRUCTION PHASE (Categorization Model Fine-Tuning): Code Generation complete for both units

- [x] Build and Test — Partially Complete (2026-08-17; `aidlc-docs/construction/build-and-test/categorization-model-finetuning-build-and-test-summary.md`; 276/276 Ingestion Worker + 29/29 Model Training unit tests passing; real live curation run against production DB verified; real API-signature verification against installed mlx-tune/clearml packages; Infrastructure change [Postgres port] live-verified. **Deferred**: full live fine-tuning smoke test [needs the user's oMLX server running, not currently up] and Ingestion Worker Service's live container redeploy [a real production categorization-prompt behavior change, held for explicit user go-ahead rather than silently deployed])

---

## Post-Completion Change: Model Training — ClearML/PyJWT Security Dependency Upgrade

Tracked separately (base project + feature status above unchanged). Request type: Upgrade (security remediation), single existing unit, no user-facing/functional/API/data-model impact -- Requirements Analysis executed at Minimal depth (request was exceptionally clear and complete, clarifying-questions gate skipped per `requirements-analysis.md` Step 6); User Stories, Application Design, Units Generation, and all per-unit design stages (Functional/NFR Requirements/NFR Design/Infrastructure Design) SKIPPED as simple/isolated maintenance with clear, low-risk, easily-rollback-able scope.

- [x] Requirements Analysis — Complete (2026-08-18; Minimal depth; pip-audit flagged `clearml` 1.18.0 [PYSEC-2026-1255, fixed 2.0.2+] and transitive `pyjwt` 2.9.0 [6 CVEs, fixed 2.12.0-2.13.0] in `model-training/pyproject.toml`)
- [x] Workflow Planning — Complete (2026-08-18; Code Generation + Build and Test only; all other INCEPTION/per-unit CONSTRUCTION stages skipped per above)
- [x] Code Generation — Complete (2026-08-18; researched clearml's GitHub release notes for every 2.x tag [v2.0.0 through v2.1.11] — no breaking changes found to `Task.init`/`Task.connect`/`Task.get_logger`/`Logger.report_table`/`Logger.report_scalar`/`Task.upload_artifact`/`Task.close`, the exact calls `train.py` makes; v2.0.0 explicitly updated its `pyjwt` constraint. Bumped `clearml>=1.16,<2.0` → `clearml>=2.0,<3.0` in `model-training/pyproject.toml`. `uv sync` alone resolved clearml to 2.1.11 but kept `pyjwt` pinned at the still-vulnerable 2.9.0 [clearml's own constraint is only `>=2.4.0,<3.0.0`, and uv's default sync doesn't gratuitously bump an already-satisfying transitive pin] — required a follow-up `uv lock --upgrade-package pyjwt` to actually reach 2.13.0. Re-verified all 7 calls' signatures via `inspect.signature()` against the real installed clearml 2.1.11 (not docs) — every kwarg `train.py` uses is present unchanged; no code changes needed to `train.py`.)
- [x] Build and Test — Complete (2026-08-18; 29/29 unit tests passing before and after the upgrade; `pip-audit` before: 14 known vulnerabilities across clearml+pyjwt [+1 unrelated pytest finding]; after: 0 for clearml/pyjwt, only the pre-existing unrelated pytest finding remains. Only `model-training/pyproject.toml` and `model-training/uv.lock` changed.)

**STATUS: COMPLETE** (clearml 1.18.0→2.1.11, pyjwt 2.9.0→2.13.0, no train.py code changes, 29/29 tests passing, pip-audit clean for clearml/pyjwt)

---

## Post-Completion Change: Background Process Visibility

Tracked separately (base project + all prior post-completion changes above unchanged/COMPLETE).

- [x] Requirements Analysis — Complete & Approved (2026-08-18; `aidlc-docs/inception/requirements/background-process-visibility-requirements.md`; 7 FRs, 5 NFRs; 1 round of 5 questions, all answered — scope limited to the 2 job types [ingestion runs, recategorization jobs] with real in-progress DB tracking today [Q1=C, phased — backup/detection-scan/embedding-batch deferred, would need a schema change]; both nav bar indicator + detail panel [Q2=C]; shows which job is running plus recent-completions history [Q3=C]; fast few-second polling [Q4=A]; visually distinct from the existing amber-pill count badges, e.g. spinner/pulsing [Q5=B]. One scope note resolved without a follow-up question: Q3's history option was framed around the 3 deferred job types, but both in-scope types already have real `completed_at` timestamps, so history is achievable for them within this phase.)

- [x] User Stories — Complete & Approved (2026-08-18; `background-process-visibility-user-stories-assessment.md` [Execute=Yes]; `background-process-visibility-story-generation-plan.md` [no open questions -- fully determined by established precedent]; `background-process-visibility-stories.md` generated -- Epic 11, 3 stories [US-11.1..11.3] covering FR-BPV-1..7/NFR-BPV-1..5; `personas.md` unchanged). **Blanket approval in effect for remaining stage-completion gates on this feature.**

- [x] Workflow Planning — Complete & Approved (2026-08-18; `background-process-visibility-execution-plan.md`; Application Design EXECUTE, Units Generation SKIP; per-unit Functional Design EXECUTE for API Service + Frontend SPA only [Database/Ingestion Worker Service need no changes], NFR Requirements/NFR Design/Infrastructure Design SKIP across the board, Code Generation + Build and Test ALWAYS; sequence API Service → Frontend SPA; Risk: Low)

- [x] Application Design — Complete & Approved (2026-08-18; blanket approval; `background-process-visibility-application-design-plan.md`; updated `components.md`, `component-methods.md`, `services.md`, `component-dependency.md`, `application-design.md` in place with dated addenda; new Background Activity Component [API Service] -- `getActivitySummary()` single endpoint, read-only against `ingestion_runs`/`recategorization_jobs`; Frontend SPA addendum for the nav indicator + detail panel; no Database/Ingestion Worker Service changes)
- [x] Units Generation — Skipped (2026-08-18; reuses all 4 existing units, per approved execution plan)

## INCEPTION PHASE (this change): COMPLETE

### 🟢 CONSTRUCTION PHASE (this change, per-unit loop)
Build order: API Service → Frontend SPA (Database, Ingestion Worker Service unaffected)
- [ ] Construction — pending
  - [x] API Service — Functional Design: Complete (2026-08-18; blanket approval; `business-rules.md` AR-35..37, `domain-entities.md` +`ActivitySummaryDTO`/`CurrentActivityDTO`/`RecentActivityEntryDTO`, `business-logic-model.md` +Background Activity Component section)
  - [x] Frontend SPA — Functional Design: Complete (2026-08-18; blanket approval; `frontend-components.md` +NavBar ActivityIndicator/ActivityPanel addendum -- pulsing indicator + click-to-open popover, no new route)
  - [x] API Service — Code Generation: Complete (2026-08-18; blanket approval; new `background_activity/` package [schemas.py, repository.py, service.py, router.py], 1 endpoint `GET /background-activity/summary`; `main.py` router registration; 14 new tests, 253/253 unit tests passing [up from 239]; `docker compose build api-service` verified clean)

**UNIT: API SERVICE — COMPLETE (for this feature)**
  - [x] Frontend SPA — Code Generation: Complete (2026-08-18; blanket approval; found+fixed a real Functional Design gap during implementation -- idle-state indicator corrected from "renders nothing" to "always clickable, low visual weight", since history [US-11.3] must stay reachable regardless of running state; `types.ts` +4 DTOs, new `api/backgroundActivity.ts`, `NavBar.tsx` +`ActivityIndicator` [3s poll, click-to-open panel]; `NavBar.test.tsx` +4 new tests; 99/99 frontend tests passing [up from 95]; clean `eslint`+`tsc -b`+`vite build`+`docker compose build frontend`)

**UNIT: FRONTEND SPA — COMPLETE (for this feature)**
**ALL 2 AFFECTED UNITS COMPLETE — proceeding to Build and Test**

## CONSTRUCTION PHASE (Background Process Visibility): COMPLETE

- [x] Build and Test — Complete (2026-08-18; `background-process-visibility-build-and-test-summary.md`; both affected services rebuilt + redeployed against the real live stack, both healthy; live-verified `GET /background-activity/summary` with a minted JWT -- caught a genuinely real running recategorization_job at check time; real browser-based visual verification confirmed the pulsing indicator + click-to-open panel render correctly against live data; deployed frontend bundle confirmed containing new markup; 18 new tests, zero regressions [253/253 API Service, 99/99 Frontend]; no migrations, no schema changes)

**Background Process Visibility: COMPLETE** — build and test approved 2026-08-18; both changed services (API Service, Frontend SPA) live and healthy on `main`'s working tree, not yet committed to git.

---

## Post-Completion Change: Recategorization Scope Narrowing

Tracked separately (base project + all prior post-completion changes above unchanged/COMPLETE).

- [x] Requirements Analysis — Complete & Approved (2026-08-19; `recategorization-scope-narrowing-requirements.md`; 4 FRs, 3 NFRs; 1 round of 4 questions, all answered -- user rejected the originally-proposed "Others" category bucket entirely [Q1=D/Q2=C], simplifying scope to UNSURE-only, a straight reversion of WR-9's original broadening; existing pending proposals from the old scope left untouched [Q3=A]; scope confirmed limited to the retroactive re-scan only, not ingestion-time categorization [Q4=A])
- [x] User Stories — Skipped (2026-08-19; pure backend accuracy fix narrowing an existing candidate-scan's internal logic, no new user-facing workflow, no UI change -- matches precedent of prior backend-only algorithm changes)
- [x] Workflow Planning — Complete & Approved (2026-08-19; `recategorization-scope-narrowing-execution-plan.md`; Application Design SKIP [no new component/method signature], Units Generation SKIP; single unit affected -- Ingestion Worker Service only; Functional Design EXECUTE, NFR Requirements/NFR Design/Infrastructure Design SKIP, Code Generation + Build and Test ALWAYS; Risk: Low)

## INCEPTION PHASE (this change): COMPLETE

### 🟢 CONSTRUCTION PHASE (this change, per-unit loop)
- [x] Ingestion Worker Service — Functional Design: Complete & Approved (2026-08-19; `business-rules.md` WR-9 revised in place -- already-categorized bucket removed entirely, reverting to WR-5's original UNSURE-only scope; WR-10 marked moot but kept, since historical CATEGORIZED-bucket proposals still exist and are left unreviewed)
- [x] Ingestion Worker Service — Code Generation: Complete & Approved (2026-08-19; `categorization/service.py`'s Bucket B loop removed from `recategorize_unsure_from_precedent`; `categorization/repository.py`'s now-fully-unused `find_categorized_transactions_excluding` deleted; tests updated -- 1 replaced [asserts no proposal at all, not just non-auto-applied], 2 removed [exercised protections only reachable inside the deleted query]; 274/274 unit tests passing [down from 276, net of removals/additions]; `docker compose build ingestion-worker` verified clean)

**UNIT: INGESTION WORKER SERVICE — COMPLETE (for this change)**

## CONSTRUCTION PHASE (Recategorization Scope Narrowing): COMPLETE

- [x] Build and Test — Complete (2026-08-19; `recategorization-scope-narrowing-build-and-test-summary.md`; redeployed against the real live stack, healthy; live-verified the actual deployed function against placeholder rows inside a rolled-back DB transaction [zero data committed, no real correction triggered] -- confirmed an exact-match already-categorized candidate now gets zero proposal at all [previously always PENDING even at score 100], and the surviving UNSURE bucket's auto-apply behavior is genuinely unchanged; existing historical pending proposals from the old scope confirmed untouched)

**Recategorization Scope Narrowing: COMPLETE** — build and test approved 2026-08-19; ingestion-worker live and healthy on `main`'s working tree, committed 2026-08-21 (`df19a24`).

---

## Post-Completion Change: Dark Mode (GitHub Issue #1)

Tracked separately (base project + all prior post-completion changes above unchanged/COMPLETE). Source: GitHub issue #1 ("Need a dark mode"). Frontend SPA only — no Database/Ingestion Worker Service/API Service changes.

- [x] Requirements Analysis — Complete & Approved (2026-08-21; `dark-mode-requirements.md`; 8 FRs, 6 NFRs; 1 round of 6 questions, all answered, no contradictions — default to OS preference with manual NavBar-toggle override [Q1=C/Q2=A], `localStorage` persistence [Q3=A], entire app including Chart.js charts in scope [Q4=A], polished/accessible design pass rather than a mechanical color swap [Q5=B], no palette constraints [Q6=A])
- [x] User Stories — Complete & Approved (2026-08-21; `dark-mode-user-stories-assessment.md` [Execute=Yes]; `dark-mode-story-generation-plan.md` approved [no open questions -- fully determined by established precedent]; `dark-mode-stories.md` generated -- Epic 12, 4 stories [US-12.1..12.4] covering FR-DM-1..8/NFR-DM-1..6; `personas.md` unchanged)
- [x] Workflow Planning — Complete & Approved (2026-08-21; `dark-mode-execution-plan.md`; Application Design SKIP [no new component/service], Units Generation SKIP [existing Frontend SPA unit reused], per-unit Functional Design/NFR Requirements/NFR Design/Infrastructure Design all SKIP [pure presentation change, no business logic/tech-stack/infra change], Code Generation + Build and Test ALWAYS; single unit affected -- Frontend SPA only; Risk: Low-Medium)

## INCEPTION PHASE (this change): COMPLETE

### 🟢 CONSTRUCTION PHASE (this change, per-unit loop)
Frontend SPA only — Database, Ingestion Worker Service, API Service unaffected
- [ ] Construction — pending
  - [x] Frontend SPA — Code Generation: Complete & Approved (2026-08-21; `frontend-dark-mode-code-generation-plan.md`, all 11 steps; new `ThemeContext.tsx`/`chartTheme.ts`/`ThemeContext.test.tsx`; `tailwind.config.js`/`index.html`/`main.tsx`/`NavBar.tsx`/`ProtectedLayout.tsx`/`ErrorBoundary.tsx`/all 7 pages/`chartColors.ts` modified; 110/110 unit tests passing [up from 99]; `tsc -b`+`eslint`+`vite build` all clean; live-verified LoginPage in both modes via a temporary dev-server container against the real running api-service; authenticated-page click-through deferred -- no real credentials used against live production data, noted honestly per `dark-mode-summary.md`)

**UNIT: FRONTEND SPA — COMPLETE (for this feature)**
**ALL UNITS COMPLETE (for this feature — only the Frontend SPA unit was affected) — proceeding to Build and Test**

## CONSTRUCTION PHASE (Dark Mode): COMPLETE

- [x] Build and Test — Complete (2026-08-21; `dark-mode-build-and-test-summary.md`; `docker compose build/up frontend` rebuilt and redeployed twice against the real live stack [second pass on explicit user retry request, identical cached image, confirmed healthy again]; deployed bundle confirmed via `curl` to contain the FOUC script and toggle markup; live browser verification of LoginPage in both color-scheme states against the real deployed container on `:8787`; 110/110 unit tests passing, `tsc -b`/`eslint`/`vite build` all clean; authenticated-page click-through deliberately not attempted -- no real credentials available against live production data)

**Dark Mode (Epic 12): COMPLETE** — committed `c0f3af8` directly to `main` and pushed to `origin/main` per explicit user instruction ("commit, merge and push"). GitHub issue #1 closed.

## FEATURE STATUS: COMPLETE — Dark Mode (Epic 12, GitHub Issue #1)

---

## Post-Completion Change: Kubernetes Deployment Support (GitHub Issue #2)

Tracked separately (base project + all prior post-completion changes above unchanged/COMPLETE). Source: GitHub issue #2 ("Support for deployment into K8S" — "Make this a scalable deployment on K8S please."). Working on git branch `2-k8s-deployment` (created off `main` before any code changes, per the new `.claude/skills/git-issue-workflow/SKILL.md` this project adopted after user feedback on the Dark Mode feature's git handling).

- [x] Requirements Analysis — Complete & Approved (2026-08-21; `k8s-deployment-requirements.md`; 13 FRs, 6 NFRs, Complex/Comprehensive depth; 1 round of 9 questions + 1 round of 4 clarifications, all answered, no unresolved contradictions — Helm chart deploying all 5 services, provider-agnostic manifests targeting the user's OrbStack cluster, HPA on api-service/frontend only [ingestion-worker/database/vector-db hard-constrained to 1 replica -- ingestion-worker's poll loop isn't concurrency-safe], secrets via External Secrets Operator + persistent-mode HashiCorp Vault [both cluster-shared prerequisites outside the chart], secret population via a one-time helper script reading `.env`, Ingress via OrbStack's automatic `*.orb.local` HTTPS, docker-compose kept for local dev, model-training/oMLX unchanged/out of scope, nothing installed live on the real cluster this session per explicit user instruction)

- [x] User Stories — Skipped (2026-08-21; pure infrastructure/deployment change, no new user-facing functionality or workflow -- matches Categorization Model Fine-Tuning / ClearML-PyJWT Upgrade precedent)
- [x] Workflow Planning — Complete & Approved (2026-08-21; `k8s-deployment-execution-plan.md`; Application Design SKIP, Units Generation SKIP; NFR Requirements + NFR Design + Infrastructure Design EXECUTE [cross-cutting, tracked under new `aidlc-docs/construction/k8s-deployment/` rather than one existing unit's folder]; Code Generation + Build and Test ALWAYS [Build and Test scope-limited to `helm lint`/`helm template` per NFR-K8S-3, no live cluster changes]; Risk: Medium-High)

## INCEPTION PHASE (this change): COMPLETE

### 🟢 CONSTRUCTION PHASE (this change, cross-cutting)
- [ ] Construction — pending
  - [x] NFR Requirements: Complete & Approved (2026-08-21; `k8s-deployment-nfr-requirements-plan.md`, 2 questions [HPA min1/max3/80%CPU; no existing Ingress controller confirmed live via read-only `kubectl` check, so ingress-nginx setup material included]; `nfr-requirements.md` + `tech-stack-decisions.md` generated -- StatefulSet for database/vector-db, Deployment for api-service/frontend/ingestion-worker [replicas hardcoded, not values-exposed], ESO+Vault [Kubernetes auth method, Raft single-node persistent mode, standard 5/3 unseal], ingress-nginx + OrbStack `*.orb.local`-style hostname, `/api` path routing resolving the frontend API-URL design note, resource requests/limits table, PVC sizing)
  - [x] NFR Design: Complete & Approved (2026-08-21; `nfr-design-patterns.md` + `logical-components.md` -- probe-driven self-healing, deliberate PDB omission, least-privilege Vault policy, NetworkPolicy hardening for database/vector-db, dedicated `transactagent` namespace; full object inventory: 2 StatefulSets, 3 Deployments, 2 HPAs, ExternalSecret/ConfigMap, Ingress, 2 NetworkPolicies)
  - [x] Infrastructure Design: Complete & Approved (2026-08-21; `infrastructure-design.md` + `deployment-architecture.md`; explicit out-of-scope list [monitoring stack, CI/CD, multi-env promotion -- none requested]; concrete chart file tree under `deploy/helm/transactagent/` + `deploy/helm/prerequisites/` + `deploy/scripts/`; `values.yaml` schema outline; 4-namespace topology diagram with traffic flow and secret flow both walked through step-by-step)
  - [x] Code Generation: Complete & Approved (2026-08-21; `k8s-deployment-code-generation-plan.md`, all 13 steps; full Helm chart [18 templates] + prerequisites + populate-vault-secrets.sh; found+fixed a real bug during generation [Ingress /api path needed rewrite-target to strip the prefix, or every API call would 404]; used StatefulSet volumeClaimTemplates instead of standalone PVCs [design-sketch deviation, simpler/more idiomatic]; `helm lint` clean, `helm template` renders 18 valid docs, `kubectl apply --dry-run=client` against the real OrbStack cluster validates 16/18 resources clean [2 ExternalSecret/SecretStore CRD resources correctly fail, ESO not installed yet -- expected]; replica-safety constraint structurally re-verified via a nonsense override attempt)

**CONSTRUCTION: COMPLETE (for this feature, cross-cutting -- not tied to one unit)**

- [x] Build and Test — Complete (2026-08-21; `k8s-deployment-build-and-test-summary.md`; `helm lint --strict` clean, `shellcheck` clean on the population script, 16/18 resources validated via real-cluster `kubectl apply --dry-run=client` [zero mutation], 2 correctly-expected ExternalSecret/SecretStore CRD failures documented as expected not defects; replica-safety + values-propagation re-verified structurally; explicit checklist documented for what real end-to-end verification would still require, owned by the user per their choice not to install anything live this session)

## CONSTRUCTION PHASE (K8s Deployment): COMPLETE

## Post-Build-and-Test: Live End-to-End Verification (user-initiated, 2026-08-21)

Superseding NFR-K8S-3's original "no live changes this session" scope, per explicit user request to actually test the deployment. Installed all 3 prerequisites (ingress-nginx, Vault persistent/Raft, ESO) live on the user's real OrbStack cluster, initialized/unsealed Vault, populated real secrets, `helm install`ed the app chart. Found and fixed 4 real bugs live:
1. `image.registry` empty-string produced a broken image reference — fixed (`83666a6`)
2. ExternalSecret/SecretStore used a non-served API version + an invalid cross-namespace ServiceAccount ref for a namespaced SecretStore — fixed to `v1` + `ClusterSecretStore` (`dd2fc42`)
3. **Migration `0001`/`0007` fresh-database drift** — a pre-existing, previously-flagged-never-fixed bug (unrelated to K8s) that blocked the database from bootstrapping at all from empty; root-caused, fixed, and rigorously verified (byte-for-byte schema match against real production) on a separate branch/PR — see `fix/migration-0001-fresh-db-drift`, PR #4
4. Frontend's `buildUrl()` silently dropped `apiBaseUrl`'s path component for a path-prefixed API URL (only ever triggered by this K8s Ingress's own `/api` routing design) — fixed (`09ab498`)

**Live-verified end-to-end via a real browser**: login page renders correctly over real OrbStack HTTPS at `https://transactagent.k8s.orb.local/`; a real login attempt correctly reaches `api-service` through the Ingress and returns a genuine 401 ("Invalid username or password") — full browser→Ingress→api-service→Postgres round trip proven working, not just chart-rendering validation.

Two PRs open, neither merged (per `git-issue-workflow` — functional verification is not merge approval):
- PR #3 — Kubernetes Deployment Support (`2-k8s-deployment` → `main`)
- PR #4 — Migration fresh-database drift fix (`fix/migration-0001-fresh-db-drift` → `main`), a prerequisite for PR #3's database to actually bootstrap from scratch

## FEATURE STATUS: LIVE-VERIFIED, AWAITING MERGE — Kubernetes Deployment Support (GitHub Issue #2)
---

## Post-Completion Change: Recategorization Algorithm Rework

Tracked separately (base project + all prior post-completion changes above unchanged/COMPLETE). Source: user report "the recategorisaion scan is a total failure. we need to totally rework on the algorithm." Ingestion Worker Service only (retroactive re-scan `recategorize_unsure_from_precedent`) — investigation confirmed ingestion-time `categorize()` unaffected, no other unit touched.

- [x] Requirements Analysis — Complete (2026-08-28; `recategorization-algorithm-rework-requirements.md`; 7 FRs, 3 NFRs; 2 rounds of questions. Round 1 [6 questions]: both false-positive and false-negative failure modes reported [Q1=A+C]; scope confirmed retroactive-re-scan-only after investigation [Q2=C, resolved: `categorize()` shows zero `categorization_disagreements` since 2026-08-15, no comparable failure pattern]; broaden from single-precedent pairwise comparison to a fuller precedent pool [Q3=A]; add an independent LLM verification step [Q4=A]; root-cause investigated in parallel with proceeding to rework regardless [Q5=C, resolved: structural boilerplate-similarity issue in PayNow transfer descriptions, not primarily the loosened `.env` threshold]; precision over auto-apply coverage [Q6=A]. Round 2 [3 questions, triggered by user's Request Changes feedback during review about embedding construction]: shared `build_embedding_text` function reworked globally across all 3 consumers [Q1=A], in-flow/out-flow added as an embedded signal alongside the existing price bucket rather than a hard pre-filter [Q2=A], reference codes left unstripped in the raw text, relying on the new LLM verification gate instead [Q3=B] — surfaced a new risk (NFR-RAR-3, stale stored vectors post-format-change, no existing backfill mechanism) for Functional Design to resolve. Live evidence gathered from `recategorization_jobs`/`recategorization_proposals`/`categorization_disagreements` tables before drafting questions and again before finalizing requirements — 100% proposal rejection rate 2026-08-23 through 08-27, root cause traced to boilerplate-heavy PayNow descriptions defeating single-precedent similarity matching.
- [x] User Stories — Skipped (2026-08-28; `recategorization-algorithm-rework-user-stories-assessment.md` [Execute=No]; pure backend accuracy rework, zero UI/workflow change, single stakeholder, ambiguity already resolved via 2 rounds of Requirements Analysis Q&A -- matches precedent set by `recategorization-scope-narrowing-requirements.md` and Matching Precision Refinement, both of which also skipped User Stories for identical reasoning)
- [ ] Workflow Planning — Complete, pending approval (2026-08-28, revised; `recategorization-algorithm-rework-execution-plan.md`; scope narrowed after user Request Changes -- LLM verification gate [FR-RAR-2] deferred to a documented future enhancement, not built now; rework is now pure embedding/matching-accuracy [broader precedent pool FR-RAR-1, embedding-text rework w/ direction signal + ID-stripping FR-RAR-6/7, threshold reconciliation FR-RAR-5]; Application Design SKIP [no new component/service], Units Generation SKIP [single existing unit -- Ingestion Worker Service]; Functional Design EXECUTE [precedent-pool retrieval strategy, ID-stripping heuristic, threshold calibration, NFR-RAR-3 backfill decision], NFR Requirements/NFR Design/Infrastructure Design SKIP, Code Generation + Build and Test ALWAYS; Risk: Low-Medium [revised down from Medium -- LLM-dependency risk factor removed; remaining risk is shared-function blast radius across 3 consumers + live production data])

- [x] Workflow Planning — Complete & Approved (2026-08-28)

## INCEPTION PHASE (this change): COMPLETE

### 🟢 CONSTRUCTION PHASE (this change, per-unit loop)
- [x] Ingestion Worker Service — Functional Design: Complete & Approved (2026-08-28, revised; `business-rules.md` WR-35..39 added [broadened precedent pool, direction signal, delimiter-based ID stripping, threshold reconciliation, full re-embedding backfill] + a Deferred entry for the LLM gate; `business-logic-model.md` Categorization Engine + Embedding Manager sections updated; `domain-entities.md` unchanged. WR-39 revised per user clarification: full backfill DOES happen [following WR-32's precedent], with an explicit hard constraint that assigned categories must not change as a side effect -- verified this is already true by construction, documented as a requirement anyway.)
  - [x] Ingestion Worker Service — Code Generation: Complete & Approved (2026-08-28; `recategorization-algorithm-rework-code-generation-plan.md`, all 8 steps; `embedding/text.py`/`categorization/service.py`/`orchestrator/pipeline.py`/`recurring_payments/service.py`/`embedding/service.py`/`.env` modified; new migration `0016`; 4 test files updated/extended. NOT verified by actually running the suite -- this machine's ingestion-worker/.venv has a broken Python symlink; verified via py_compile + repo-wide call-site grep instead. Fixing the venv and real test execution deferred to Build and Test.)

**UNIT: INGESTION WORKER SERVICE — COMPLETE (for this feature)**
**ALL UNITS COMPLETE (for this feature — only Ingestion Worker Service was affected) — proceeding to Build and Test**

## CONSTRUCTION PHASE (Recategorization Algorithm Rework): Code Generation complete

- [x] Build and Test — Complete (2026-08-29; `recategorization-algorithm-rework-build-and-test-summary.md`; fixed broken ingestion-worker/.venv on this machine; 291/291 unit tests passing, ruff clean, `docker compose build` clean; live-verified against real oMLX/Qdrant infra via rolled-back placeholder transaction -- exact reported false-positive shape confirmed fixed [zero match, previously always PENDING], genuine near-duplicate confirmed still auto-applies [98.77, no overcorrection]; redeployed for real, migration 0016 applied [alembic_version=0016], WR-39 backfill confirmed in progress [6096+14 rows reset to pending, 250 already re-completed within 15s, zero errors], categories confirmed untouched by construction; all 5 live containers healthy)

**Recategorization Algorithm Rework: COMPLETE** — build and test approved 2026-08-29; ingestion-worker live and healthy on `fix/review-page-flow-direction`'s working tree, not yet committed to git. Embedding backfill (WR-39) continuing in the background via the existing poll-cycle mechanism.

---

## Post-Completion Change: Account Balance at a Point in Time

Tracked separately (base project + all prior post-completion changes above unchanged/COMPLETE). Source: user request "I would like to add a new feature that is able to determine the balance of my accounts in a particular time." Touches all four units (Database, Ingestion Worker Service, API Service, Frontend SPA).

- [x] Requirements Analysis — Complete & Approved (2026-10-02; `account-balance-requirements.md`; 17 FRs, 8 NFRs, 8 documented assumptions; Comprehensive depth. 2 rounds of questions. Round 1 [6 questions, `account-balance-questions.md`]: proper `Account` entity with full reingest accepted and balances limited to savings accounts [Q1=A]; exact date + month shortcut [Q3=C]; per-account plus combined total [Q4=B]; point-in-time lookup plus balance-over-time chart [Q5=B]; placed on the existing Dashboard [Q6=B]; Q2 answer named no option. Round 2 [5 questions, `account-balance-clarification-questions.md`]: manual anchor primary with captured statement closing balance as a cross-check [Q1=C]; auto-create accounts from the statement header with rename/merge UI [Q2=A]; account type read from the statement, credit excluded [Q3=A]; all balances in SGD at the requested date's FX rate [Q4=B]; wipe-and-reingest preserving manual category corrections best-effort [Q5=B]. Findings that shaped scope: no Account entity, no stored balance, extraction reads no account identifier/type, duplicate detection blocks plain re-ingestion of existing PDFs)
- [x] User Stories — Complete & Approved (2026-10-02; `account-balance-user-stories-assessment.md` [Execute=Yes]; `account-balance-story-generation-plan.md` approved, all steps [x], no open questions; `account-balance-stories.md` generated — Epic 13, 7 stories [US-13.1..US-13.7] covering FR-AB-1..17, NFR-AB-1..8 [NFR-AB-4/6 cross-cutting], A-1..A-8; US-13.7 flagged as the largest, may be split at Code Generation planning; `personas.md` unchanged)
- [x] Workflow Planning — Complete & Approved (2026-10-02; `account-balance-execution-plan.md`; Risk High; Application Design EXECUTE, Units Generation SKIP [existing 4 units reused], per-unit Functional Design EXECUTE, NFR Requirements/NFR Design/Infrastructure Design SKIP, Code Generation + Build and Test ALWAYS; sequence Database → {Ingestion Worker, API Service} → Frontend; live-data backfill execution kept outside the unit sequence as a separate explicitly-confirmed operation; Model Training unaffected by code but its training-data eligibility is affected by the backfill's discarded proposals — accepted consequence, classifier shelved)

## INCEPTION PHASE (this change): COMPLETE

- [x] Application Design — Complete & Approved (2026-10-02; `account-balance-application-design-plan.md`, all 20 checklist items [x]; `components.md`, `component-methods.md`, `services.md`, `component-dependency.md` updated in place with dated addenda, `application-design.md` consolidated with an Epic 13 traceability addendum — every FR-AB/US-13.x/NFR-AB maps to a named component. 7 technical decisions explained rather than asked [new Account Resolver in Ingestion Worker; new Account Management + Balance components in API Service; balances and discrepancies computed on request, never stored; Frontend SPA extended; DB-only coordination preserved, no new edge between services; REST style; correction-matching helper stays with the backfill tool]. 2 questions answered: Q1 = A [FX as-of-date is cache-only: nearest earlier cached rate, marked approximate, else unavailable — refines FR-AB-9, dated note added to the requirements], Q2 = A [backfill is a single command-line tool in the Ingestion Worker image, no endpoints, no UI]. Carried to Functional Design: pre-wipe backup mechanism [existing nightly backup covers only `transactions` as CSV in Drive; worker image has no `pg_dump`; may reopen Infrastructure Design], guard against interleaving with the worker's poll loop, chart granularity, cross-check tolerance, identifier storage shape, survival of user-corrected account names/types)

- Units Generation — Skipped (per the approved execution plan; existing 4 units reused)

### 🟢 CONSTRUCTION PHASE (this change, per-unit loop)
Build order: Database → {Ingestion Worker Service, API Service} (parallel) → Frontend SPA. NFR Requirements, NFR Design, and Infrastructure Design skipped per the execution plan (Infrastructure Design to be revisited only if Functional Design decides the backfill's pre-wipe backup needs a new runtime path).

#### Unit: Database
- [x] Functional Design — Complete & Approved (2026-10-02; `database-account-balance-functional-design-plan.md`, all steps [x]; `domain-entities.md` +Account, +AccountKey, +BalanceAnchor, BankStatement +account_id/closing_balance/closing_balance_date, ER diagram and cardinality notes extended; `business-rules.md` BR-30..BR-36; `business-logic-model.md` +account type lifecycle, account resolution by key, merge, anchor lifecycle, closing-balance capture, backfill wipe order. 11 decisions explained rather than asked, including two found at this stage: identity held in a separate `AccountKey` entity so a merge persists for future statements, and the key includes currency [refines FR-AB-2]. Question 1 = B: account identifier stored as printed, normalized only for spacing/hyphens. Cross-store consequence handed to the Ingestion Worker's Functional Design: the backfill's wipe leaves orphan vectors in Qdrant and the vector store client has no delete operation. Dated addenda added to `components.md` and refinement notes to `account-balance-requirements.md`)
- [x] Code Generation — Complete & Approved (2026-10-03; `database-account-balance-code-generation-plan.md`, all 10 steps [x] [2, 3, 9 N/A for this unit]; on local branch `feature/account-balance`, nothing committed or pushed. Modified `database/src/transactagent_db/models.py` [`AccountType`, `Account`, `AccountKey` with a model-declared `NULLS NOT DISTINCT` unique constraint for BR-30, `BalanceAnchor`, `BankStatement` +account_id/closing_balance/closing_balance_date + BR-33 CHECK], `database/tests/test_models.py` [27 new tests], `database/migrations/versions/0001_initial_schema.py`; created `database/migrations/versions/0019_account_balance.py`; `models-summary.md` updated with a contract for Units 2/3. Verified: 84/84 tests against real PostgreSQL 16; ruff clean on `src tests`; migration 0019 live-verified [32/32 checks: upgrade, existing data preserved, migrated schema inspected, constraints behave, idempotent re-upgrade, downgrade clean, re-upgrade] plus a full empty→head→base→head chain run. Live verification caught two real defects invisible to the model-based tests: [1] migration 0001 builds from the current models, so `alembic upgrade head` failed on an EMPTY database [fixed in 0001, a plan amendment recorded in the plan and audit], [2] 0019's downgrade left the `accounttype` enum behind [fixed]. Verification used a scratch virtualenv because this unit's own `.venv` has a broken Python symlink, left untouched)

**UNIT: DATABASE — COMPLETE (for this feature)** *(superseded 2026-10-03 for the schema parts: reopened by the several-accounts-per-PDF Scope Change, see below)*

#### Unit: Ingestion Worker Service
- [x] Functional Design — Complete & Approved (2026-10-03; `ingestion-worker-account-balance-functional-design-plan.md`, all steps [x]; `domain-entities.md` revised `RawExtractedStatement` + `RawAccountSection`, `ResolvedSection`, backfill shapes; `business-rules.md` WR-44..WR-56; `business-logic-model.md` extraction/resolver/orchestrator sections, vector-collection recreation, and the Backfill Tool's `run`/`finish`/`restore` flows. Answers: Q1 = C [clarified to B: handle several accounts per PDF NOW, accepting that it reopens approved work], Q2 = A [Python export to a timestamped Drive subfolder, verified by read-back, with a `restore` command; Infrastructure Design stays skipped], Q3 = A [only manual corrections preserved; non-manual categories recomputed by the pipeline]. Plan refinement: a statement is wiped only if it has no account sections yet AND its PDF is still in Drive, which makes re-running safe and an interrupted run resumable)

#### SCOPE CHANGE (2026-10-03): several accounts per PDF — reopens approved work
Triggered by the Ingestion Worker Functional Design clarification (Q1 = B, after the cost was stated; Q2 = D, how widespread is not known). Live database verified read-only at migration 0018 with no `accounts` table, so migration 0019 has only run in disposable test databases and is reworked in place.
- [x] Requirements — amended in place & Approved (2026-10-03) (`account-balance-requirements.md`: new "Scope Change" section; FR-AB-1, FR-AB-5, FR-AB-8, A-6, NFR-AB-3 amended inline; answers table extended)
- [x] User Stories — amended in place & Approved (2026-10-03) (`account-balance-stories.md`: US-13.1 +3 criteria, US-13.2 +1, US-13.6 capture amended, US-13.7 +3)
- [x] Application Design — amended in place & Approved (2026-10-03) (dated notes in `components.md`, `component-methods.md`, `services.md`, `application-design.md`; `component-dependency.md` diagram lists `statement-accounts`, width re-verified)
- [x] Database — Functional Design amended & Approved (2026-10-03) (`domain-entities.md` +`StatementAccount`, `Transaction.statement_account_id`, `BankStatement` loses the planned account/closing columns; `business-rules.md` BR-33 moved, BR-35/36 amended, new BR-37 [account once per statement] and BR-38 [a transaction's section belongs to its own statement, composite FK]; `business-logic-model.md`)
- [x] Database — Code Generation REOPENED — Complete & Approved (2026-10-03; steps R1..R6 all [x]; on local branch `feature/account-balance`, nothing committed or pushed. Reworked `database/src/transactagent_db/models.py` [`BankStatement` back to its original columns + `statement_accounts` relationship; new `StatementAccount` with BR-33 CHECK, BR-37 unique, the (statement, id) unique target; `Transaction.statement_account_id` with the BR-38 composite FK + index; `Account.statement_accounts`], rewrote `database/migrations/versions/0019_account_balance.py` in place [live DB confirmed at 0018, so it had only run in disposable DBs], updated `0001_initial_schema.py`'s fresh-database fix [now creates `accounts` + `statement_accounts` temporarily, drops `transactions.statement_account_id`], `database/tests/test_models.py` [39 new tests]; `models-summary.md` revised with the history, results and an updated contract for Units 2/3. Verified: 96/96 tests against real PostgreSQL 16; ruff clean on `src tests`; migration live-verified [43/43 checks: upgrade from an empty DB seeded at 0018, existing data preserved with `bank_statements` unchanged, migrated schema inspected incl. the composite FK, all new constraints reject what they should, idempotent re-upgrade, downgrade clean, re-upgrade, empty->head->base->head chain]. One live check was weaker than its label [a statement-with-section deletion was blocked by a seeded transaction] and is covered in isolation by a unit test, stated in the summary)

**UNIT: DATABASE — COMPLETE (for this feature, reopened and re-approved 2026-10-03)**

#### Unit: Ingestion Worker Service — Code Generation
- [ ] Code Generation — Complete, pending approval (2026-10-03; `ingestion-worker-account-balance-code-generation-plan.md`, all 15 steps [x] [14 N/A]; on local branch `feature/account-balance`, nothing committed or pushed. Modified: `extraction/{schemas,prompts,service}.py` [sections, lenient parsing, per-section/document-wide safeguards, closing-balance validation], `duplicate_detection/service.py` [`record_statement_accounts`], `embedding/vector_store.py` [`recreate_transactions_collection`], `clients/drive_client.py` [`ensure_subfolder`], `orchestrator/pipeline.py` [sections, per-section currency, section links, a SAVEPOINT per file]. Created: `accounts/` [normalize/repository/service], `backfill/` [tables, export, service, corrections, restore, report, check_extraction, `__main__`]. 162 new tests; full suite 467/467 against real PostgreSQL 16; `ruff check src tests` clean; `docker compose build ingestion-worker` clean and the packaged CLI runs in the new image; end-to-end Backfill Tool rehearsal in the suite [run/finish/restore, refusals, interrupted-and-resumed run, read-only check-extraction]; the live worker container was NOT touched. Found and fixed: a file's partial writes were committed on unexpected failure [proven by a mutation test], the report's timestamp-based identification [now id-based], and a miscount [15 bank names -> 11 keys, not 10]. NOT verified: the new extraction prompt on real statements, real Qdrant, anything against live data — `check-extraction` is the first Build and Test step, with the user's go-ahead). Refinements recorded in `account-balance-summary.md` and `business-rules.md`.

**UNIT: INGESTION WORKER — Code Generation complete, pending approval**

---

## Post-Completion Change: Probable Duplicate Statement Detection

Tracked separately (base project, all prior post-completion changes, and the in-flight Account Balance change are unchanged by this entry; Account Balance's Ingestion Worker Code Generation approval is still pending and is NOT implied by this request). Source: user request "Let's tackle this as a new feature 'Not recognized: the same statement as a different file.'", following the duplicate-handling question answered 2026-10-03. Today's duplicate prevention hashes the PDF's raw bytes only; the same statement saved as a different file is ingested twice.

- [x] Requirements Analysis — Complete & Approved (2026-10-03; `probable-duplicate-statements-requirements.md`; 18 FRs, 8 NFRs, 8 documented assumptions; Comprehensive depth; 2 rounds of questions [7 + 1]. Answers: skip automatically with a visible reason and a stored comparison of the 10 largest transactions per side, click-through, with an 'ingest it anyway' override [Q1 = A + Clarification Q1 = A]; same bank and period, about 80% of the smaller statement's transactions match [Q2 = B]; statements under 3 transactions never flagged on transactions alone [Q3 = A]; existing duplicates in a Review-page panel with badge, confirmed by the user [Q4 = A]; removal is a permanent delete [Q5 = A]; keep the copy carrying manual corrections, else the earlier [Q6 = A]; built before the Account Balance backfill so its re-read resolves the two existing pairs [Q7 = A]. Findings: two June duplicate pairs in the live data [UOB 5/5, Trust 8/8, manual corrections on only one copy in each]; a skipped probable duplicate must be remembered by hash or it is re-read by Gemini every run; the API Service cannot delete vectors so the Ingestion Worker performs removal; the backfill would lose corrections on a skipped copy unless they are carried across)
- [x] User Stories — Complete & Approved (2026-10-03; `probable-duplicate-user-stories-assessment.md` [Execute=Yes]; `probable-duplicate-story-generation-plan.md` approved, all items [x], no open questions; `probable-duplicate-stories.md` generated — Epic 14, 7 stories [US-14.1..US-14.7] covering FR-PD-1..18, NFR-PD-1..8 [NFR-PD-7 and the authentication part of NFR-PD-8 cross-cutting], A-PD-1..8; US-14.6 and US-14.7 flagged as the largest, may be split at Code Generation planning; `personas.md` unchanged)
- [x] Workflow Planning — Complete & Approved (2026-10-03; `probable-duplicate-execution-plan.md`; Risk High; Application Design EXECUTE, Units Generation SKIP [existing 4 units reused], per-unit Functional Design EXECUTE, NFR Requirements/NFR Design/Infrastructure Design SKIP, Code Generation + Build and Test ALWAYS; sequence Database → {Ingestion Worker, API Service} → Frontend; accuracy gate [NFR-PD-1, read-only on the live statements] before the detector is enabled; sequencing note: must be in place before the Account Balance backfill is RUN [FR-PD-18] but shares uncommitted code with Account Balance on `feature/account-balance`, so separate PRs would need Account Balance committed first — a delivery decision left to the user)
- [x] Application Design — Complete & Approved (2026-10-03, user: "One pr. Go"); plan approved earlier same day, artifacts generated (2026-10-03; `probable-duplicate-application-design-plan.md`, all checklist items [x]; `components.md`, `component-methods.md`, `services.md`, `component-dependency.md` updated in place with dated addenda and `application-design.md` consolidated with an Epic 14 traceability addendum — every FR-PD-1..18, NFR-PD-1..8, and US-14.1..14.7 maps to a named component. Three new components: Probable Duplicate Detector and Statement Removal Handler [Ingestion Worker], Duplicate Review [API Service]; five new entities + one enum value; one new vector-store operation (delete); `poll_once()` becomes 7 branches [removal 3rd, pair scan 6th]; no new edge between services, no new external integration. Plan approved with two flagged decisions: detection ships OFF until the accuracy check passes; remembered records keyed by content hash. Carried to Functional Design: matching tolerance/period-overlap/thresholds [calibrated by `check-duplicates`], multi-account comparison, entity shapes and migration 0020, statement label stored in the comparison, removal re-verification and bounded retries, one shared dependent-row list with an FK-metadata guard test, backfill interaction, scan-due conditions, settings, badge/comparison UI. Awaiting the user's approval to proceed to per-unit Functional Design [Database first])
- **Delivery decision (2026-10-03, user: "One pr.")**: Account Balance and Probable Duplicate Statement Detection ship in ONE pull request from `feature/account-balance`. Not a request to commit or open the PR, and not an approval of Account Balance's pending Ingestion Worker Code Generation.
- [x] Functional Design — Database unit: Complete & Approved (2026-10-03, user: "K go"; `database-probable-duplicate-functional-design-plan.md`, all items [x], no open questions; `domain-entities.md` [6 new entities: KnownFile, DuplicateComparison, DuplicateComparisonRow, DuplicatePair, StatementRemovalJob, DuplicateScanState; IngestionRunFile gains outcome `skipped_probable_duplicate` + comparison link], `business-rules.md` [BR-39..BR-52, notes on BR-12 and BR-36], `business-logic-model.md` [lifecycles for KnownFile, DuplicatePair, StatementRemovalJob; removal and backfill cross-entity rules]. Decisions: everything refers to statements by content hash with no FK to statement/transaction tables; comparison rows are a child table, not JSON; pairs marked `superseded` rather than deleted; a removed copy can be overridden (beyond the stories, flagged); guard test over table metadata for the dependents list [found `ingestion_run_files` was missing from the first draft of that list])
- [x] Code Generation — Database unit: Complete & Approved (2026-10-04, user: "Approve"); Part 1 Plan Approved 2026-10-03 (user: "ok"); Part 2 (2026-10-03; `database-probable-duplicate-code-generation-plan.md`, all 11 steps [x]. Modified: `database/src/transactagent_db/models.py` [6 new models, 5 new enums, outcome value + `duplicate_comparison_id` + 2 CHECKs on IngestionRunFile], `database/migrations/versions/0001_initial_schema.py` [fresh-database fix], `database/tests/test_models.py`. Created: `database/migrations/versions/0020_probable_duplicates.py`. Docs: `construction/database/code/models-summary.md`. Results: 185 Database tests pass [89 new; mutation-checked, which exposed and closed one gap — the byte-order collation]; migration 0020 passed 78 live checks incl. a simulated existing database, 0018-to-head in one run, downgrade refusal/success, an ICU-collation database, and the backup round-trip; Ingestion Worker 467 and API Service 261 existing tests pass unchanged; `ruff check src tests` clean. Found by running: a database built from empty already has the new enum value, so the verification rebuilds the enum as an existing database has it; the plan's `outcome::text` fallback was not needed; `alembic check` shows only the three older raw-SQL partial indexes [BR-10/14/21], nothing from Epic 13 or 14. Nothing committed)
- [x] Functional Design — Ingestion Worker unit: Complete & Approved (2026-10-04, user: "Approved"); `ingestion-worker-probable-duplicate-functional-design-plan.md`, all items [x]; `domain-entities.md` [internal shapes], `business-rules.md` [WR-57..WR-69], `business-logic-model.md` [two checks in the per-file pipeline, Probable Duplicate Detector pure functions and pair scan, Statement Removal Handler, vector delete, Backfill Tool `check-duplicates`/`run`/`finish`/`restore` changes, settings]. Question 1 = C: a statement wholly containing a smaller one is still flagged and skipped at ingestion with the size difference stated prominently, but a held pair of clearly different sizes is listed for information only [dismiss, no remove]; the backfill's reingest never skips a different-size match. Evidence: read-only calibration over 172 statements / 6,667 transactions found exactly four pairs sharing any transaction [both June pairs and the two CIMB look-alikes], nothing in between, identical descriptions in both genuine pairs. Consequences: the Database unit is REOPENED for one required boolean column `duplicate_pairs.removal_allowed` [BR-53; plan section R1-R6 added to `database-probable-duplicate-code-generation-plan.md`, pending approval; migration 0020 reworked in place]; requirements and stories carry dated amendments; Application Design component docs carry dated notes; Database FD lifecycle refined [`removed` when the deletion commits])
- [x] Database unit REOPENED for one column — DONE 2026-10-04 (188 tests, 80 live migration checks, ruff clean) (`duplicate_pairs.removal_allowed`, BR-53): plan R1-R6 in `database-probable-duplicate-code-generation-plan.md`, pending approval
- [x] Functional Design — API Service unit: Complete & Approved (2026-10-04, user: "Go ahead"); `api-service-probable-duplicate-functional-design-plan.md`, all items [x], no open questions; `domain-entities.md` [Duplicate Review DTOs, run-file detail fields, settings], `business-rules.md` [AR-38..AR-50], `business-logic-model.md` [Duplicate Review Component logic, Ingestion Trigger & Status and Configuration addenda]. Decisions: panel lists pending + in-flight + removed-in-last-24h pairs (the pair leaves `pending` when the deletion commits); badge = pending pairs with no active job, information-only pairs included; confirming a removal needs the hash and the exact correction count shown (stale-confirmation guard) and the preview's `onlyOnRemovedCopy` is derived from the stored comparison so the API holds no copy of the matching rule; the detection switch is an enumerated false/true catalog entry (no boolean type exists) in a new category, catalog 44 to 47; a lowercase-boolean display fix is needed in the Settings service. Carried to Code Generation: compose/.env pass-through of the three settings to both containers; the two count tests; a preview-keys test against the BR-51 list)
- [x] Functional Design — Frontend unit: Complete & Approved (2026-10-04, via the user's standing instruction "Continue. and there's no need to pause unless there's questions i need to answer."); `frontend-probable-duplicate-functional-design-plan.md`, all items [x], no open questions; `frontend-components.md` [shared types/API module/helpers, PendingDuplicatesBadge, DuplicateStatementsPanel + DuplicatePairRow + RemovalConfirmDialog, ComparisonPage + OverrideAction, Ingestion results cell, Settings enum dropdown + category order], `business-logic-model.md` [polling and refresh, removal flow, override flow, formatting, responsive/theme]. Decisions: separate violet badge beside the existing one; panel below the disagreement table, compact when idle, says why it is empty; confirmation in the app's existing modal dialog; comparison is a route (deep-linkable, phone-friendly) shared by the Ingestion link and the panel; override one click for a skipped file, two for a removed copy; API endpoint paths pinned. CORRECTION: the API plan and Application Design note claimed the Settings page already renders enumerated settings as a dropdown; it does not (every setting is a text box), so this stage adds one and the earlier notes carry dated corrections)
- [x] Code Generation — Ingestion Worker unit: Complete (2026-10-04; plan and gate passed under the standing instruction; all 18 steps [x]; 664 tests pass [467 existing + 197 new], ruff clean, 7 mutations each caught, an end-to-end test of the whole feature; code in `ingestion-worker/src/ingestion_worker/duplicates/`, `backfill/duplicates.py` and edits to the pipeline, poll loop, config, vector store and backfill modules; docs in `construction/ingestion-worker/code/probable-duplicate-summary.md`; dated refinements recorded in WR-63/65/69)
- [x] Code Generation — API Service unit: Complete (2026-10-04; plan and gate passed under the standing instruction; all 12 steps [x]; 350 tests pass [261 existing + 89 new], ruff clean, 8 mutations each caught, Database 188 and Ingestion Worker 664 re-run as regression; code in `api-service/src/api_service/duplicates/` and edits to errors, main, ingestion run-file detail, settings catalog/service and config; docs in `construction/api-service/code/probable-duplicate-summary.md`)
- [x] Code Generation — Frontend unit: Complete (2026-10-04; plan and gate passed under the standing instruction; all 10 steps [x]; 215 tests pass [116 existing + 99 new], `tsc` clean, `eslint` 0 errors and no new warning, 14 mutations each caught [one weak test found and strengthened; one phone-width layout fix after a browser check at Build and Test]; code in `frontend/src/{api/duplicates.ts, lib/duplicates.ts, components/DuplicateStatementsPanel.tsx, pages/ComparisonPage.tsx}` and edits to types, NavBar, ReviewPage, IngestionPage, SettingsPage and App; docs in `construction/frontend/code/probable-duplicate-summary.md`. Looked at in a browser at Build and Test; the image is not rebuilt)
- [x] Build and Test — Epics 13 and 14: Complete and Approved (2026-10-04, user: "Approved"; the approval covers the build and test results only, NOT the five live-system items below; local disposable databases only). `construction/build-and-test/account-balance-and-probable-duplicate-build-and-test-summary.md` plus dated addenda to `build-instructions.md`, `unit-test-instructions.md`, `integration-test-instructions.md`, `performance-test-instructions.md`. Results: 1,421 unit tests pass [Database 188, Ingestion Worker 664, API 354, Frontend 215]; ruff, tsc and eslint clean [no new warning]; migrations 0019 43/43 and 0020 80/80; production frontend build succeeds; new `integration-tests/` [a frontend-to-API contract check over 100 items, shown able to fail; a cross-service scenario through worker and API, which found and fixed one defect: a stale "found" count after a pair is decided — AR-46 refined, 4 mutation-checked tests]; a browser review of the new screens on a disposable stack found and fixed one phone-width layout problem and found one pre-existing bug [a hard reload logs the user out], filed as a separate task. STOPPED AT, awaiting the user: rebuild/redeploy containers; `check-duplicates` on the real statements [the CLI migrates the live database to 0019+0020 at start]; switching detection on; the real backfill [typed confirmation + verified backup]; commit, push and the pull request

**Paused alongside this change**: "Categorization LLM Provider Option (Gemini API vs Local oMLX)" — Requirements Analysis paused at the user's request until this change is complete or the user redirects (`gemini-categorization-provider-questions.md`, Q1 = A answered, Q2–Q6 unanswered). Not tracked as a stage section here yet, per the same precedent as this one before its requirements were generated.
- [x] Rollout steps 1-4 (2026-10-04, user: "Go with 1 and 2. If all's good, continue with 3 and 4. If all's good then perform 5."): commits and PR [jax79sg/transactAgent#25, merged 2026-10-07 as f72fa89]; containers rebuilt and redeployed [migration head 0020, data intact, pre-rollout dump at `data/backups/pre-epic13-14-20261004T155101Z.dump`, proven restorable]; `check-duplicates` on the 172 real statements flagged exactly the two genuine pairs [Trust June 8 of 8, UOB June 5 of 5] and correctly not the two CIMB look-alikes; duplicate detection switched ON through the app's own settings function and the worker restarted; the first scan found those 2 pairs, which await the user's decision in the Review panel [nothing removed].
- [ ] Rollout step 5 — real backfill: NOT DONE; blocked twice by prerequisites outside the assistant's control. (1) The Google Drive token was invalid — the user has since reconnected Drive and `check-extraction --limit 10` now works [7 identical, 3 explained: two OCBC OCR variances and MariBank line-break differences on all 52 rows]. That finding led to a change before the run: the correction matching is now whitespace-insensitive with a strict, reported fallback [commit 0c34429; worker suite 674; on a real sample 15 of 16 corrections re-attach instead of 9]. (2) The local model server at host.docker.internal:8000 serves only `APUS-OpenJev-v1-9B-MLX-8bit`; the configured categorisation model `Qwen3.8-27B-4bit` and embedding model `embeddinggemma-300m` return 404, so a wipe and reingest would leave everything uncategorised and unembedded. Nothing was wiped. Needed: the models served again [or an explicit instruction to use another], then a go-ahead; resume the runbook at `run` in `construction/ingestion-worker/code/account-balance-summary.md`.
- [ ] Operations — placeholder stage (no actions defined).

## Post-Completion Change: Gemini as a Categorization Provider (2026-10-05)
- [x] Requirements Analysis — Minimal; Complete & Approved (user, 2026-10-05: "Ok go ahead." to the recommended design); `inception/requirements/gemini-categorization-provider-requirements.md`; Q2–Q6 of the paused questions file answered A/A/A/A/A [proposed by the assistant, accepted by the user]. User Stories, Application Design, Functional Design and NFR stages skipped: a single enumerated setting and one code path.
- [x] Code Generation — Ingestion Worker and API Service: Complete (2026-10-05); `construction/plans/gemini-categorization-provider-code-generation-plan.md` steps 1-8 [x]; worker 691 tests, API 363, ruff clean, 11 mutations each caught; summary `construction/ingestion-worker/code/gemini-categorization-provider-summary.md`.
- [x] Deployed and verified on the live stack (2026-10-05): provider `gemini` in effect, a real request proved against Google's endpoint; `embedding_base_url` blanked (reversible; restore `http://host.docker.internal:8000/v1` on the Settings page when an embedding model is served again). Next: resume the real backfill (rollout step 5).

## Post-Completion Change: Gemini as an Embedding Provider (2026-10-05)
- [x] Requirements Analysis — Minimal; the user's request "lets do up the embedding, using this a suitable gemini model as well" under the standing instruction; model (`gemini-embedding-2`), size (768), task prefix and thresholds (0.94 / 99) chosen from a calibration on the user's 6,645 labelled transactions; `inception/requirements/gemini-embedding-provider-requirements.md`. Other stages skipped as a one-setting change.
- [x] Code Generation — Ingestion Worker and API Service: Complete (2026-10-05); plan steps 1-10 [x]; worker 711 tests, API 373, ruff clean, 13 mutations each caught; `construction/ingestion-worker/code/gemini-embedding-provider-summary.md`.
- [ ] Deploy (plan step 11): waits for the backfill to finish, since a worker restart would fail its in-progress run.


## Issue-Driven Change: Sortable Description and Converted Columns (GitHub issue #23, PR #24 completed 2026-10-07)
- [x] Fix — PR #24 (an earlier automated change) completed: URL state allow-list, case-insensitive description order, total ordering for stable paging, Converted (SGD) sortable; API 391 tests, frontend 226, 10 mutation checks all caught. Detail in `audit.md`.
- [ ] Review and merge — PR #24 open, NOT merged. Review-page proposal columns (Description, Current category, Proposed category) remain unsortable (needs backend sorting); offered as a follow-up.
## Issue-Driven Change: Model Cost Page (GitHub issue #28, 2026-10-07)
- [x] Requirements Analysis — Standard; `inception/requirements/model-cost-page-requirements.md` (MC-1..MC-8); three assumptions stated for review (USD; paid cloud calls only; flat prices).
- [x] Code Generation — Database, Ingestion Worker, API Service, Frontend: Complete (2026-10-07); `construction/plans/model-cost-page-code-generation-plan.md` steps 1-8 [x]; database 239 tests, worker 734, API 424, frontend 270; 72 mutation checks all caught; summary `construction/api-service/code/model-cost-page-summary.md`.
- [ ] Review and merge — PR open, NOT merged. NOT deployed: the live stack runs `main` and needs a rebuild and migration 0021 (the user's call).
## Issue-Driven Change: Versioned Releases and an Up-to-Date, Archived Guide (GitHub issue #27, 2026-10-07)
- [x] Requirements Analysis — Standard; `inception/requirements/versioned-guide-requirements.md` (GV-1..GV-6); three assumptions stated for review (the number 1.0.0; Pages publishing; full copies per release).
- [x] Code Generation — Database, API Service, Ingestion Worker, Frontend, deployment files, `scripts/` tool and the guide: Complete (2026-10-07); `construction/plans/versioned-guide-code-generation-plan.md` steps 1-8 [x]; database 206 tests, worker 715, API 377, frontend 252, release tool 35; 42 mutation checks all caught; summary `construction/api-service/code/versioned-guide-summary.md`.
- [ ] Review and merge — PR open, NOT merged. The guide is published by GitHub Pages only after it merges to `main`.

## Release 1.1.0 and the Merge of PRs #24, #26, #29, #30 (2026-10-07, user: "go ahead")
- [x] Merged in order: #26 docs, #24 sortable Description and Converted (SGD), #29 Costs page, #30 release numbers and the versioned guide.
- [x] Release 1.1.0: `VERSION` = 1.1.0; guide updated with the Costs page and retaken screenshots; `docs/v1.1.0/` cut; `docs/v1.0.0/` kept as released.
- [x] Deployed 1.1.0 to the live stack (2026-10-07; see `audit.md`): backup `data/backups/pre-release-1.1.0-20261007T135756Z.dump`, migration 0021 applied, a real embedding call recorded in the live ledger, the guide published on GitHub Pages.

## Tag v1.1.0 and the Review Page Sorting Follow-Up (2026-10-07, user: "Tag it. Follow up with sorting.")
- [x] Tag `v1.1.0` created on 0466e33 and pushed.
- [x] Review page suggested corrections: Description, Current category and Proposed category sortable (backend sort, stable paging for every sort); API 467 tests, frontend 327, 13 mutation checks all caught. Detail in `audit.md`.
- [ ] Review and merge — PR open, NOT merged; not released or deployed (next release would be 1.1.1).
## About-This-Project Note (2026-10-08)
- [x] README and guide carry a prominent note: a learning project of jax79sg, much of it made with Claude Code (Opus and Sonnet). Guide re-cut at 1.1.0 (latest and archive); 1.0.0 archive untouched.
- [ ] Review and merge — PR open, NOT merged.

## Release 1.1.1 (2026-10-08, user: "ok deploy, with a version bump, guide note and screenshots updates, then a rebuild.")
- [x] `VERSION` = 1.1.1; guide updated, all screenshots retaken, `docs/v1.1.1/` cut.
- [x] Merged (PR #35), tagged `v1.1.1`, deployed to the live stack 2026-10-08 after waiting for the recategorization queue to drain (see `audit.md`).

## Security: Resolve All High and Critical Vulnerabilities (2026-10-08, user: "Resolve all high and critical vulnerabilities. Split into different PRs as you deem necessary.")
- [x] PR 1 of 3 — services' lock files (PyJWT 2.15.1, urllib3 2.8.0): database 257, worker 734, API 467 tests pass in environments built from the new locks; pip-audit clean for both packages. PR open, NOT merged.
- [ ] PR 2 of 3 — model-training lock (pyjwt, urllib3, fsspec).
- [ ] PR 3 of 3 — frontend (vitest 3 to 4 removes tinypool; source-map-js).
## Security PR 2 of 3 (2026-10-08)
- [x] model-training lock: PyJWT 2.15.1, urllib3 2.8.0; ruff and 29 tests pass in an environment built from the new lock; mlx_tune stack imports. PR open, NOT merged. The unit's fsspec advisory is blocked by mlx-tune's `datasets<4` pin (see `audit.md`).

## Security PR 2b (2026-10-08)
- [x] Draft PR (stacked on PR 2): override `fsspec[http]>=2026.6.0` in model-training; 29 tests and a datasets/fsspec/HTTP/mlx_tune smoke test pass; a real fine-tune run was not possible. DRAFT, awaiting the user's decision.
## Security PR 3 of 3 (2026-10-08)
- [x] Frontend: vitest 4.1.11 (removes tinypool), source-map-js 1.2.2, brace-expansion 5.0.12, a global mock reset in `tests/setup.ts`; lint, build and 327 tests pass from a clean install. PR open, NOT merged. `braces` (high, no patched version exists; Tailwind 3 only) is not resolvable without a Tailwind 4 migration.

## Security: merged and documented (2026-10-09, user: "merge all 4.")
- [x] PRs #37, #38, #39 and #40 merged. GitHub rescan: 0 open high or critical Dependabot alerts (63 fixed, 16 open all medium, 1 auto-dismissed: braces, no patch). CodeQL 9 open (medium), 2 fixed. Secret scanning 0.
- [x] README and guide updated with the 2026-10-09 figures (65 fixed, 25 open) and the caveats; 1.1.1 guide archive re-cut (docs only). PR open, NOT merged.
- [ ] Not done, offered: add `permissions:` to the 9 workflows flagged by CodeQL; clear the 16 medium dependency alerts; Tailwind 3 to 4 (braces).

## Security: remaining medium findings (2026-10-09, user: "the readme section ... is still open.")
- [x] PR #42 CI workflow permissions (9 CodeQL warnings); PR #43 Python locks (mako, oauthlib 4, multidict, pytest 9 + pytest-asyncio 1.x); PR #44 frontend (React Router 7, postcss-selector-parser override). All verified locally, OPEN, NOT merged.
- [x] PR #45 DRAFT: datasets 5.x override in model-training (two-major override of mlx-tune's pin; no real fine-tune run), awaiting the user's decision.
- [ ] After merge and a GitHub rescan: update the README and guide to the real post-merge figures. `braces` stays unresolved (no patched release).
## Claude usage tracking (2026-10-10, user: "Can you collect and track total Claude usage for this project?")
- [x] `scripts/claude_usage.py` (`report`, `update`), prices file with calibration, 13 tests (12 mutations caught), ledger + SUMMARY.md backfilled from the transcripts (2026-08-15 to 2026-10-10). PR open, NOT merged.
- [ ] Offered, not done: session-end hook to refresh the ledger automatically; a README line; a CI staleness check. To refresh by hand: `python scripts/claude_usage.py update`, commit the two files.

## Claude usage tracking, follow-up (2026-10-11, user: "I want both.")
- [x] SessionEnd hook in `.claude/settings.local.json` (local, git-ignored); command pipe-tested and validated; firing at session end not yet observed.
- [x] 'What it took' lines in README and guide (about $760, 11 sessions, as of 10 Oct 2026); 1.1.1 guide archive re-cut.
- [x] Fix: worktree sessions' transcripts are now read (first ledger had 8 sessions and about $700; now 11 and about $759).
- [ ] Not done: CI check that the ledger is not stale.

## Claude usage tracker merged (2026-10-11, user: "Ok merge and push")
- [x] PR #46 merged (f6a47af). Open and NOT merged: #41 (docs figures; main merged into its branch to clear log conflicts), #42, #43, #44, and draft #45.

## All security PRs merged; final figures (2026-10-11, user: "merge them and turn on auto-fix from now on.")
- [x] #42, #43, #44, #45 and #41 merged. GitHub rescan: Dependabot 0 open (79 fixed, braces auto-dismissed, no patch), CodeQL 0 open (11 fixed), secret scanning 0. 90 fixed, none open, one unpatched.
- [x] Auto-fix switched on for the bound PR; standing practice for every PR opened from now on (no global setting exists).
- [x] README and guide updated to the final figures in `docs/security-all-resolved` (PR open, NOT merged).
- [ ] Not done: Tailwind 3 to 4 (braces); a real model-training fine-tune against the two overrides; the nightly browser tests against React Router 7.
## Classifier dataset export (2026-10-18, user: "I've categorised all the transactions. Can you extract all the transactions details including embedding, and their assigned categories. Build this into a dataset for classifier training.")
- [x] `model_training.classifier_dataset` + `repository.list_labelled_transactions`; 72 unit tests, 22 mutations caught; dataset `clf-377dcd9a3d28` written locally (7,230 rows, 768-d Gemini embeddings, 44 classes), verified against the database and Qdrant. PR open, NOT merged.
- [x] `.gitignore` now covers `model-training/dataset/`, `model-training/output/` and `*.parquet`.
- [ ] Awaiting the user: register the dataset in ClearML (hosted app.clear.ml, a third party) or keep it local; decide which `label_source` values to trust for training.
- [ ] Not done: training or evaluating a classifier (not asked).

## PR #47 and PR #48 merged (2026-10-18, user: "merge")
- [x] #47 merged (f7cb0d8); main merged into the #48 branch, logs resolved keep-both in time order; #48 merged after its checks passed.
- [ ] Still open for the user: ClearML registration of `clf-377dcd9a3d28` (hosted, real bank data), and which `label_source` values to trust for training.

## Epic 13 (Account Balance) status correction (2026-10-18, user: "Did i put a reqyureement to see the balance of my accounts? I don't see if implementation anywhere.")
Older lines above are left as written; read them with this correction. Only part of Epic 13 was ever built.
- [x] Database unit: tables `accounts`, `account_keys`, `statement_accounts`, `balance_anchors` (deployed).
- [x] Ingestion Worker unit: account resolution, per-account closing-balance capture, one-time backfill (run 2026-10-05). Delivers US-13.1 and US-13.7.
- [ ] API Service unit: NOT STARTED (no account, anchor or balance endpoints). US-13.2 to US-13.6 depend on it.
- [ ] Frontend unit: NOT STARTED (no balance section on the Dashboard, no account management or anchor entry). US-13.2 to US-13.6.
- [ ] Not implemented as a result: balance for a date or month (US-13.4), balance over time (US-13.5), discrepancy warning (US-13.6), account tidy-up (US-13.2), anchor entry (US-13.3; `balance_anchors` is empty).
- Awaiting the user: whether to build the API Service and Frontend units (design is approved in `application-design.md`; Functional Design and Code Generation for both are still to do).

## Epic 13 completion (2026-10-18, user: "continue the ai-dlc the missing parts")
Resumes the approved build order for the two units never built. Read with the correction above.

#### Unit: API Service (Epic 13)
- [x] Functional Design — Complete & Approved (2026-10-18, user: "Approved"; 7 questions answered in chat; `construction/api-service/functional-design/` AR-51..AR-67). NFR Requirements, NFR Design, Infrastructure Design skipped per the approved execution plan. Security Baseline and Resiliency Baseline extensions: disabled, skipped. Property-Based Testing (Partial) applies
- [x] Code Generation — Complete & Approved (2026-10-18, user: "Approve"; 21 of 21 plan steps; 713 tests pass; `construction/api-service/code/account-balance-summary.md`). *(Corrected 2026-10-18: this line said "not started" and the one above "awaiting the user's answers" after both stages had been approved.)*

#### Unit: Frontend SPA (Epic 13)
- [x] Functional Design — **Complete, pending the user's approval** (2026-10-18; plan `construction/plans/frontend-account-balance-functional-design-plan.md`, 5 questions all answered in chat; Epic 13 sections added to `construction/frontend/functional-design/frontend-components.md` and `business-logic-model.md`).
- [x] Code Generation — **Complete, pending the user's approval** (2026-10-18; 20 of 20 plan steps; 651 Frontend tests pass [327 baseline + 324 new], run twice; `tsc`/`eslint`/`vite build` clean; 25 of 25 mutations caught; browser check and the dispatched nightly e2e run both clean, no defects; `construction/frontend/code/account-balance-summary.md`). US-13.2..13.6 implemented.

#### Then
- [x] Build and Test — **Complete and approved** (2026-10-19, user: "Approved.") (2026-10-19; `construction/build-and-test/account-balance-api-frontend-completion-build-and-test-summary.md`). 2,372 unit tests pass across all four units; 4 integration/contract checks pass; a 5th (a real-image docker-compose integration check) was attempted, caused a ~12s live database restart (self-healed, no data loss, fully disclosed and documented), and was not retried at the user's choice. **Epic 13 is functionally complete.** Not deployed; see the summary's 5 open decisions.

- [x] (2026-10-18) API Service Functional Design: questions answered in chat (7 of 7), artifacts written (`business-rules.md` AR-51..AR-67, `business-logic-model.md`, `domain-entities.md`), upstream documents amended in place (requirements FR-AB-7/A-8/A-4/FR-AB-8, stories US-13.3..13.6, component-methods). **Complete, pending the user's approval**; the amended requirements are part of what is being approved. Code Generation not started.

- [x] (2026-10-18, user: "Approved") API Service Functional Design **approved**, including the amended requirements and stories.
- [ ] (2026-10-18) API Service Code Generation: **Part 1 (Planning) complete, awaiting the user's approval** of `construction/plans/api-service-account-balance-code-generation-plan.md` (21 steps). Part 2 (generation) not started; no code written.

- [x] (2026-10-18, user: "Approve, keep PATCH (Recommended)") API Service Code Generation **Part 1 (Planning) complete and approved**, PATCH kept. Part 2 (generation) in progress; progress is ticked in `construction/plans/api-service-account-balance-code-generation-plan.md`.

- [x] (2026-10-18) API Service Code Generation **Part 2 complete, pending the user's approval**: 21 of 21 plan steps done; 713 tests pass (467 existing + 246 new) under both Hypothesis profiles; 45 of 45 mutations caught; real-data checks on a scratch copy all agree (28 of 113 period gaps, 125 of 125 closing dates, 480 of 480 independent balances, lookup 16 ms). Summary: `construction/api-service/code/account-balance-summary.md`. Frontend unit not started.

- [x] (2026-10-18, user: "Approve") API Service Code Generation **approved**; API Service unit complete for Epic 13. Frontend SPA unit Functional Design **started**.

- [x] (2026-10-18) Frontend SPA Functional Design: questions answered in chat (5 of 5: Balances as a fifth Dashboard tab, chart of combined total plus the 7 largest accounts plus "Other accounts", discrepancy summary line with details on request, an Accounts section with dialogs, no nav badge); design written as Epic 13 sections of `frontend-components.md` and `business-logic-model.md`; traceability of every US-13.2..13.6 criterion in the plan. **Found and corrected an API Service documentation error** while comparing the approved contract with the built DTOs (series range is `start`/`end`; discrepancy statement ids are nullable); no code changed. **Complete, pending the user's approval.** Code Generation not started.

- [x] (2026-10-18, user: "Approve") Frontend SPA Functional Design **approved**. Code Generation Part 1 (Planning) **started**.

- [ ] (2026-10-18) Frontend SPA Code Generation **Part 1 (Planning) complete, awaiting the user's approval** of `construction/plans/frontend-account-balance-code-generation-plan.md` (19 steps). Part 2 (generation) not started; no code written.

- [x] (2026-10-18, user: "Approve, and add a Playwright scenario") Frontend SPA Code Generation **Part 1 (Planning) complete and approved**, now 20 steps (a Playwright step added). Part 2 (generation) in progress; progress is ticked in `construction/plans/frontend-account-balance-code-generation-plan.md`. Noted: the nightly e2e job has failed every night since at least 13 Oct (pre-existing spec drift in the Settings, Transactions and Dashboard specs; offered as a separate task).

- [ ] (2026-10-18) Frontend SPA Code Generation **Part 2 in progress: steps 1-13 done, 14 written but not yet verified, 15-20 not done** (plan: `construction/plans/frontend-account-balance-code-generation-plan.md`). Frontend suite 651 pass (327 baseline unchanged); `tsc` clean; `eslint` unchanged (5 baseline warnings); API suite 725 pass; database suite 262 pass. Step 14: the Playwright scenario and e2e seed accounts are committed; the nightly workflow was dispatched on this branch (run 39107017262) and its result had NOT been read when work stopped. Step 15 (look at it in a browser) was started: a scratch stack was built and the Dashboard loaded and signed in, but the Balances tab itself was not yet looked at; the scratch stack has been stopped and removed. Stopped because the usage limit was reached.

- [x] (2026-10-18) Frontend SPA Code Generation: all 20 plan steps complete. 651 tests pass (327 baseline unchanged + 324 new, run twice); `tsc` clean; `eslint` unchanged (5 baseline warnings); `vite build` succeeds; 25 of 25 deliberate mutations caught; the dispatched nightly e2e workflow passed (6 new cases + the fixed dashboard case, only pre-existing unrelated Settings/Transactions failures); the browser check against a scratch stack found no defects. **Epic 13 is functionally complete** across all four units (Database, Ingestion Worker, API Service, Frontend SPA), **pending the user's approval of this stage** and then Build and Test. Deployment (API and frontend image rebuilds, the API restart) and the user guide remain, as does repairing the pre-existing Settings/Transactions e2e spec drift (offered separately, not part of Epic 13).

- [x] (2026-10-19, user: "Approve") Frontend SPA Code Generation **approved**. **All Epic 13 units complete** (Database, Ingestion Worker, API Service, Frontend SPA). Build and Test phase **started**.

- [x] (2026-10-19) Build and Test for Epic 13's API Service and Frontend SPA completion: 2,372 tests pass across all four units (262 + 734 + 725 + 651); build/lint/type-check clean; integration checks (API live-data, Frontend contract, Frontend browser check, the real dispatched nightly e2e run) all pass. A real-image docker-compose integration check caused a brief live database restart (self-healed, no data loss, disclosed immediately, documented as a warning); the user chose not to retry it. **Awaiting the user's approval** to proceed to Operations (deployment: rebuild and restart the API and frontend images, add the two new settings to `.env.example`/`docker-compose.yml`).

- [x] (2026-10-19, user: "Approved.") Build and Test **approved**. **Epic 13 construction loop complete across all four units.** Operations is a placeholder phase in this project (no defined workflow); deployment is a real action on the live system and awaits the user's explicit instruction.

- [x] (2026-10-19, user: "Merge the PR only") **PR #50 merged to main** (merge commit 3b880210). Epic 13 (Account Balance at a Point in Time) is now complete in source across all four units. **Not deployed**: the running containers still serve the previous images. Deployment needs: add `reporting_time_zone`/`balance_mismatch_tolerance` to `.env.example` and `docker-compose.yml`, then `docker compose build api-service frontend && docker compose up -d` (see `build-instructions.md`'s addendum for the hazard to avoid if testing an isolated copy first).

- [x] (2026-10-19, user: "Go ahead deploy.") **Epic 13 deployed to the live stack.** PR #52 (settings config) merged. api-service and frontend images rebuilt from main and the live containers restarted; database and ingestion-worker unchanged (database container was recreated by compose, confirmed healthy with data intact: 7230 transactions, 20 accounts). Verified live: health checks, CORS PATCH preflight, the two new settings loaded, all four new endpoints live and requiring authentication. **Epic 13 (Account Balance at a Point in Time) is complete, merged and deployed.** No anchors have been entered yet; the user's first balances are entered at runtime through the new UI.

- [ ] (2026-10-25, user: "fix the issues.") **Nightly e2e failures: root cause found and fixed on branch `fix/e2e-settings-transactions-drift`** (commit 0422520). Not spec drift: a product bug since the initial commit. `AuthProvider` gave the API client the saved token only in an effect, which runs after a child page's first requests, so every full page load (reload, deep link in a signed-in tab) sent those requests with no token, got 401, and was signed out. Fix is one change in `frontend/src/context/AuthContext.tsx` plus `frontend/tests/AuthContext.test.tsx` (3 tests, 2 fail without the fix). Frontend 654 pass, `tsc` clean, `eslint` 0 errors. The real nightly e2e dispatched on the branch (run 40179712258) **passed all 16 cases**, the first green run since the job was added (2026-08-28). Awaiting the user's review of the PR; not merged.

- [x] (2026-10-25, user: "Ok go ahead") **PRs #58 and #59 merged** (56a7e24, 9f15dd0). The sign-out-on-reload fix and the usage ledger refresh are on main.
- [ ] (2026-10-25) **Release 1.2.1 prepared** on branch `release/1.2.1` (VERSION, guide, `docs/v1.2.1/`, releases index; guide check ok, 54 script tests pass). Awaiting its PR merge, then: tag v1.2.1, rebuild the live frontend only, verify. Not yet deployed: the live frontend still has the sign-out-on-reload bug.

- [x] (2026-10-25, user: "Ok go ahead") **Release 1.2.1 complete**: PRs #58, #59, #60 merged; tag `v1.2.1` on 20e8a33; live frontend and API rebuilt and recreated (both report 1.2.1; the worker was left running on its old image, it only logs the version); data intact. The sign-out-on-reload bug is fixed in the running app. The nightly e2e should go green tonight; check the 2026-10-25 18:00 UTC run.

- [ ] (2026-10-25, user: "Resolve all github issues.") **Issue #57 "Balance cannot be set again." fixed on branch `57-change-balance`** (the only open issue). A balance could be changed only from the Accounts list, which the table gave no pointer to, and the dialog opened empty with a carried-over date. Now: a **Change balance** button on every balances-table row that has a balance; the dialog starts with the current amount and date; "Replace balance" is "Change balance". Frontend 660 pass, `tsc`/`eslint`/build clean, real nightly e2e on the branch 17 of 17 (run 40198108510). Plan: `construction/plans/issue-57-change-balance-plan.md` (9 of 9). PR open with "Closes #57"; **not merged, not released, not deployed**. Dependabot has 100+ open dependency alerts; those are alerts, not issues, and were not touched.

- [x] (2026-10-26, user: "merge") **PR #62 merged** (faa6237); issue #57 closed. No open PRs or issues.
- [ ] (2026-10-26, user: "Ok go ahead.") **Release 1.2.2 prepared** on branch `release/1.2.2` (VERSION, guide, `docs/v1.2.2/`, releases index; guide check ok, 54 script tests pass). Awaiting its PR merge, then: tag v1.2.2, rebuild the live frontend and API, verify. Not yet deployed: the live app still lacks the Change balance button.

- [x] (2026-10-26, user: "Ok go ahead.") **Release 1.2.2 complete**: PRs #62 and #63 merged; tag `v1.2.2` on 38355a3; live frontend and API rebuilt and recreated (both report 1.2.2); worker, database and vector database untouched; data intact. Issue #57 is fixed and closed in the running app (Change balance on the Balances table). The guide's Balances screenshot is still the 1.2.0 one and does not show the new button.

- [ ] (2026-11-15, user: "Review all issues, prioritise and then resolve.") **Issues #65-#70 reviewed, prioritised and resolved on branch `issues-65-70`.** Triage and plan: `construction/plans/issues-65-70-triage-and-plan.md` (11 of 13 steps done; the e2e run and the PR remain). Two root causes: the Transactions page knew banks while the Balances tab knew accounts, and account names did not say what kind of account they were. Changes: Transactions Account filter and column with account type (API `accountId` filter and per-transaction `account`); a possible-duplicate-accounts notice on the Balances tab (the DBS 6220 account is listed twice with a balance on each, so the total counts it twice); account naming for GXS pockets plus migration 0022; the Settings Drive card reports an expired connection. Database 268, Worker 751, API 737, Frontend 682 tests pass. **Needs the owner afterwards: merge the two DBS 6220 accounts (#65) and reconnect Google Drive (#70); the Drive refresh token has been refused by Google and the nightly backup has failed every night in the retained log (from 12 Oct).** Not merged, not released, not deployed. Owner instruction 2026-11-15: every issue gets a comment saying what was done or what was clarified before it closes.

- [x] (2026-11-15) **Incident, resolved:** real account data from the live database was pushed to a public branch in test files (and removed within about three minutes by scrubbing and rewriting the unmerged branch); see the audit entry of the same date. The old commits remain fetchable by hash on GitHub until its cleanup. Rule saved: the repository is public, so only synthetic values in anything committed or posted.

- [ ] (2026-11-15, user: "ok merge and deploy. Remember to update guide if you need, before merging.") **Release 1.3.0 prepared on PR #71** (VERSION, guide, `docs/v1.3.0/`, releases index; guide check ok, 54 script tests pass). Next: merge #71, tag v1.3.0, deploy frontend, API and worker, verify (migration 0022 applies at API start), comment on the issues.

- [x] (2026-11-15, user: "ok merge and deploy. Remember to update guide if you need, before merging.") **Release 1.3.0 complete**: PR #71 merged, tag `v1.3.0` on 8adee75, frontend, API and worker rebuilt and recreated (database and vector database untouched), migration 0022 applied. Issues #66-#69 closed; **#65 (merge the two accounts that share an account number) and #70 (reconnect Google Drive, then run an ingestion) are open and need the owner.** The guide's screenshots do not show the new screens.

- [x] (2026-11-15, user: "In future, i would want you to assume your own github account when you work on the repo." then "Ok, i created the github account, its name is jax79sg-agent.") **Claude now works as the GitHub account `jax79sg-agent`** (collaborator, write not admin; token expires 2027-01-14). Wired in the git-ignored `.claude/settings.local.json`; verify with `gh api user --jq .login` before any write. Protecting `main` with required review is offered and still undecided.

- [x] (2026-11-15, user: "ok merge and deploy all." then "done.") PRs #64 and #72 (records only) merged; the owner merged the duplicate DBS accounts (19 accounts, none sharing a number) and reconnected Google Drive (verified accepted by Google). **#65 closed with a comment.** #70 stays open.

- [ ] (2026-11-15, user: "review outstanding issues.") **Outstanding: issue #70.** The owner's ingestion ran (10:40 to 11:01 UTC); Drive works, but no account ending 7403 appeared and no file mentions MLife, so the statement is not among the files the app can see. Cause: the Drive scan lists only PDFs directly in one folder, ignores subfolders, shortcuts, images and Google documents, and says nothing about what it ignored. **Waiting on the owner:** where is the MLife statement kept in Drive? Offered, undecided: make the scan report what it ignores (and optionally read subfolders); record zero-activity statements as read instead of failed (23 per run today). **Also open:** 127 Dependabot alerts (14 critical, 62 high) all with a patched version, mostly Pillow, certifi, pyasn1, aiohttp; no branch protection on `main`; guide screenshots stale; agent token expires 2027-01-14.

- [x] (2026-11-15, user: "clear the critical dependbot vulerabilities." then "i meant resolve the vulnerabilities."; merged 2026-11-16 on "Merge when CI is green.", PR #74, merge commit aab91d6) **All 127 open Dependabot alerts (14 critical, 62 high) fixed, lock files only** (certifi, Pillow 13, pyasn1, oauthlib, aiohttp, filelock in the Python locks; vite, vitest, minimatch (npm override), zod in the frontend). The live stack was already patched, so nothing to deploy. Verified from fresh environments: database 268, worker 751, API 737, model-training 72, frontend 682 tests pass; ruff clean; pip-audit and npm audit report nothing. **After merge:** wait for GitHub to rescan, then update the README and guide figures (they still say none open as of 11 Oct).

- [x] (2026-11-16, user: "CI should have compelted." then "merge #75.") PR #73 merged (8676065). GitHub rescanned: **0 open Dependabot alerts, 206 fixed (19 critical, 88 high, 94 medium, 5 low)**. README and guide security figures updated to **217 fixed, none open** (206 + 11 CodeQL), **PR #75 merged (d6552e4)**. The `braces` advisory was withdrawn by GitHub on 23 Oct, so "one unpatched" is gone. Open: no branch protection on `main`, stale guide screenshots, agent token expires 2027-01-14.

- [x] (2026-11-16, user: "For #70, close the issue stating orphaned record.") **Issue #70 closed** as an orphaned record ("not planned") with a comment saying what was found and what follows. No open issues.

- [x] (2026-11-16, user: "I want the Drive scan to both report what it skips, and zero-activity statements to stop counting as failures.") **Drive scan reports what it skips; zero-activity statements no longer fail** on branch `feat/drive-scan-skips-and-no-activity` (plan: `construction/plans/drive-scan-skips-and-no-activity-plan.md`, 10 of 10 steps done). New outcomes `skipped_no_activity` and `skipped_not_a_pdf` with a `skip_reason` (migration 0023, BR-54); WR-1c amended by WR-70, new WR-71. Database 273, worker 774, API 739, frontend 687 tests pass; migration verified from empty on a real Postgres. **Merged as PR #76 and released as 1.4.0 (next line).** **Still undecided:** whether to remember no-activity files so they are not re-read every run (each costs one model call per run).

- [x] (2026-11-16, user: "Yes merge. Release as 1.4.0."; completed 2026-11-17 UTC morning) **Release 1.4.0 complete**: PR #76 merged (3ef3e7b, all 16 checks green), tag `v1.4.0` on 3ef3e7b; API, frontend and worker rebuilt and recreated (database and vector database untouched) after confirming no ingestion run, recategorization job, statement removal or pending embedding was in flight; migration 0023 applied at API start (live alembic 0022 to 0023; the two new outcome values, `skip_reason` and its check exist); `/version` reports 1.4.0, all five containers healthy, data intact. The guide's screenshots do not show the new notice. A pydantic `ArbitraryTypeWarning` about `any` appears in the API and worker start-up logs; it is not from this release (no new `any` annotation in the 1.3.0 to 1.4.0 diff) and was not investigated.

- [ ] (2026-11-17, user: "Let's design and implement a penetration test for this application." then "Also consider https://github.com/cloudflare/security-audit-skill ... And glasswing, that derived from this.") **Penetration test: Requirements Analysis approved 2026-11-17 ("ok approved."); Workflow Planning approved 2026-11-17 ("Approved."); Application Design approved 2026-11-22 ("approve"); Units Generation approved 2026-11-22 ("approved"): plan approved 2026-11-22 (Q1 A new first unit U0 Evidence core so seven units in order U0, U1, U2, U3, U6, U4, U5; Q2 B stacked branches; Q3 A every approval stop), `inception/plans/penetration-test-unit-of-work-plan.md`; artifacts `unit-of-work.md`, `unit-of-work-dependency.md`, `unit-of-work-story-map.md` in `inception/application-design/penetration-test/`; execution plan amended (seven units, register and validator moved to U0). INCEPTION PHASE COMPLETE; inception pull request opened 2026-11-22 as #78 (targets `docs/release-1.4.0-record`, stacked on #77, bound to this session, no checks reported yet). CONSTRUCTION PHASE started: **U0 Evidence core, Functional Design complete and approved** (2026-11-22, "continue."); **Code Generation Part 1 (plan) written and approved 2026-11-22 ("continue", including the stated ~30 MB PyPI download); Part 2 (generation): Part A (Steps 1 to 9, skeleton and Leak Check) complete and approved (2026-11-22, "continue", commit 836e18a); Part B (Steps 10 to 16, the register) complete and approved ("continue", commit 11b15f6); Part C (Steps 17 to 22: validator V-01 to V-18, validate and schema commands, schema.json, rule-coverage meta-test and worked example, CI workflow test-pentest.yml, README and code summary) complete and verified 2026-12-05 (849 tests passing, every one of the 83 rule ids named by a test, ruff clean, schema in step, leak check clean in full and shapes-only modes); Step 23 done: pull request #80 opened 2026-12-05 against `security/pentest-inception` (stacked on #78 and #77), bound to this session, its first CI run pending (not polled); Step 24: completion approved 2026-12-05 ("Continue."). **U0 Evidence core COMPLETE** (Functional Design and Code Generation). **U1 Harness core started** on branch `security/pentest-u1-harness-core` (stacked on the U0 branch): Functional Design plan answered 2026-12-05 (Q1 A resource budget 6 GB and 4 CPUs, 8 GB free; Q2 A pin the vector database to the live container's digest, read once), artifacts generated (`construction/pentest/u1-harness-core/functional-design/`: 98 rules in 17 groups, three validated diagrams), **approved 2026-12-05 ("continue")**; Infrastructure Design plan written 2026-12-05 (`construction/plans/pentest-u1-harness-core-infrastructure-design-plan.md`: live vector-database digest read once per Q2 A; download statement: runner image 1031.5 MB and nginx 21.8 MB compressed; answered Q1 A tmpfs, Q2 A last 3 runs kept locally; artifacts generated in `construction/pentest/u1-harness-core/infrastructure-design/`), **approved 2026-12-05 ("continue")**; Code Generation plan written 2026-12-05 (`construction/plans/pentest-u1-harness-core-code-generation-plan.md`: 14 steps, Part A code and unit tests with no containers, Part B the certificate spike and the first full local run each after the owner's yes), approved 2026-12-05; Part A (Steps 1 to 11) complete and approved ("Approve"); Step 12 certificate spike run 2026-12-05 (every library trusts the throwaway authority, no limitation, teardown clean); Step 13 attempt 1 run 2026-12-06 after the owner's "run it, its quiet" (refused at build: the runner base's Python has no ensurepip; runner Dockerfile fixed and verified by a cache-only build of the runner alone; failed docker output now kept masked in the run logs; teardown clean); Step 13 attempt 2 run 2026-12-06 after "Run it, quiet now" (preflight, build and up passed; refused at seed: a recurring-payment check constraint, plus three more seed defects found by reading the schema and migrations; fixed and pinned by tests; teardown clean); **Step 13 attempt 3 run 2026-12-06 after "run it, its quiet" (run id 20261206-40d2d7): every phase passed, exit 0, the seed and 45 isolation probes passed, teardown clean, live stack untouched; Step 14 documents written, pull request #85 opened 2026-12-06 against `security/pentest-u0-evidence-core` (bound to this session, no checks reported yet when first read, not polled); **U1 Harness core COMPLETE (Code Generation approved 2026-12-06, "continue")**; **U2 Baseline suite started** on branch `security/pentest-u2-baseline-suite` (stacked on the U1 branch): Functional Design plan written 2026-12-06 (`construction/plans/pentest-u2-baseline-suite-functional-design-plan.md`: 16 decisions and 3 questions: exhaustion caps, ASVS bar, crafted PDFs through ingestion), answered 2026-12-06 (Q1 A modest caps, Q2 A ASVS level 1 is the bar, Q3 A crafted PDFs end to end); artifacts generated 2026-12-06 in `construction/pentest/u2-baseline-suite/functional-design/` (148 rules in 18 groups, four validated flow diagrams, eight points for review), **approved 2026-12-08 ("Approve")**; U2 Code Generation Part 1 (the plan) written 2026-12-08 (`construction/plans/pentest-u2-baseline-suite-code-generation-plan.md`: 25 steps in three parts, 16 decisions, one new package pair psycopg and psycopg-binary about 4.3 MB, seven points for review, no questions; Part A the kit and the suite phase, Part B the twelve modules and a polarity check ending at Owner Stop 1, Part C two full local runs each after the owner's yes and quiet confirmation), **approved 2026-12-10 ("Approve")**; Part A (Steps 1 to 10, the kit and the suite phase) complete 2026-12-10; Part B (Steps 11 to 21: 139 penetration tests in twelve areas, the polarity check, all 148 rules named; 1559 harness tests; nothing run in Docker) complete 2026-12-10 (`construction/pentest/u2-baseline-suite/code/code-summary.md`); **at Owner Stop 1, waiting for the owner's yes and quiet confirmation for the first full local run****: `construction/plans/pentest-u0-evidence-core-code-generation-plan.md` (24 steps in three parts, three owner stops, no questions; one stated download of Python packages from pypi.org, about 30 MB; Leak Check built first) on branch `security/pentest-u0-evidence-core` (plan `construction/plans/pentest-u0-evidence-core-functional-design-plan.md`: 12 decisions and 2 questions answered Q1 A severity by a written two-axis table, Q2 B I create the git-ignored leak-check literals file; artifacts `construction/pentest/u0-evidence-core/functional-design/` domain-entities.md, business-rules.md, business-logic-model.md; two additions flagged for review: credential-shaped detector S-07 and diff-mode scanning of file names and commit messages). Application Design detail: plan with 15 decisions and 4 questions (`inception/plans/penetration-test-application-design-plan.md`), answered 2026-11-22 (Q1 A stub container with throwaway CA, Q2 B Playwright Python image as runner, Q3 C live-stack protection and ask before each local run, Q4 A no published ports, which amends PT-FR-1), artifacts in `inception/application-design/penetration-test/` (13 components, services, dependency diagrams, consolidated design)** (`inception/plans/penetration-test-execution-plan.md`: User Stories skip; Application Design and Units Generation execute; six units U1 harness, U2 baseline suite, U3 scanners, U6 live exposure check, U4 code audit with capped sub-agents, U5 report/runner/CI; sub-agent caps proposed for the owner to adjust) (all 12 questions answered 2026-11-17; `inception/requirements/penetration-test-requirements.md`; six assumptions to confirm, notably the task-scoped sub-agent exception, high/critical findings told to the owner before they are committed, and the VPN treated as a network neighbour) ; the questions were in `inception/requirements/penetration-test-questions.md` (live-stack handling, attackers, scope, tools, model-facing paths, resource-exhaustion limits, where findings are kept (the repository is public), fix policy, CI, whether to use the Cloudflare skill's method or install it, how to get independent verification given the no-sub-agents rule, and what Glasswing means here). Nothing has been tested and the live stack has not been touched. Work is on branch `security/pentest-inception` (stacked on PR #77's branch). Specific suspected weaknesses are kept out of this public repository by design.
