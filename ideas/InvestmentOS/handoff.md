# InvestmentOS — Engineering handoff

**Checkpoint:** 2026-12-10, interactive author work. **Branch:** main. **Active layer:** P1 Data Layer. **Scope:** design, contracts, reference DDL, synthetic verification and planning only. No application implementation authorized. Scheduled automation intentionally disabled by the owner; do not resume or create another automation.

## Start here

Read [AGENTS.md](AGENTS.md) first, then the [live design closure ledger](planning/09-design-closure-ledger.md), [master plan](MasterPlan.md), [development plan](DevelopmentPlan.md), and [P1 parent cards](phases/P1-evidence-data/Cards.md). The ledger is authoritative for live task status. Last ledger checkpoint before this handoff: commit 1ae3ce22f1b458329e0d18a338533f14cfc4d6e8, blob 16ce64784795a03ee6f92a80fb5df2a5c1aee712. Always read the latest main; do not use this handoff as a stale overwrite source.

Owner intent: robust modular Data Layer, Rust-first, storage abstraction rather than universal ORM, SQLite reference control plane, Arrow/Parquet/DuckDB bulk storage, OSINT/free-first with per-operation rights, optional integrations (including ConfigForge), no compulsory extra repository/services. Work on exactly one layer at a time. Finish all unblocked P1 tasks and indispensable P0 prerequisites, perform one bounded skeptical self-review and fix concrete defects, prepare exact implementation leaf briefs, then obtain actual independent approval. Never move to P2 merely because P1 has an external blocker. No app coding before global gates. Commit each coherent increment, preserve prior evidence, do not force push, no fake reviewer/test claims or indefinite re-review.

## Current status

| Task | Author status | Evidence / next |
|---|---|---|
| D1-A1 | DONE | Exact current P0/P1/provider schema validation and semantic reference evidence in ledger and specifications/checks/wire_schema_reference.py. |
| D1-B | DONE | Metadata/budget/publication reference design, five verified migration prefixes after D1-C1. |
| D1-C1 | DONE | Physical layout, SnapshotSet, file holds, cursor and revocation fence; exact 52-table reference integration. Native Arrow/Parquet remains unverified. |
| D1-C2 | DONE | 46-case fault matrix and restart/uncertain commit/GC reconciliation, actual reduced process-death oracle. |
| D1-C3 | DONE | Metric quality policy, exact rational all-pairs comparison, root independence, conservative temporal freshness and bounded repair; actual synthetic cases. |
| D1-C4 | OPEN | Backup/recovery/capacity/compaction contract drafted and reduced tests pass. Candidate 0006 maintenance publication must be integrated against exact current 0001–0005; freeze sixth prefix from actual execution. |
| D1-C | OPEN | Aggregate closes only after D1-C4. |
| SR-P1 | OPEN | Finite independent-minded author self-review after aggregate, concrete fixes and regressions. |
| D-PLAN-03 (P0/P1 subset) | OPEN | Exact leaf briefs and register/index synchronization; no READY until approvals. |
| D0-A | BLOCKED | Native approved Rust/toolchain/dependency lock/SBOM/advisories and actual engine/Arrow/Parquet compatibility. |
| P1-D / independent gate | BLOCKED | Actual independent reviewers/evidence; no invented acceptance. |

D0-C-LIVE and alternate backend/source activation remain parked, not offline design blockers. Other layers remain backlog, not active work.

## New verified work in this handoff checkpoint

All four new reference scripts were actually executed locally with Python 3.13.5, SQLite 3.46.1 where applicable, and the committed blobs matched their locally tested bytes. Counts are synthetic/reference acceptance, not production conformance.

| Artifact | Actual checks | Exact tested Git blob |
|---|---:|---|
| [fault_reference.py](specifications/checks/fault_reference.py) | 12/12 subprocess SIGKILL cases | 1f006050934469a59e208a7f7233e51103909f2d |
| [quality_reference.py](specifications/checks/quality_reference.py) | 27/27, both input orders | f44d1a35aa3239060cd9c61600f7cae364cae4be |
| [backup_reference.py](specifications/checks/backup_reference.py) | 12/12 reduced backup/restore cases | 81cef36c231afbfc895115615c1ce013dfe4ce8f |
| [maintenance_reference.py](specifications/sql/maintenance_reference.py) | 16/16 reduced-parent DDL checks | 9655a1b276522c8f5ea3d178941149379657038b |

Total 67 distinct new reference scenarios; no double-count for input permutations. The process-death test is a reduced five-table catalog, not actual power-loss or full-schema native acceptance. An earlier narrated exact-schema crash script was absent on main; do not count that as durable evidence. Existing exact 52-table integration evidence remains in the previous ledger and [migration-reference-manifest.json](specifications/sql/migration-reference-manifest.json). New candidate DDL is [p1-maintenance-publication.sql](specifications/sql/p1-maintenance-publication.sql), blob 84a93da96f9790a47a04468ddb96c10c69ebf0e5. It is NOT yet a verified migration prefix. Do not invent its full-schema fingerprint.

Normative new specifications:
- [24 — Fault injection/reconciliation](specifications/24-P1-fault-injection-and-reconciliation.md): FI-01–46, exact OLD/NEW/BOTH/ABSTAIN outcomes, unknown commit recovery, boot ownership and orphan/GC.
- [25 — Quality and repair](specifications/25-P1-quality-and-source-repair.md): V0 context-only, no recommendation if required grade unmet; V1 all mandatory evidence gates; V2 independent corroboration or reviewed metric-specific authoritative exception; conflict blocks eligibility, not just score penalty; current rights. Correct freshness upper bound, not lower bound. Controlled repair/promotion and rollback.
- [26 — Recovery and capacity](specifications/26-P1-recovery-and-capacity.md): backup cut protected until SQLite online backup completes, immutable file holds, current rights reconciliation, authenticated backup completion, RPO/RTO targets, disk reserve/scrub, compaction plan and receipt, deterministic workload recipe. Maintenance publishes without pretending to be provider acquisition; coverage and original source receipts remain unchanged.

Reproduction from repository root:

```sh
python ideas/InvestmentOS/specifications/checks/fault_reference.py
python ideas/InvestmentOS/specifications/checks/quality_reference.py
python ideas/InvestmentOS/specifications/checks/backup_reference.py
python ideas/InvestmentOS/specifications/sql/maintenance_reference.py
```

## Immediate next task — D1-C4 exact 0006 integration

Owner: Data/storage design author. Needs: completed D1-B/D1-C1, specifications 23/26, nine source SQL blobs pinned in migration-reference-manifest.json. Target 0.1.0, EconData Core. Allowed files: design SQL/checks, specification 26, migration-reference-manifest.json, live ledger, relevant leaf briefs. No Rust app code.

1. In an authorized checkout, read current main and verify nine source blobs and existing five assembled migration hashes/fingerprints using specifications/sql/physical_integration_reference.py (load/apply/fingerprint helpers). Do not regenerate or rewrite prior SQL. Run existing exact integration oracle as baseline only if necessary for new prefix. Verify candidate 0006 exact blob above.
2. Append 0006 bytes after existing fifth migration. Use one runner-owned transaction per actual pending chain, trusted packaged SQL, foreign_keys ON, WAL/FULL, immutable history. Check prior five fingerprints unchanged, exact new sixth-prefix fingerprint and expected 53 user tables. Test fresh install, upgrade 0005->0006, rollback on injected failure, no-op replay, existing source data/history unchanged. Derive new SHA-256 and fingerprint only from executed exact bytes. The approved native engine remains a separate gate (reference runtime 3.46.1 is below DEP-002 minimum).
3. Full-schema maintenance reference test: seed real source/rights/dataset and one available sealed manifest via existing physical integration helpers with synthetic files. Pin old manifest; claim immutable scoped compaction plan and hold every input/output via physical_retention_hold(kind=retention, owner_id=job ID). Publish new sealed manifest with same exact logical digest and row lineage; same transaction CAS pointer, catalog.compacted outbox, sealed maintenance result and terminal hold release. Verify ingest_request/ingest_receipt/coverage records unchanged, old pinned manifest remains readable, original receipt remains exact. Check no partial state on injected failure after pointer, wrong scope/digest, missing hold, stale parent/fence/expiry, changed request key digest, authorized replay returns original result even after later generation, revocation denies replay/output, GC cannot race live hold, immutable terminal and FK/integrity. Use real local SQLite and filesystem but label symbolic authority/Parquet data limitations.
4. Inspect failure paths, fix only specific defects. Commit test and exact DDL/read-back. Update migration-reference-manifest.json with sixth prefix only on actual success; append evidence and limitations to specification 26. Close D1-C4 then D1-C aggregate only after finite author acceptance. Do not label native, performance, or independent gates passed.

Stop if exact input bytes cannot be verified, schema has changed concurrently, or runtime cannot execute tests. Record precise blocker; do not fabricate hashes or mark DONE. Local chat container had no GitHub DNS, no cargo/rustc, no pyarrow/DuckDB; a normal authorized Claude checkout should avoid the byte-transfer issue. Connector reads/writes to GitHub main succeeded in chat. No credentials should be committed.

## After that — finish the active layer, not the next

- SR-P1: one finite skeptical pass over DL-I01–10 and ST-C01–10, P0 budget/security, source-rights/retention, PIT/source identity, receipt/coverage, physical lifecycle/lock order, fault matrix and quality/backup/maintenance. Record finding ID, severity, exact source line/contract, fix, regression evidence. Confirm legacy DataLayer.md sections 5–6 (unvalidated recommendation and trust-score conflict selection) and P1-06 older V wording explicitly superseded by DL-001/spec 25; update contradictions rather than leave two authoritative rules. Check source archive retention never overrides operation rights. Validate actual dependencies and plan DAG. Do not declare independent review from own self-critique.
- Exact P0/P1 implementation leaf briefs under existing P0/P1 parents: use planning/08-configforge-planning-model.md and canonical card-register.json. Every leaf: exact ID, goal, why, dependencies, owner/product/version, status, decided choices, allowed target files, test-first steps, acceptance commands and fixture output, stop conditions, docs, organiser answers, reviewer evidence pending. Synchronize register, phase cards, release index and traceability. Make no mandatory extra repo. Avoid delegating unresolved semantics to coding models.
- Native gate: provision approved toolchain, lock exact dependencies, SBOM/advisories, SQLite runtime >=3.53.4 as currently specified, actual Arrow/Parquet schema and logical roundtrip, native conformance and real fault/recovery/benchmark acceptance per cards. Distinguish design pilot evidence from future production implementation tests. Never claim all 46 fault scenarios ran; current actual crash oracle covers only 12 reduced cases.
- Independent gate: obtain actual cold review and record reviewer evidence, address findings. If no actual independent reviewer available, author work can be complete but P1-D remains blocked. P2–P7 are not eligible until documented P1 exit. Global design gate still forbids application implementation.

Do not ask owner for routine engineering decisions already frozen. Escalate only an actual external blocker or a materially new owner decision. Maintain a single live ledger and update this handoff after material checkpoints. No scheduled automation.
