# P0/P1 design checkpoint — 2026-12-08

**2026-12-13 update.** [P0-D and P1-D approved for design](20-design-acceptance.md). Earlier status statements below describe their original checkpoints. Application work remains blocked.

Status: design progress only. P0-D and P1-D remain BLOCKED pending independent review and remaining evidence. No application code or live ingestion. No independent agent execution; author reviewed from Architect/Data/Security/SRE/Quant roles.

## Artifacts and actual checks
| Artifact | Evidence |
|---|---|
| [P0 capability schema](../contracts/v1/p0.schema.json) | 10 named definitions, exact resource/principal/task/scope binding, bounded interoperable counters |
| [P1 data schema](../contracts/v1/p1.schema.json) | 20 named definitions, 75 local references checked for targets, no remote fetch |
| [P0 capability vectors](../fixtures/design/p0-capability.json) | 10 independent allow/deny cases matched reference evaluator; 3 concurrency/settlement cases specified but not executed |
| [P1 PIT vectors](../fixtures/design/p1-pit.json) | 8 local/public as-of cases matched reference evaluator; 3 rows with computed canonical ASCII fixture hashes, 2 source-specific rights records |
| [Handoff](../specifications/09-P0-P1-implementation-handoff.md) | H01–H10 exact time/decimal/version/ID/SQLite/rights/retry/manifest/cursor rules and seven implementation subcards |
| [Metadata/ports](../specifications/10-P1-metadata-and-ports.md) | 16 table layouts, indexes/constraints, port signatures and semantic validation order |
| [Dependency research](../research/03-dependency-security.md) | candidate version selection, linked SQLite minimum and native-engine acceptance |
| [BLS profile](../research/04-bls-source-profile.md) | v1 endpoint/series/limits/mapping/rights and synthetic parser test design |

Read-back check of GitHub JSON artifacts: 41/41 custom structural or semantic checks passed (required/extra keys, refs, enums, patterns, basic timestamp/number constraints, conditional observed/estimated value, 4 malformed structural inputs, reversed interval and rights association). 8/8 PIT oracle cases; 10/10 capability oracle cases. SHA-256 reference implementation checked against the standard abc digest before producing synthetic ASCII row hashes. These are limited planning checks, not full JSON Schema validator certification, independent review, Rust implementation tests, SQLite compatibility or security tests. Concurrency, durable storage, network failures, native version and all production acceptance cases remain unexecuted.

## Decisions and precedence
DEP-001/002 and H01–H10 refine B01–B12, Contract Book and S00/S01. In particular exact wire version 1.0.0 and unknown-key rejection, current source-operation rights, same-file transactional outbox and no multi-database WAL atomicity assumption. No FRED/ALFRED ingestion. BLS is first macro adapter candidate, not approved live source.

## Next design work (ordered)
| ID | Gate | Required deliverable | Status |
|---|---|---|---|
| D0-A | P0-D | isolated dependency pilot, exact direct/transitive lock, native SQLite/DuckDB versions, SBOM/license/advisory reports and offline clean build; do not implement features | BLOCKED (not executed) |
| D0-B | P0-D | complete privilege matrix, budget reservation state and concurrency protocol, authentication/key storage design; independent security review | PARTIAL |
| D0-C | P0-D | review current BLS/SEC/Treasury rights and data-specific terms; approve operations, fixture licenses, source version and limits | PARTIAL, live collection disabled |
| D1-A | P1-D | full schema validation using approved Draft 2020-12 validator; add QueryPage, receipt, instrument/action/unit, provider-specific params, versioned registry schemas; reconcile common primitives | PARTIAL |
| D1-B | P1-D | exact migration SQL and constraints; migration fresh/upgrade, WAL version, backup/restore and separate outbox tests with approved engine | PARTIAL, table layout defined |
| D1-C | P1-D | Arrow schema and row/manifest canonical hashing reference; complete fault, idempotency, stale/conflict, cursor, revoke and compaction fixtures; benchmark protocol | PARTIAL |
| D2-A | P2-D | runtime, evidence, thesis and deterministic financial-math schema and golden fixtures | PLANNED |
| D3-A–D7-A | P3-D–P7-D | remaining phase-specific schemas, detailed handoff and fixtures, review evidence | PLANNED |

D0/D1 design activities refine existing 62-card graph, not new implementation roots. Only independent reviewers may transition implementation to READY. Global core-design gate remains in force, no application coding yet. Document checkpoint and commit promptly.

## Unresolved constraints
Exact dependency lock and native binaries unavailable in this planning session; no license/security sign-off, no qualified legal review, no full standard validator run, no actual independent agent review. The schema bundles contain selected P0/P1 contract types, not complete domain schemas. Reopen proposed design choices only on compatibility, performance, legal or security evidence. Do not call these phases closed.
