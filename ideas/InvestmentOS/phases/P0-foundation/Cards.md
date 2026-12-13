# P0 — Foundation

[Tasarım rehberi](../../TASARIM.md)

Status: PLANNED — specifications only; implementation prohibited until global and phase design gates close. Read [baseline](../../planning/00-baseline.md), [contract book](../../planning/03-contract-book.md), [MasterPlan](../../MasterPlan.md), [AGENTS](../../AGENTS.md), [technical specification](../../specifications/00-engineering-and-security.md).

Goal: Architecture and reproducible offline skeleton; lawful source discovery before any live ingestion.

Traceability: MasterPlan §18 P0; R01,R12,R15; T01,T07,T08,T14,T16,T20.

## Card index

| Card | Owner | Dependencies | Title |
|---|---|---|---|
| P0-D | Architect + independent reviewer | — | Design gate, no code |
| P0-01 | Architect | P0-D | Workspace and CI |
| P0-02 | Security | P0-D,P0-01 | Threat model and capability broker contract |
| P0-03 | Data | P0-D,P0-01 | Source registry and acquisition research |
| P0-04 | SRE | P0-D,P0-01 | Local deployment, backup and fault harness |
| P0-05 | Data + SRE | P0-03,P0-04,P1-02,P1-06 | Early lawful archive schedule |

## P0-D — Design gate, no code

**Owner:** Architect + independent reviewer · **Depends on:** — · **Status:** VERIFIED · [Design decision](../../planning/20-design-acceptance.md)

**Target paths / artifacts:** planning/; contracts/v1/ design; dependency approval register (future implementation repository unless design artifact).

**Implementation sequence / contract:** Reconcile B01–B12 and storage; freeze dependency version/feature/license matrix, module import DAG, schema fields/types and compatibility examples, offline build plan; enumerate every phase design gate and unresolved requirement. Require independent review, not a self-approval.

**Acceptance fixtures / expected behavior:** All dependency versions and source conditions pinned; no critical open conflicts; exact reference commands and fixture hashes recorded; all planned phase design cards tracked.

**Failure handling / exclusions:** Reopen on incompatible dependency or rights evidence. No dependency installation or implementation in this planning repository.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P0-01 — Workspace and CI

**Owner:** Architect · **Depends on:** P0-D · **Status:** PLANNED

**Target paths / artifacts:** Cargo.toml; rust-toolchain.toml; Cargo.lock; crates/contracts; .github/workflows/ci.yml (future implementation repository unless design artifact).

**Implementation sequence / contract:** Create minimal Rust workspace following contract book; feature flags default no external providers; enforce crate layering; pin toolchain/dependencies from gate; lockfile, format, lint, tests, license audit, SBOM and reproducible fixture runner. Use temporary directory per test; no environment credentials.

**Acceptance fixtures / expected behavior:** Clean checkout cargo test --locked succeeds in declared reference environment after dependency provisioning; cargo fmt --check and cargo clippy --locked -- -D warnings pass; no optional services needed; forbidden dependency edge fails CI.

**Failure handling / exclusions:** No business logic, no Python web server, no Kubernetes. Missing package version/license blocks card.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P0-02 — Threat model and capability broker contract

**Owner:** Security · **Depends on:** P0-D,P0-01 · **Status:** PLANNED

**Target paths / artifacts:** crates/policy; contracts/v1/capability.schema.json; fixtures/P0-02 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Use exact principal roles, classification/action/resource selectors, five-dimensional budgets and typed broker commands from specifications 11, 12, 19–21; model has zero direct authority. Enforce current rights at reserve/dispatch and access/output boundary; deny unknown. Host allowlist, deny private/link-local/metadata IPs after resolution and redirects, no shell, isolated worker, redact logs; deny unknown rights.

**Acceptance fixtures / expected behavior:** F07 hostile text cannot invoke private export; expired/changed scope/unknown rights rejected; request to loopback via remote redirect denied; no outbound call in mock. Negative fixture per permission.

**Failure handling / exclusions:** Threat findings unresolved = BLOCKED; no real network in unit tests; no model may mint token.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P0-03 — Source registry and acquisition research

**Owner:** Data · **Depends on:** P0-D,P0-01 · **Status:** PLANNED

**Target paths / artifacts:** registries/sources/; contracts/v1/source.schema.json; fixtures/P0-03 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Inventory original publishers BLS/BEA, SEC EDGAR, Treasury, CFTC, price/ETF candidate, FX/crypto/commodity/options and reference calendars; FRED/ALFRED disabled per SRC-001; record root origin, availability precision, terms snapshot, permitted uses/retention, rate limit, access/cost, fallback, fixture license. Prefer official API; compare OpenBB adapter-only; choose 1 macro and 1 filing or price path plus synthetic fixture for all.

**Acceptance fixtures / expected behavior:** Every source record validates; unknown collection/redistribution permissions deny; Original publisher and EDGAR candidate terms dated; FRED restrictions tested as deny; 429 honors provider delay; no secrets in repo; at least 3 approved sources before declared continuous live archival; fixture-only Evidence Core is independently releasable once offline mandatory gates pass.

**Failure handling / exclusions:** No scrape bypass; no purchased data; candidate not approved until exact rights and access verified.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P0-04 — Local deployment, backup and fault harness

**Owner:** SRE · **Depends on:** P0-D,P0-01 · **Status:** PLANNED

**Target paths / artifacts:** ops/systemd; ops/compose; crates/storage; fixtures/P0-04 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Specify XDG/local directories and restricted permissions; single writer, SQLite online backup to staging; pin dataset manifest and verify all object digests; encrypted private backup; restore to empty directory with consistency checks. Add fake clock/disk-full/crash injection, structured logging.

**Acceptance fixtures / expected behavior:** Backup of synthetic 10-record DB and pinned objects restored with identical logical digests; corrupt object fails restore without serving; initial RPO 24h/RTO 4h measured; secret absent from log. Default local binding only.

**Failure handling / exclusions:** No production deployment; test compose optional; recovery never overwrites sole good backup.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P0-05 — Early lawful archive schedule

**Owner:** Data + SRE · **Depends on:** P0-03,P0-04,P1-02,P1-06 · **Status:** PARKED

**Target paths / artifacts:** registries/collection-plans; fixtures/P0-05 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Define cron-like UTC schedules + source timezone/calendar, collection windows, budget and rights, deterministic idempotency key per source/cursor/window; preserve vintages and option snapshots only where authorized; use a bounded one-source timer/CLI collector runner after P1-02 and P1-06; the full P6 scheduler is not required for early capture; document collection gaps and date precision.

**Acceptance fixtures / expected behavior:** Fixture clock triggers intended runs once; missed window recorded, no fabricated history; denied source never scheduled. Document no real archive begins until rights/ingest tests pass.

**Failure handling / exclusions:** PARKED activation after P1-02, P1-06 and explicit source approval; parked cards are excluded from P0 release blocking; no live ingestion during design.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.


## Executable leaf index — 2026-12-10

Canonical [register](../../planning/card-register.json), [leaf briefs](../../planning/11-P0-P1-leaf-briefs.md), [pinned manifest](../../planning/p0-p1-brief-manifest.json), [tool contract](../../planning/12-planning-tool-contract.md). Every leaf remains PLANNED, not READY. Parent completion requires its children and acceptance; native lock and independent review are blocked.

| Leaf | Prerequisites | Title |
|---|---|---|
| P0-01a | P0-D | Reproducible workspace |
| P0-01b | P0-D, P0-01a | Planning validation and module boundaries |
| P0-02a | P0-D, P0-01 | Typed capability predicates |
| P0-02b | P0-D, P0-01, P0-02a | Local identity and key boundary |
| P0-03a | P0-D, P0-01 | Source registry and operation screening |
| P0-04a | P0-D, P0-01 | Local paths and fault harness |
| P0-04b | P0-D, P0-01, P0-04a, P0-02b | Reduced backup/recovery harness |
