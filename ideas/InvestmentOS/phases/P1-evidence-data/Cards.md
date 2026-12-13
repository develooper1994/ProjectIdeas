# P1 — Evidence and data

[Tasarım rehberi](../../TASARIM.md)

Status: PLANNED — specifications only; implementation prohibited until global and phase design gates close. Read [baseline](../../planning/00-baseline.md), [contract book](../../planning/03-contract-book.md), [MasterPlan](../../MasterPlan.md), [AGENTS](../../AGENTS.md), [technical specification](../../specifications/01-data-and-storage.md).

Goal: First independent data product; versioned observations, raw storage, PIT and evidence report.

Traceability: R01,R02,R11,R12; T01–T04,T07,T12,T13,T16,T17.

## Card index

| Card | Owner | Dependencies | Title |
|---|---|---|---|
| P1-D | Data + Architect + Security | P0-D | Design gate |
| P1-01 | Data | P1-D,P0-03 | Instrument registry and bitemporal observations |
| P1-02 | Data | P1-01,P0-04,P1-05 | Raw CAS and canonical ingest |
| P1-03 | Data | P1-02 | Point-in-time query and manifest reader |
| P1-04 | Product | P1-03,P1-06 | Offline CLI evidence report |
| P1-05 | Risk + Security | P0-02,P1-D,P1-01 | Policy and configuration snapshots |
| P1-06 | Data | P1-02,P1-03 | Initial source adapters and quality |
| P1-07 | SRE + Data | P1-03,P1-06 | Storage growth benchmark and compaction |
| P1-08 | Data + SRE | P1-06,P1-07 | SourceOps self-repair pilot |

## P1-D — Design gate

**Owner:** Data + Architect + Security · **Depends on:** P0-D · **Status:** VERIFIED · [Design decision](../../planning/20-design-acceptance.md)

**Target paths / artifacts:** contracts/v1/{observation,instrument,source,query,manifest,event,rights}.schema.json specifications (future implementation repository unless design artifact).

**Implementation sequence / contract:** Freeze exact SQL table/migration layouts (metadata/private separate), decimal scale/unit registry, temporal types, storage port signatures, manifest serialization, cursor format, source revision order, ACL and synthetic files. Resolve availability date-only semantics and every optional field.

**Acceptance fixtures / expected behavior:** Schema examples and F01–F04,F09–F10 reviewed; wrong time/rights rejected; dependency and snapshot atomicity decision frozen.

**Failure handling / exclusions:** Reopen on failed contract or recovery checks.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P1-01 — Instrument registry and bitemporal observations

**Owner:** Data · **Depends on:** P1-D,P0-03 · **Status:** PLANNED

**Target paths / artifacts:** crates/contracts; crates/storage; migrations/0001; fixtures/P1-01 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Create stable instrument id independent of ticker; effective and known intervals on mappings, units, venue/calendar, multiplier, actions; immutable observation/revision schema and rights linkage; validate decimal/unit/time state; metadata indexes on logical keys. Source timestamp precision explicit, no guessed UTC midnight.

**Acceptance fixtures / expected behavior:** Ticker reuse on different entity resolves correctly as-of; unknown unit rejected; same value zero vs missing preserved; split F04 leaves raw bars untouched. Migration fresh DB and repeat-safe check.

**Failure handling / exclusions:** No implicit ticker merge; no global unique ticker; no raw datasets in SQLite.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P1-02 — Raw CAS and canonical ingest

**Owner:** Data · **Depends on:** P1-01,P0-04,P1-05 · **Status:** PLANNED

**Target paths / artifacts:** crates/storage; crates/sourceops; fixtures/P1-02 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Stream bytes to temp, enforce size/rights, SHA-256 original, fsync and atomic rename; parse validated rows with extraction version, preserve missing/revisions, stage Parquet, publish via catalog CAS and outbox. Registry-controlled provider API, rate/concurrency/backoff cap and root origin. Quarantine invalid rows/batches per frozen atomicity rule; archive errors.

**Acceptance fixtures / expected behavior:** F02 duplicate same request returns prior ref, mismatched payload conflict; crash F10; invalid unit quarantine visible; 429 capped retry; source disabled no fetch; restart no duplicate publication.

**Failure handling / exclusions:** No external provider schema as canonical; no unbounded HTML download; unknown rights deny.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P1-03 — Point-in-time query and manifest reader

**Owner:** Data · **Depends on:** P1-02 · **Status:** PLANNED

**Target paths / artifacts:** crates/storage; crates/edge (read port); fixtures/P1-03 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Capture or pin exact SnapshotSet; check current rights/scope; push filter and projection to DuckDB; filter by valid interval, cutoff and mode BEFORE revision ranking; retain source conflict; deterministic sort/paginate bound to query hash. Local-known requires receipt+acceptance, public-known documented latest availability; return lineage, stale/gaps.

**Acceptance fixtures / expected behavior:** F01 exact cutoffs; F03 conflicts and duplicate origin; unknown publication cannot enter public replay; F09 revoked data blocked even old query; cursor from other snapshot rejected; same query same canonical results.

**Failure handling / exclusions:** No future revision leakage; no fallback to latest; no unlimited result sets.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P1-04 — Offline CLI evidence report

**Owner:** Product · **Depends on:** P1-03,P1-06 · **Status:** PLANNED

**Target paths / artifacts:** crates/edge; docs/cli; fixtures/P1-04 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Expose init/status, source list, observe query, report and export commands with typed ports; print canonical JSON plus optional markdown; display scope, cutoff, knowledge mode, rights and evidence links; safe error mapping per contract book. Local fixture mode, no model or web needed.

**Acceptance fixtures / expected behavior:** F01 report contains 100 not 103 at early cutoff, explicit mode/cutoff; missing source -> partial exit 5; private export denied; same query across interfaces identical.

**Failure handling / exclusions:** No recommendation or account access yet.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P1-05 — Policy and configuration snapshots

**Owner:** Risk + Security · **Depends on:** P0-02,P1-D,P1-01 · **Status:** PLANNED

**Target paths / artifacts:** crates/policy; contracts/v1/policy.schema.json; fixtures/P1-05 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Use specification 27: closed typed registry, operator ceiling and task narrowing, explicit root/task identity, atomic config activation+epoch/outbox and current composite policy hash. Hard security/rights/risk/IPS separately intersect. Use specifications 11–12 and 19–21 for atomic budget reservation, trusted actual/late usage and release. ConfigForge optional parity adapter.

**Acceptance fixtures / expected behavior:** Higher-priority denial cannot be overridden; expired token fails; same snapshot stable hash; concurrent budget reservations cannot overspend; no ConfigForge required to boot.

**Failure handling / exclusions:** User preference cannot grant arbitrary capability; secrets stored as references.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P1-06 — Initial source adapters and quality

**Owner:** Data · **Depends on:** P1-02,P1-03 · **Status:** PLANNED

**Target paths / artifacts:** crates/sourceops/adapters/{macro_original,edgar,fixture}; fixtures/P1-06 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Map approved original-publisher macro observation/release endpoints (BLS/BEA/Treasury as candidates) with date bounds and explicit missing; collect vintages only if permitted, FRED/ALFRED disabled per SRC-001; map SEC accession, filing acceptance and XBRL context, taxonomy, units; separate filing facts from restatements. Add approved price adapter after rights pilot, fixture price until then. Source reliability/freshness metadata, type/range/unit checks, root-origin clusters; V0 contextual only (structural invalidity is rejected or lawfully quarantined); V1 all domain/rights/PIT/freshness/coverage gates and no unresolved material conflict; V2 also independent origin clusters or reviewed metric-specific authoritative exception (DL-001/specification 25).

**Acceptance fixtures / expected behavior:** Two synthetic or expressly licensed vintages replay; amended filing no overwrite; same copied press source counts once; broken payload triggers degraded health; 3 lawful sources flowing required only for declared live collector release; offline fixture-driven Evidence Core remains independently releasable after its mandatory gates.

**Failure handling / exclusions:** No fabricated price feed, no blanket source redistribution assumption; FRED/ALFRED denied for storage/model use by default; source-specific rate limits frozen in design.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P1-07 — Storage growth benchmark and compaction

**Owner:** SRE + Data · **Depends on:** P1-03,P1-06 · **Status:** PLANNED

**Target paths / artifacts:** benchmarks/storage; crates/storage; fixtures/P1-07 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Generate deterministic 1m/100m/1b datasets, distribute series/revisions, ingest/scan while compacting. Publish new manifest only after logical equality and pins; collect p50/p95/p99, RSS, bytes/row, queue age, write and restore. Compare thresholds in Storage §Scale gates.

**Acceptance fixtures / expected behavior:** F10 pin survives compaction; 100m reference gates evaluated and recorded, no fabricated numbers; 1b exploratory; failed gate creates profiling issue or scale-out card activation, not silent data loss.

**Failure handling / exclusions:** No distributed store until measured gate; do not allocate enormous disk without approved budget.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P1-08 — SourceOps self-repair pilot

**Owner:** Data + SRE · **Depends on:** P1-06,P1-07 · **Status:** PLANNED

**Target paths / artifacts:** crates/sourceops; registries/adapters; fixtures/P1-08 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Detect schema/quality/latency drift on frozen fixture; isolate source; create candidate declarative mapping in sandbox; replay golden fixture and shadow compare, require rights/independent validation; immutable versions and rollback; source fallback by root-origin policy.

**Acceptance fixtures / expected behavior:** Seeded field rename detected; old parser remains until candidate passes; invalid candidate cannot publish; fallback marks origin and staleness; missing fallback yields explicit gap.

**Failure handling / exclusions:** No autonomous bypass of authentication, rate limits or terms; candidate generation optional.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## DL-001 reliability acceptance refinement

Follow [Data Layer reliability contract](../../specifications/14-P1-data-layer-reliability.md) and [reference vectors](../../fixtures/design/data-layer-invariants.json). P1-D must freeze exact SnapshotSet, quality/coverage, atomic group publication, idempotency/watermarks, integrity scrub and pin/revocation/recovery semantics. P1-06 quality levels are V0 context-only, V1 domain validated, V2 decision-grade with independent roots or explicit authoritative-source policy; no arbitrary fallback. P1-02/03/07 require actual fault and integrity checks; P0-04 restore and P1-08 repair gates apply. D1-C1–C4 and SR-P1 record remaining design work. No READY or runtime acceptance implied.


## Executable leaf index — 2026-12-10

Canonical [register](../../planning/card-register.json), [leaf briefs](../../planning/11-P0-P1-leaf-briefs.md), [pinned manifest](../../planning/p0-p1-brief-manifest.json), [tool contract](../../planning/12-planning-tool-contract.md). Every leaf remains PLANNED, not READY. Parent completion requires its children and acceptance; native lock and independent review are blocked.

| Leaf | Prerequisites | Title |
|---|---|---|
| P1-01a | P1-D, P0-03 | Canonical wire primitives and envelopes |
| P1-01b | P1-D, P0-03, P1-01a | Seven-prefix migration runner |
| P1-02a | P1-01, P0-04, P1-05 | Bounded CAS and staging |
| P1-03a | P1-02, P1-03b | Bounded native PIT query |
| P1-05a | P0-02, P1-D, P1-01, P1-05b | Durable rights and budget commands |
| P1-06a | P1-02, P1-03 | BLS synthetic adapter |
| P1-01c | P1-D, P0-03, P1-01b | Instrument, unit and revision identity |
| P1-05b | P0-02, P1-D, P1-01 | Effective configuration and epoch |
| P1-02b | P1-01, P0-04, P1-05, P1-02a | Canonical batch publication and coverage |
| P1-02c | P1-01, P0-04, P1-05, P1-02b | Atomic group and lost-ack replay |
| P1-03b | P1-02 | SnapshotSet, lease and cursor |
| P1-03c | P1-02, P1-03a | Current-rights output fence |
| P1-06b | P1-02, P1-03, P1-06a | SEC synthetic facts and filings |
| P1-06c | P1-02, P1-03, P1-06a, P1-06b | Registry activation and collector import |
| P1-06d | P1-02, P1-03, P1-06c | Metric quality and source independence |
| P1-04a | P1-03, P1-06 | Offline evidence CLI |
| P1-07a | P1-03, P1-06 | Scrub and compaction maintenance |
| P1-07b | P1-03, P1-06, P1-07a | Full backup, restore and fault matrix |
| P1-07c | P1-03, P1-06, P1-07b | Measured reference workload |
| P1-08a | P1-06, P1-07 | Drift containment and candidate repair |
| P1-08b | P1-06, P1-07, P1-08a | Shadow review, promotion and rollback |
