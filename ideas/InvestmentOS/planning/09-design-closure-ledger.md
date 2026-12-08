# Current design task ledger

As of 2026-12-08. This is the live design-work queue, not a second implementation card register. Parent P0-D through P7-D and all implementation readiness statuses remain governed by card-register.json. A DONE below means the named finite design subtask met its own acceptance, not that an independent reviewer, runtime, release or enclosing gate passed. No application code is authorized.

## Work discipline
Read this ledger and current GitHub head first. Take the first unblocked task whose design prerequisites are DONE, or a disjoint task when an earlier one is blocked. Verify acceptance once; commit artifacts and DONE evidence; move on. Never repeat a DONE task simply to improve prose or generate a similar artifact. Reopen only on a specific new failed check, contradiction, changed dependency/security/legal evidence or owner scope change; record affected IDs and evidence. BLOCKED requires an exact missing input and an unblock condition, not another recurring status report. Independent reviews are separate tasks; no author may self-certify them. Coordinate claims and SHA before writes. Preserve completed work and use existing artifacts.

## Closed subtasks — do not repeat
| ID | Gate | Acceptance satisfied | Evidence / scope |
|---|---|---|---|
| D-BASE-01 | P0-D | Initial architecture conflict reconciliation and storage planes documented with migration triggers | [baseline](00-baseline.md), [storage](01-storage.md); proposal authored, external compatibility review separate |
| D-PLAN-01 | All | Initial card IDs, product/release mapping and DAG checked | [register](card-register.json), [roadmap](07-release-and-product-roadmap.md); 69 initial cards, existing recorded structural checks; later changes check delta, not redo baseline |
| D-PLAN-02 | All | ConfigForge reference examined and adapted process documented | [operating model](08-configforge-planning-model.md), [AGENTS](../AGENTS.md); planning tool implementations not claimed |
| D0-B0 | P0-D | Initial capability wire schema and ten sequential allow/deny reference vectors created and matched | [checkpoint](06-P0-P1-design-checkpoint.md), [schema](../contracts/v1/p0.schema.json), [fixture](../fixtures/design/p0-capability.json); actual concurrency/security independent review excluded |
| D1-A0 | P1-D | Initial observation/PIT contract and eight reference outcomes checked, synthetic hashes and rights association recorded | [checkpoint](06-P0-P1-design-checkpoint.md), [schema](../contracts/v1/p1.schema.json), [fixture](../fixtures/design/p1-pit.json); full validator and remaining types excluded |
| D0-B1 | P0-D | Single-grant reservation accounting, dispatch, settlement, release, expiry, overrun, replay rules specified; 13 sequential reference cases checked against expected results | [contract](../specifications/11-P0-budget-reservation.md), [vectors](../fixtures/design/budget-reservation-v1.json); contract commit 8b549dc931d472c064a227b00dd8ba7fe54381e4; fixture commit 6419f8d70a00b4d33377bec7e6ca22d07e09a2c5. Author-run reference logic, not production SQLite or independent acceptance. |

| D0-B2a | P0-D | Role ceiling, operation rights, local identity/key design, exact internal record layout and port signatures; 18/18 role and 5/5 scalar hierarchy reference cases matched | [contract](../specifications/12-P0-privilege-and-hierarchy.md), [vectors](../fixtures/design/p0-privilege-hierarchy.json); commits 3a6c17b9278060ff306e9d417a0eca9ff9b4d1ad and cc503c3899ed75a71863fc3fbdf818a0fd819aaf. Author design only; concurrency, native SQLite, key provider and independent review not claimed. |

## Remaining queue
| ID | Gate | Needs (design artifacts, not implementation completion) | Status | Next deliverable / unblock condition |
|---|---|---|---|---|
| D0-A | P0-D | D-BASE-01 | BLOCKED | Isolated actual native dependency compatibility run, pinned lock/SBOM/advisories; requires toolchain and package access. Do not repeat candidate-version research absent new evidence. |
| D0-B2 | P0-D | D0-B0,D0-B1,D0-B2a,D0-B2b | OPEN | Aggregate: record completion of exact migration and remaining hierarchy/fence/expiry vectors; independent review remains D-REV-01. |
| D0-B2b | P0-D | D0-B2a | OPEN | Executable design-only SQL schema prototype and reference vectors for late propagation, fence and expiry; verify constraints on available engine, retain approved-native-engine and implementation tests separately. |
| D0-C | P0-D | D-BASE-01 | OPEN | Source operation rights matrix and SEC adapter profile; BLS profile already exists, do not rewrite it; live rights approval remains separate. |
| D1-A1 | P1-D | D1-A0 | OPEN | Add missing QueryPage/receipts/instrument/action/unit schemas and actual standard validation; reconcile common primitives. |
| D1-B | P1-D | D1-A0,D0-B2 | OPEN | Exact SQL migration spec and isolated validation; use existing table layout, not new competing design. |
| D1-C | P1-D | D1-A1 | OPEN | Arrow/Parquet physical schema and fault/cursor/revoke/compaction fixtures. |
| D2-A | P2-D | D0-B0,D1-A0 | OPEN | Runtime/job/evidence/thesis/math schemas, state transitions and exact known-answer vectors; split into finite subtasks. |
| D3-A | P3-D | D1-A0,D2-A | OPEN | Event/graph/metric/domain contracts and fixture coverage. |
| D4-A | P4-D | D1-A0,D2-A | OPEN | Forecast/strategy/split/backtest contracts and sealed-evaluation protocol; parallel with D3-A where disjoint. |
| D5-A | P5-D | D1-A0,D2-A | OPEN | Accounting, lot/settlement, IPS and risk schema, golden fixtures; do not wait for actual P4 implementation. |
| D6-A | P6-D | D2-A,D5-A | OPEN | API/MCP scope and alert/operations design, exact wire contracts and runbook tests. |
| D7-A | P7-D | D2-A,D4-A | OPEN | Governance/sandbox/rollback contract and failure vectors. |
| D-PLAN-03 | All | D-PLAN-01,D-PLAN-02 | OPEN | Planning-tool contracts and acceptance fixtures, decision index, leaf-card decomposition in canonical register, exact release assignments; progressive disjoint work allowed. |
| D-REV-01 | P0-D–P7-D | D0-A,D0-B2,D0-C,D1-A1,D1-B,D1-C,D2-A,D3-A,D4-A,D5-A,D6-A,D7-A,D-PLAN-03 | BLOCKED | Actual independent cold reviewers and all required evidence; record reviewer IDs/results by gate. |
| D-RD | RD-D | D-BASE-01 | PARKED | Nonblocking extension; predesign and activation condition retained. |
| D-EXT | EXT-D | D-BASE-01 | PARKED | Nonblocking extension; legal/security approval and demand required. |

Current next task: D0-B2b or disjoint D0-C/D1-A1/D2-A. No need to revisit D0-B1 unless concrete evidence contradicts it. The native dependency blocker does not block independent design artifacts. Keep working down the queue, split only when useful, and update status in this file with exact acceptance/evidence in the same checkpoint as closure. Completion of all core design work and independent gates triggers final readiness report and automation pause, never application coding.
