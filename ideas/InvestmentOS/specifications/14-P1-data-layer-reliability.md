# Data Layer reliability contract — DL-001

Design revision 1.0.0, P1-D mandatory review input, target InvestmentOS 0.1.0. Owner clarification: Data Collection is only one subsystem; the entire Data Layer must be rock solid. This is a focused reliability refinement, not a replacement for DataLayer.md, S01, H01–H10, SRC-001/002/003 or storage architecture. No application code, runtime guarantee or measured service level is claimed.

## Logical subsystems and ownership

| Subsystem | Owner / parent cards | Authority and boundary |
|---|---|---|
| Collection / SourceOps | P1-06, P1-08 | Acquisition, source adapter, bounded transport, checkpoint and health; no canonical dataset writes outside storage port. Rust-first independent collectors optional. |
| Processing / normalization | P1-01, P1-02 | Lossless typed canonicalization, units, identity, time, revisions; deterministic from permitted input and pinned parser/config. No LLM-generated values. |
| Quality and reconciliation | P1-06, P1-03 | Structural/domain checks, coverage, conflicts, origin deduplication, explicit abstention. No auto correction of unexplained values. |
| Durable storage / EconData Core | P1-02, P1-07 | SQLite control plane + immutable Parquet/CAS data, atomic manifests, recovery, backups and migration. |
| Catalog, governance, lineage | P0-03, P1-01, P1-05 | Registry and immutable schema/rights revisions, source provenance, identity, authorized scope and policy. |
| Access and replay | P1-03, P1-04 | Pinned PIT query, coherent cross-dataset evidence, typed outputs and exports; no direct provider access by upper layers. |
| Crosscutting operations | P0-04, P1-07, P6-03 | Integrity audit, recovery, observability, resource limits, degradation and test evidence. |

These are modules/ports, not seven mandatory services or repositories. Data Layer supplies evidence to Research/Quant/Portfolio/AI; cannot depend on those consumers. EconData Core + SourceOps are existing product boundaries, not duplicate projects. Local offline baseline retained; paid data, ConfigForge, distributed storage and LLM optional.

## Non-negotiable invariants

DL-I01: No acknowledged logical publication disappears after a process crash or power loss within a functioning durable local storage stack; use file/directory fsync and SQLite FULL, atomic catalog transaction, ack only after successful durable commit. Hardware/controller/filesystem failures can still destroy data; separate backup RPO 24h/RTO 4h proposed for disaster, not zero-loss disaster guarantee. No claim of durability if fsync/commit fails.

DL-I02: At-least-once acquisition with exactly-once logical publication per idempotency key + request digest + scope; same request returns original receipt, divergent request conflicts. No claim of exactly-once network transport. Lost ack replays receipt, never re-fetches automatically. Transport resume cursor may advance only for fully staged validated pages under the source profile; completeness watermark advances only on positive complete-window proof committed atomically with receipt/outbox (specification 22). Partial batches retain explicit holes; do not advance a completeness watermark past an unaccounted hole.

DL-I03: No silent corruption. Hash original permitted raw bytes and each published file; validate row and manifest logical digests, immutable references, schema and row counts. Verify manifest and file digest before first scan in a process and after any observed file metadata change; periodic full scrub (initial daily bounded rotating coverage, full corpus within configured 7 days target). File must reside in service-controlled immutable path. On checksum/IO mismatch, mark snapshot unavailable, quarantine affected reference, stop affected query/export and derived artifact promotion; alert with safe evidence. Do not fall back to latest or invent replacement. Verified restore or authorized reconstruction creates an explicit recovery record; preserve lawful provenance. Pin and file GC must not race.

DL-I04: No future leakage, unit/currency guessing, missing-as-zero, implicit source merge, ticker identity collision, last-write-wins or unaudited corrections. Apply time/rights filters before revision selection. Persist uncertainty, conflict, gaps and source roots. Evidence is as-of plus actual snapshot, not wall-clock query time.

DL-I05: Cross-dataset consistency. Introduce immutable SnapshotSet descriptor {schema_version,id, generation_vector:[{dataset_id,manifest_id,generation,manifest_hash,logical_digest}], created_at, scope, content_hash}. Sort vector by dataset_id, unique keys. Capture all current manifest pointers in a single metadata read transaction and persist pins for the exact selected immutable manifests before releasing the catalog read/write coordination fence (writer transaction may perform capture and pin atomically). A multi-dataset publication needed for a declared consistency group stages and validates all files then atomically CAS-updates all expected pointers + outbox + receipt in one metadata transaction; any missing file or stale expected generation rejects entire group. Independent source updates may still have different ages: SnapshotSet is a consistent catalog cut, not a claim that economic timestamps or provider refreshes are synchronous. Each consumer run pins exact set, cutoff, knowledge mode, rights version and query/transform versions. No implicit substitution of a newer dataset. For one dataset use same semantics with singleton set. Rights checked at access, not frozen by pins. D1-C freezes schema/port and GC races; tests require old-or-new vector, never half-published group.

DL-I06: Quality gate harmonization (resolves old P1-06 wording conflict). V0 = structural/context-only, V1 = domain validated, V2 = decision-grade eligible under explicit metric policy. Rights denied before reading/processing. Structural failure -> quarantine if retention allowed, otherwise safe diagnostic only. V0 may show labelled stale/conflicting evidence as context; not numerical input for decisions. V1 requires source identity, time, unit, domain invariants, freshness and no unresolved material conflict. V2 requires V1 plus corroboration by >=2 independent origin clusters or an explicitly reviewed metric-specific authoritative-single-source exception (e.g. uniquely published official statistic); exception never overrides rights, freshness, integrity or PIT. Different wrappers of one publisher count once. No invented consensus, no universal fixed percentage threshold. Metric policy defines comparison unit, period, time, tolerance, freshness and permitted authoritative exception. If policy missing or required gate fails, return ABSTAIN or explicit gap, not a confident number. Grade is eligibility per purpose/snapshot, not truth guarantee. DataLayer.md V0/V1/V2 definitions are refined here; quality_flags retain diagnostic details separately.

DL-I07: Availability and degradation. Failed source does not crash or corrupt unrelated sources. Return last verified eligible snapshot only when caller explicitly requested it or accepted a documented stale-context mode, with actual age and gap; never masquerade as current. Optional source absence cannot block offline boot. No unauthorized fallback, no fabricated data.

DL-I08: Reproducibility. Canonical logical records and dataset digest must round-trip across backend/import/export, compaction and migrations; physical bytes may differ across compression versions. Replay exact parser/config/snapshot offline where permitted. Corrections are append-only revisions with cause, actor and evidence, not silent overwrite. Approved deletion overrides immutable retention and leaves only lawful tombstone.

DL-I09: Resource bound. Bounded memory/queues/files/pages/retries, backpressure before disk exhaustion. No full unbounded materialization, no indefinite retries. Keep existing 4-core/8GiB, 100m-row targets in storage plan (not measured). Prioritize correctness and integrity over premature scale or microservices.

DL-I10: Consumer isolation. Every output includes lineage, scope, quality, coverage, cutoff, snapshot and revision references; no direct database joins around the authorized access port. A derived artifact depends on source rights and all input versions; revocation invalidates eligible downstream use even if cache or snapshot pinned.

## Finite design work and release acceptance

| Design subtask | Existing implementation parent | Acceptance to specify/verify |
|---|---|---|
| D1-A1b2 | P1-01/P1-06 | Complete registry/export and validated schemas; exact unit/identity/lineage and source contract; preserve existing provider vectors. |
| D1-B | P1-02/P1-05 | Exact migration and constraints, atomic publication/outbox/receipt, source watermark, rights and pin races; isolated SQL verification; approved native engine acceptance separate. |
| D1-C1 | P1-02/P1-03 | Arrow/Parquet and SnapshotSet wire/port, canonical hash, manifest/cursor/pin/GC contracts. |
| D1-C2 | P1-02/P1-03/P1-07 | Fault-injection matrix at every durable step; crash before/after commit, lost ack, duplicate, disk-full, truncated file, checksum, corrupted manifest, failed backup/restore, expired pin and revocation during query. Specify exact old/new output and zero partial publication. |
| D1-C3 | P1-06/P1-08 | Metric-quality and coverage policy, source freshness/partial windows, independent roots and exception policy, drift/repair promotion and rollback. |
| D1-C4 | P1-07/P0-04 | Backup consistency/restore drill, scrub, compaction/migration equivalence and load/stress protocol with exact pass criteria and hardware assumptions. |
| SR-P1 | P1-D | Bounded self-critique of complete Data Layer design, fix concrete defects, regression and cold independent review handoff. |

Production acceptance requires real executable tests (not only reference vectors): property-based invariants over revisions/idempotency, deterministic differential comparison of PIT queries to a simple oracle, fault injection/process kill at publication boundaries, WAL concurrency/checkpoint and recovery using approved engine, parser fuzzing of untrusted bounded inputs, corrupt-file tests, backup restore into clean directory, 100m reference workload and migration parity where applicable. For initial release zero known critical/high-severity integrity, security or temporal defects; all mandatory correctness vectors and recovery tests pass; no waived or silently skipped test. Failure blocks affected release claim, not unrelated design. Independent review remains required. Actual native compatibility, throughput, crash durability and disaster recovery not verified by this design.

## Reference evidence

Fixture ../fixtures/design/data-layer-invariants.json: 12 abstract quality gating cases and 5 atomic snapshot visibility cases matched an author-run reference evaluator. These are contract-level examples, not runtime tests or independent certification. The snapshot cases abstract a single atomic commit; they cannot prove SQLite/filesystem crash safety. Remaining exact schema and recovery details belong to D1-C1–C4. Do not reopen completed earlier work except specific inconsistencies above. No application implementation authorized.
