# P0/P1 — Implementation leaf briefs

Status: design-only, revision 0.3.0-proposed, 2026-12-10. [Canonical register](card-register.json) owns IDs, prerequisites, product/release and status. This is the execution brief, not a second graph authority. All 28 mandatory leaves PLANNED, not READY. P0-05 PARKED. All global design gates, native lock and independent review remain required. No application implementation in ProjectIdeas.

## Shared execution protocol

Every leaf has one owner, goal, prerequisites, exact allowed file set and future acceptance. Specification numbers refer to files in ../specifications; refined 09–27 override earlier sketches. Use pinned reference fixtures from the ledger and manifest, not invented expected values. Fixture changes confined to fixtures/<card-id>/; braces below enumerate names. Future crate/package/command names are proposed, not installed or run. Dependency versions must be approved in D0-A before READY.

1. Claim exact file set and immutable baseline; verify all dependencies, scope, pinned specs and actual native lock. 
2. Copy applicable versioned design vectors unchanged into the named future fixture directory, pin hashes; write listed native tests including negatives/known answers; run targeted command and capture red failure for missing behavior (clean build for workspace bootstrap).
3. Implement only decided contract with approved dependencies; do not improvise missing policy or introduce service/backend/source. Run targeted tests, cargo fmt --check and applicable cargo test --locked --offline -p package; planning tests use Python stdlib only. All commands exit0 and all stated outcomes required. Record exact commit/env/results; no silently skipped required case.
4. Stop on named blockers, scope change or unexplained mismatch; after three failed attempts on same defect return to organiser. Rollback before release only this leaf's unapproved change; never downgrade/overwrite acknowledged state. Use typed restore/disable/reconcile for state. Preserve evidence, old verified store and reviewer record. Update future package docs/changelog and trace; independent reviewer alone marks READY/acceptance. All native tests and independent review remain pending; no evidence fabricated.

## P0-01a — Reproducible workspace

**Parent:** P0-01 · **Owner:** Architect · **Product:** platform · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Reproducible workspace; deliver the observable acceptance below within the parent product boundary.

**Needs:** P0-D plus global design gate and approved lock.

**Decided:** Approved native lock, offline fixture default; S00, DEP-001/002.

**Allowed files:** Cargo.toml; Cargo.lock; rust-toolchain.toml; .cargo/config.toml; .github/workflows/ci.yml; crates/{contracts,storage,policy,sourceops,edge}/{Cargo.toml,src/lib.rs}; fixtures/P0-01a/.

**Test-first command(s):** `cargo fmt --check; cargo test --locked --offline --workspace; cargo clippy --locked --workspace -- -D warnings` (future acceptance; shared steps apply).

**Accept:** Clean checkout after approved dependency provisioning exits 0; no paid provider or secrets; lock/SBOM exact.

**Stop if:** Missing approved toolchain, lock or license. Shared rollback, docs and reviewer/evidence requirements apply.

## P0-01b — Planning validation and module boundaries

**Parent:** P0-01 · **Owner:** Architect · **Product:** platform · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Planning validation and module boundaries; deliver the observable acceptance below within the parent product boundary.

**Needs:** P0-D, P0-01a plus global design gate and approved lock.

**Decided:** Implement only approved planning-tool contract, developer Python stdlib tools not runtime; STOR-001.

**Allowed files:** tools/plan/{index,ready,brief,trace,release}.py; tests/planning/test_plan.py; tests/planning/fixtures/; fixtures/P0-01b/.

**Test-first command(s):** `python -m unittest discover -s tests/planning -p test_plan.py; cargo metadata --locked --offline --format-version 1` (future acceptance; shared steps apply).

**Accept:** All frozen tool vectors match; reject cycles, unknown edges, premature READY and cross-layer driver imports; no brief for blocked leaf.

**Stop if:** Planning-tool spec/fixture or dependency lock missing. Shared rollback, docs and reviewer/evidence requirements apply.

## P0-02a — Typed capability predicates

**Parent:** P0-02 · **Owner:** Security · **Product:** risk-policy · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Typed capability predicates; deliver the observable acceptance below within the parent product boundary.

**Needs:** P0-D, P0-01 plus global design gate and approved lock.

**Decided:** S00,11,12; authenticated roles, current rights, trusted clock and authority interface, no direct model authority.

**Allowed files:** crates/contracts/src/capability.rs; crates/policy/src/{authorize,capability}.rs; crates/policy/tests/authorization.rs; fixtures/P0-02a/.

**Test-first command(s):** `cargo test --locked -p investmentos-policy --test authorization` (future acceptance; shared steps apply).

**Accept:** Pinned p0-capability, p0-privilege-hierarchy, p0-self-review roles/scope/expiry/ancestor; unauthorized effect zero; no caller time.

**Stop if:** Unknown role/permission or ambiguous scope. Shared rollback, docs and reviewer/evidence requirements apply.

## P0-02b — Local identity and key boundary

**Parent:** P0-02 · **Owner:** Security · **Product:** risk-policy · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Local identity and key boundary; deliver the observable acceptance below within the parent product boundary.

**Needs:** P0-D, P0-01, P0-02a plus global design gate and approved lock.

**Decided:** 12 and S00: UDS 0700/0600, peer UID, optional web disabled, approved OS credential provider, no plaintext fallback.

**Allowed files:** crates/edge/src/{local_auth,session}.rs; crates/policy/src/secret_ref.rs; crates/edge/tests/local_auth.rs; fixtures/P0-02b/.

**Test-first command(s):** `cargo test --locked -p investmentos-edge --test local_auth` (future acceptance; shared steps apply).

**Accept:** Wrong UID/expired or reused bootstrap/wrong Origin/CSRF/key unavailable deny; default no listener, no secret log; private path encryption preflight.

**Stop if:** Missing approved key provider/encryption pilot. Shared rollback, docs and reviewer/evidence requirements apply.

## P0-03a — Source registry and operation screening

**Parent:** P0-03 · **Owner:** Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Source registry and operation screening; deliver the observable acceptance below within the parent product boundary.

**Needs:** P0-D, P0-01 plus global design gate and approved lock.

**Decided:** 13,15; SRC-001/002/003; BLS/SEC profiles; candidate sources disabled, distinct synthetic identity.

**Allowed files:** registries/sources/{fixture,bls,sec_edgar,kap,tefas,sdmx,evds}.json; registries/rights/fixture.json; crates/contracts/tests/source_registry_schema.rs; fixtures/P0-03a/.

**Test-first command(s):** `cargo test --locked -p investmentos-contracts --test source_registry_schema` (future acceptance; shared steps apply).

**Accept:** All candidate definitions valid; synthetic allowed ops pass, unknown/revoked/expired deny; FRED/ALFRED restricted default; root/dataset identity distinct.

**Stop if:** No permission inference from public accessibility. Shared rollback, docs and reviewer/evidence requirements apply.

## P0-04a — Local paths and fault harness

**Parent:** P0-04 · **Owner:** SRE · **Product:** platform · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Local paths and fault harness; deliver the observable acceptance below within the parent product boundary.

**Needs:** P0-D, P0-01 plus global design gate and approved lock.

**Decided:** S00,24,26; XDG, owner lock, disposable child SIGKILL barriers; never target real user disk.

**Allowed files:** ops/systemd/investmentos.service; ops/README.md; crates/storage/src/local_paths.rs; crates/storage/tests/fault_harness.rs; fixtures/P0-04a/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test fault_harness` (future acceptance; shared steps apply).

**Accept:** Reach named hook before kill; 10s barrier/60s case; symlink and ownership reject; original fixture unchanged.

**Stop if:** Unsafe test target or unknown filesystem/ownership. Shared rollback, docs and reviewer/evidence requirements apply.

## P0-04b — Reduced backup/recovery harness

**Parent:** P0-04 · **Owner:** SRE · **Product:** platform · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Reduced backup/recovery harness; deliver the observable acceptance below within the parent product boundary.

**Needs:** P0-D, P0-01, P0-04a, P0-02b plus global design gate and approved lock.

**Decided:** 26 BKP/RST, S00; reduced synthetic 10-record catalog; full P1 recovery later.

**Allowed files:** crates/storage/src/backup_harness.rs; crates/storage/tests/backup_harness.rs; fixtures/P0-04b/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test backup_harness` (future acceptance; shared steps apply).

**Accept:** Exact 10 rows and expected digest restored to isolated staging; incomplete/corrupt/extra/unauthorized rejected; original unchanged.

**Stop if:** Missing encryption for private fixture or digest mismatch. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-01a — Canonical wire primitives and envelopes

**Parent:** P1-01 · **Owner:** Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Canonical wire primitives and envelopes; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-D, P0-03 plus global design gate and approved lock.

**Decided:** H01–H04,10,13,15,27; strict schemas, UTC micros, checked decimals/UUID/hash, no coercion.

**Allowed files:** crates/contracts/src/{ids,time,decimal,observation,query,rights,source,collector}.rs; crates/contracts/tests/wire_contract.rs; contracts/v1/{p0.schema.json,p1.schema.json,provider-parameters.schema.json,config.schema.json,config-registry.json}; fixtures/P1-01a/.

**Test-first command(s):** `cargo test --locked -p investmentos-contracts --test wire_contract` (future acceptance; shared steps apply).

**Accept:** All pinned wire fixtures and full standard schema validator; RFC8785 vectors, strict duplicate/unknown fields; missing≠zero; no network ref resolution.

**Stop if:** Native canonicalization/decimal/time mismatch or unapproved library. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-01b — Seven-prefix migration runner

**Parent:** P1-01 · **Owner:** Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Seven-prefix migration runner; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-D, P0-03, P1-01a plus global design gate and approved lock.

**Decided:** 17,19–23,26,27; exact manifest-pinned assembled SQL; one transaction, verified backup, approved clean-build fingerprints.

**Allowed files:** crates/storage/migrations/{0001_metadata,0002_budget,0003_publication,0004_receipt_seals,0005_physical_catalog,0006_maintenance,0007_configuration}.sql; crates/storage/src/{metadata,migrate}.rs; crates/storage/tests/migrations.rs; fixtures/P1-01b/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test migrations` (future acceptance; shared steps apply).

**Accept:** 55 user tables; all seven approved-engine prefixes, fresh/upgrade/no-op/rollback/history/drift/checksum/FK/integrity; old engine rejects.

**Stop if:** Never learn expected fingerprint from live DB; stop on incompatible history or backup failure. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-01c — Instrument, unit and revision identity

**Parent:** P1-01 · **Owner:** Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Instrument, unit and revision identity; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-D, P0-03, P1-01b plus global design gate and approved lock.

**Decided:** 10,15,H04; exact bitemporal mappings, stable IDs, immutable revisions, split/dividend contracts.

**Allowed files:** crates/storage/src/{instrument,unit,revision}.rs; crates/contracts/src/{instrument,unit,corporate_action}.rs; crates/storage/tests/identity.rs; fixtures/P1-01c/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test identity` (future acceptance; shared steps apply).

**Accept:** Ticker reuse resolves correct as-of identity; identical duplicates collapse, divergent revision conflicts; F04 10x100→20x50, value1000, raw unchanged; unknown unit/time rejected.

**Stop if:** Ambiguous identity/action or overflow => explicit gap. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-05b — Effective configuration and epoch

**Parent:** P1-05 · **Owner:** Risk + Security · **Product:** risk-policy · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Effective configuration and epoch; deliver the observable acceptance below within the parent product boundary.

**Needs:** P0-02, P1-D, P1-01 plus global design gate and approved lock.

**Decided:** 27,B12,12,23; 24 keys, operator ceiling/task narrowing, distinct kind/base root, activation+epoch+outbox.

**Allowed files:** crates/contracts/src/config.rs; crates/policy/src/{config,policy_binding}.rs; crates/storage/src/config_store.rs; crates/policy/tests/config.rs; crates/storage/tests/config_activation.rs; fixtures/P1-05b/.

**Test-first command(s):** `cargo test --locked -p investmentos-policy --test config; cargo test --locked -p investmentos-storage --test config_activation` (future acceptance; shared steps apply).

**Accept:** 28+34 final reference cases represented; stale root/policy denies; same-scope empty task distinct; no-op no epoch/event; ConfigForge optional.

**Stop if:** Missing approved root/registry/authority, unexplained hash; no silent reload. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-05a — Durable rights and budget commands

**Parent:** P1-05 · **Owner:** Risk + Security · **Product:** risk-policy · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Durable rights and budget commands; deliver the observable acceptance below within the parent product boundary.

**Needs:** P0-02, P1-D, P1-01, P1-05b plus global design gate and approved lock.

**Decided:** 11,12,19–21,27; five-dimensional typed commands, actual overrun/late excess, ancestor/fence checks.

**Allowed files:** crates/policy/src/{rights,budget}.rs; crates/storage/src/budget.rs; crates/storage/tests/budget.rs; crates/policy/tests/rights.rs; fixtures/P1-05a/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test budget; cargo test --locked -p investmentos-policy --test rights` (future acceptance; shared steps apply).

**Accept:** All pinned budget/late/exception vectors; real concurrent reserves, duplicate/fence/expiry/ancestor/overrun rollback; no double charge/effect; deny before I/O.

**Stop if:** Unknown authority, descriptor mismatch, clock regression/overflow => suspend/reconcile; preserve usage. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-02a — Bounded CAS and staging

**Parent:** P1-02 · **Owner:** Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Bounded CAS and staging; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-01, P0-04, P1-05 plus global design gate and approved lock.

**Decided:** H05–H09,23–24; generated paths, no-replace install, fsync file/dir, stage fence, source entitlement.

**Allowed files:** crates/storage/src/{blob,physical_file,stage}.rs; crates/storage/tests/blob_stage.rs; fixtures/P1-02a/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test blob_stage` (future acceptance; shared steps apply).

**Accept:** Reuse only verified/current rights; denied raw yields zero raw/stage/backup bytes; short write/fsync/truncation fail; active stage protected; FI-01–09,24,33–37 relevant subsets.

**Stop if:** Bad hash/path/ownership/fence, disk or rights failure; no publish. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-02b — Canonical batch publication and coverage

**Parent:** P1-02 · **Owner:** Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** EconData Core owns canonical batch validation, publication and coverage, with physical writes via storage ports. The later snapshot assessment P1-06d is not a prerequisite for publishing valid evidence.

**Needs:** P1-01, P0-04, P1-05, P1-02a plus global design gate and approved lock.

**Decided:** 22–23,H09; exact physical layout; staged bytes outside writer, atomic manifest/receipt/proof/outbox inside.

**Allowed files:** crates/storage/src/{manifest,ingest,coverage,outbox,parquet_writer}.rs; crates/storage/tests/publication.rs; fixtures/P1-02b/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test publication` (future acceptance; shared steps apply).

**Accept:** Native Arrow/Parquet lossless roundtrip, logical digest/counts; complete/partial/empty/quarantine; no watermark across gap; replay no refetch; stale CAS rollback.

**Stop if:** Missing proof/rights, digest/codec mismatch; no fake manifest. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-02c — Atomic group and lost-ack replay

**Parent:** P1-02 · **Owner:** Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Atomic group and lost-ack replay; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-01, P0-04, P1-05, P1-02b plus global design gate and approved lock.

**Decided:** 22,24; 2–64 unique datasets sorted descriptor, current rights before conflict; exact sealed receipt.

**Allowed files:** crates/storage/src/group_publication.rs; crates/storage/tests/group_publication.rs; fixtures/P1-02c/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test group_publication` (future acceptance; shared steps apply).

**Accept:** Stale second CAS and injected failure leave complete old vector; valid group complete new; one revoked/corrupt member denies all; FI-10–21,26–28,32.

**Stop if:** Missing seal/evidence/authority or uncertain commit => reconcile, no subset. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-03b — SnapshotSet, lease and cursor

**Parent:** P1-03 · **Owner:** Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** SnapshotSet, lease and cursor; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-02 plus global design gate and approved lock.

**Decided:** 23,26,H10; exact pinned generations, <=64 members, TTL<=900s, distinct read guard, signed cursor.

**Allowed files:** crates/storage/src/{snapshot,lease,cursor}.rs; crates/storage/tests/snapshot_cursor.rs; fixtures/P1-03b/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test snapshot_cursor` (future acceptance; shared steps apply).

**Accept:** Old/new vector only; wrong owner/scope/key/expiry denies; no latest substitute; pin and guard prevent GC/retirement; exact cursor vectors.

**Stop if:** Missing key/corrupt snapshot/stale lease; fail closed. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-03a — Bounded native PIT query

**Parent:** P1-03 · **Owner:** Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Bounded native PIT query; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-02, P1-03b plus global design gate and approved lock.

**Decided:** 01,10,23; canonical Observation and QuerySpec/Page; DuckDB filters, cutoff before ranking.

**Allowed files:** crates/storage/src/{pit,parquet_reader}.rs; crates/storage/tests/pit.rs; fixtures/P1-03a/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test pit` (future acceptance; shared steps apply).

**Accept:** F01 LOCAL Feb2=100, Mar1=100, Mar2=103; PUBLIC Feb1=100, Mar1=103; unknown excluded; F03 A100/B103 visible; stable page<=1000; F04 raw unchanged.

**Stop if:** Unknown availability/order or unsupported adjustment => explicit gap/error. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-03c — Current-rights output fence

**Parent:** P1-03 · **Owner:** Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Current-rights output fence; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-02, P1-03a plus global design gate and approved lock.

**Decided:** 23,24,27; shared output/exclusive revocation fence, current epoch/scope/lease; FI-25/29–31/45–46.

**Allowed files:** crates/storage/src/{output_fence,conformance}.rs; crates/storage/tests/query_authority.rs; fixtures/P1-03c/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test query_authority` (future acceptance; shared steps apply).

**Accept:** Revoker first zero later output; reader first only enqueued bounded page; expired pin stops output, guard drains; F09 cache/export denial; no raw path.

**Stop if:** Authority or incident persistence unavailable => suspend output. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-06a — BLS synthetic adapter

**Parent:** P1-06 · **Owner:** Data · **Product:** sourceops · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** BLS synthetic adapter; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-02, P1-03 plus global design gate and approved lock.

**Decided:** 13,15, research/04; provider union, M13 excluded, conservative release bounds, fake transport.

**Allowed files:** crates/sourceops/src/{adapter,transport,adapters/bls}.rs; crates/sourceops/tests/bls.rs; fixtures/P1-06a/.

**Test-first command(s):** `cargo test --locked -p investmentos-sourceops --test bls` (future acceptance; shared steps apply).

**Accept:** Synthetic CPI rows, M13 excluded, bad series/window/cursor reject; 429 max3 and Retry-After; zero live calls.

**Stop if:** Live permission absent => offline only, no inferred PIT. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-06b — SEC synthetic facts and filings

**Parent:** P1-06 · **Owner:** Data · **Product:** sourceops · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** SEC synthetic facts and filings; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-02, P1-03, P1-06a plus global design gate and approved lock.

**Decided:** 13,15,research/05; exact CIK/accession/context, filing acceptance is not availability.

**Allowed files:** crates/sourceops/src/adapters/sec_edgar.rs; crates/sourceops/tests/sec_edgar.rs; fixtures/P1-06b/.

**Test-first command(s):** `cargo test --locked -p investmentos-sourceops --test sec_edgar` (future acceptance; shared steps apply).

**Accept:** SEC-01 through SEC-12 and PER-01/02. Preserve each accession without inferred supersession. Unknown availability stays null. Keep units and context separate. Use fake SEC submissions for filing metadata. Zero live calls.

**Stop if:** Unsupported endpoint/context/missing evidence => gap. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-06c — Registry activation and collector import

**Parent:** P1-06 · **Owner:** Data · **Product:** sourceops · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Registry activation and collector import; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-02, P1-03, P1-06a, P1-06b plus global design gate and approved lock.

**Decided:** 13,15,SRC-003,SRC-004,COL-001; immutable JSONL/backup, exact bytes/count/root/profile; SourceOps binds and imports untrusted collector records via the EconData publication port, consumes authoritative receipts, and never assigns accepted_at/grade or writes canonical facts directly; Risk & Policy owns rights/budget authority; KAP/TEFAS live parity conditional.

**Allowed files:** crates/sourceops/src/{registry,import}.rs; crates/storage/src/source_registry.rs; crates/sourceops/tests/collector_import.rs; fixtures/P1-06c/.

**Test-first command(s):** `cargo test --locked -p investmentos-sourceops --test collector_import` (future acceptance; shared steps apply).

**Accept:** All pinned provider/collector/byte-integrity fixtures; wrong root/profile/rights/version/bytes deny; collector cannot set accepted_at/grade; offline fixture works.

**Stop if:** Unknown format/rights/parity => candidate disabled. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-06d — Metric quality and source independence

**Parent:** P1-06 · **Owner:** Data · **Product:** sourceops · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** One canonical metric-quality and provenance engine owned by EconData Core, plus SourceOps operational health. SourceOps remains the delivery coordinator; core owns the semantic modules and grade. Existing storage crate is packaging only: evidence modules are backend-independent, storage adapters own physical persistence. No new crate/service or duplicate evaluator.

**Needs:** P1-02, P1-03, P1-06c plus global design gate and approved lock.

**Decided:** 25,22,DL-I06,COL-001; exact all-pairs rational tolerance, conservative freshness bound, reviewed independent clusters. Core-owned typed assessment over published snapshots; SourceOps invokes read port and owns health, source-native origin declarations and repair coordination. No dependency cycle: P1-02b publishes structurally and semantically valid evidence, P1-06d evaluates eligibility later.

**Allowed files:** crates/storage/src/evidence/{mod,quality,provenance}.rs; crates/storage/tests/quality.rs; crates/sourceops/src/health.rs; crates/sourceops/tests/health.rs; crates/storage/src/lib.rs and crates/sourceops/src/lib.rs (exclusive shared-file claims, module registration only); fixtures/P1-06d/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test quality; cargo test --locked -p investmentos-sourceops --test health` (future acceptance; shared steps apply).

**Accept:** 70 reference cases in both orders plus native calendar/DST, required/optional source, transitive origin, unit/context/stale bound; unmet required grade => gap/abstain; V0 context only. Core assessment is the sole grade authority; SourceOps health counts and repair triggers consume typed outcomes, never duplicate or override grade; verify no storage-to-SourceOps dependency and no publication dependency on P1-06d.

**Stop if:** No approved policy/calendar/independence => no V1/V2; never average conflict. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-04a — Offline evidence CLI

**Parent:** P1-04 · **Owner:** Product · **Product:** insight-edge · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Offline evidence CLI; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-03, P1-06 plus global design gate and approved lock.

**Decided:** 03 contract book,10,23,25,27; typed ports, canonical JSON stdout, safe diagnostics stderr, no model/network.

**Allowed files:** crates/edge/src/{cli,report}.rs; crates/edge/src/bin/econdata.rs; crates/edge/tests/evidence_cli.rs; docs/cli.md; fixtures/P1-04a/.

**Test-first command(s):** `cargo test --locked -p investmentos-edge --test evidence_cli` (future acceptance; shared steps apply).

**Accept:** F01 early report100 not103; explicit cutoff/mode/snapshot/grade/gaps; missing required evidence exit5, denial exit3; canonical results same across interfaces.

**Stop if:** No recommendation/trade/private export or direct SQL/latest substitution. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-07a — Scrub and compaction maintenance

**Parent:** P1-07 · **Owner:** SRE + Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Scrub and compaction maintenance; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-03, P1-06 plus global design gate and approved lock.

**Decided:** 23,26,0006; file holds, exact parity, catalog.compacted receipt/outbox; pinned manifest retirement guard.

**Allowed files:** crates/storage/src/{scrub,compaction,maintenance}.rs; crates/storage/tests/maintenance.rs; fixtures/P1-07a/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test maintenance` (future acceptance; shared steps apply).

**Accept:** 39 reference cases represented; source/coverage/receipt invariant; old pin readable; corruption unavailable; stale CAS abort; measured scrub target.

**Stop if:** Mismatch/missing hold/rights => abort, no overwrite/rebase or fabricated coverage. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-07b — Full backup, restore and fault matrix

**Parent:** P1-07 · **Owner:** SRE + Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Full backup, restore and fault matrix; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-03, P1-06, P1-07a plus global design gate and approved lock.

**Decided:** 24 FI-01–46,26 BKP/RST; native full catalog, authenticated/encrypted backup, exact cut, current authority reconciliation; isolated power-loss test.

**Allowed files:** crates/storage/src/{backup,restore,reconcile}.rs; crates/storage/tests/{backup_restore,fault_matrix}.rs; fixtures/P1-07b/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test backup_restore; cargo test --locked -p investmentos-storage --test fault_matrix` (future acceptance; shared steps apply).

**Accept:** All FI-01–46 native outcomes; full inventory/digests/authority staged restore, observed RPO/RTO, zero skipped mandatory faults.

**Stop if:** No safe approved fault harness/key/host => block release; no ordinary disk destructive test. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-07c — Measured reference workload

**Parent:** P1-07 · **Owner:** SRE + Data · **Product:** econ-data-core · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Measured reference workload; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-03, P1-06, P1-07b plus global design gate and approved lock.

**Decided:** 26 deterministic population, CAP-01; 1m smoke/100m required/1b exploratory; measured scale gate.

**Allowed files:** benchmarks/storage/{Cargo.toml,src/main.rs,README.md}; crates/storage/tests/capacity.rs; Cargo.toml and Cargo.lock (exclusive workspace claim, add local benchmark member only; no unapproved dependency change); fixtures/P1-07c/.

**Test-first command(s):** `cargo test --locked -p investmentos-storage --test capacity; cargo run --locked --release -p investmentos-storage-bench -- --profile reference-100m --seed 20261210` (future acceptance; shared steps apply).

**Accept:** 4 cores/8GiB SSD, p95 lookup<=2s, aggregate<=10s, metadata<=100ms, combined RSS<=6GiB; correctness and actual error/resource/restore report.

**Stop if:** Insufficient authorized disk/compute or three misses after tuning => profile/scale review. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-08a — Drift containment and candidate repair

**Parent:** P1-08 · **Owner:** Data + SRE · **Product:** sourceops · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Drift containment and candidate repair; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-06, P1-07 plus global design gate and approved lock.

**Decided:** 25; isolated versioned mapping, max3 failed candidates, no change to authority/expected tests; no paid/model/browser dependency.

**Allowed files:** crates/sourceops/src/{drift,repair}.rs; crates/sourceops/tests/repair.rs; fixtures/P1-08a/.

**Test-first command(s):** `cargo test --locked -p investmentos-sourceops --test repair` (future acceptance; shared steps apply).

**Accept:** Seeded field rename/domain drift contains; isolated candidate exact golden results; failed candidate cannot publish; missing fallback gap.

**Stop if:** No lawful capture/known mapping/permission or third failure => escalate. Shared rollback, docs and reviewer/evidence requirements apply.

## P1-08b — Shadow review, promotion and rollback

**Parent:** P1-08 · **Owner:** Data + SRE · **Product:** sourceops · **Version:** 0.1.0 / product 0.1.0 · **Status:** PLANNED · **Size:** medium

**Goal / why:** Shadow review, promotion and rollback; deliver the observable acceptance below within the parent product boundary.

**Needs:** P1-06, P1-07, P1-08a plus global design gate and approved lock.

**Decided:** 25,15,27; >=20 authorized comparisons AND>=72h, independent V2 reviewer, CAS activation, epoch.

**Allowed files:** crates/sourceops/src/{shadow,promotion}.rs; crates/sourceops/tests/promotion.rs; fixtures/P1-08b/.

**Test-first command(s):** `cargo test --locked -p investmentos-sourceops --test promotion` (future acceptance; shared steps apply).

**Accept:** 19 or71h cannot promote; 20+72h and all gates/actual reviewer permit; copied origin not independent; epoch change; rollback lawful champion or disable; no real network.

**Stop if:** Absent reviewer/rights or contradictory output => stays shadow/disabled. Shared rollback, docs and reviewer/evidence requirements apply.

## P0-05 — Early lawful archive (conditional)

Owner Data + SRE; product sourceops; version 0.2.0 / product 0.2.0; PARKED. Needs P0-03, P0-04, P1-02, P1-06 plus source-specific approval. Goal: preserve lawful vintages without waiting for P6. Track [B11 stages 0–1](07-release-and-product-roadmap.md) per actual coverage. Decided: bounded one-source UTC timer/calendar, exact scoped window key, budget and rights before effect, explicit missed-window gap. Files: registries/collection-plans/fixture.json; crates/sourceops/src/early_archive.rs; crates/sourceops/tests/early_archive.rs; fixtures/P0-05/. Command: `cargo test --locked -p investmentos-sourceops --test early_archive`. Synthetic clock triggers each permitted window once, revoked/missing rights zero dispatch, no fabricated history. Stop absent permission/profile/review; remains parked. Shared protocol applies.

## Graph checks and decisions

P1-05 additionally depends on P1-01 (typed metadata before config/budget). P1-04 additionally depends on P1-06 (assessed quality before report). P1-05b precedes P1-05a; P1-03b precedes P1-03a; P1-06a precedes P1-06b because it owns the shared adapter/transport contract. P0-04 reduced harness before P1-02; full native backup/fault acceptance P1-07b avoids cycle. Python stdlib planning scripts are developer-only, not Rust runtime dependency. No new product/repo, mandatory provider or alternate engine. Expanded graph includes parent completion edges: 90 unique IDs, 28 subcards, 0 missing edges/cycles/version violations, 0 READY. Other phase decomposition remains D-PLAN-03 backlog. Actual planning tool contract separate; no application code.

