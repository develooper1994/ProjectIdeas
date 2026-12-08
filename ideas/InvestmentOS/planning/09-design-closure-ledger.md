# Current design task ledger

As of 2026-12-08. This is the live design-work queue, not a second implementation card register. Parent P0-D through P7-D and all implementation readiness statuses remain governed by card-register.json. A DONE below means the named finite design subtask met its own acceptance, not that an independent reviewer, runtime, release or enclosing gate passed. No application code is authorized.

## Work discipline
Read this ledger and current GitHub head first. Take the first unblocked task whose design prerequisites are DONE, or a disjoint task when an earlier one is blocked. Verify acceptance once; commit artifacts and DONE evidence; move on. Never repeat a DONE task simply to improve prose or generate a similar artifact. Reopen only on a specific new failed check, contradiction, changed dependency/security/legal evidence or owner scope change; record affected IDs and evidence. BLOCKED requires an exact missing input and an unblock condition, not another recurring status report. Independent reviews are separate tasks; no author may self-certify them. Coordinate claims and SHA before writes. Preserve completed work and use existing artifacts.

Layer exit requires a finite self-review, recorded findings, fixes and regression evidence. Self-review is separate from independent acceptance; the P0-B sublayer review does not close P0-D.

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

| D0-B2b | P0-D | Exact eight-table SQL prototype and hierarchy late/fence/expiry/depth reference vectors | [SQL](../specifications/sql/p0-budget-schema.sql) commit 25990c0d8ed396a1e69df4ba7f443659a4207433, blob a3e51dd9727a49601d5686fe87eec3759ad1b1fb matched locally executed bytes; SQLite 3.46.1: 18 negative constraint checks, integrity_check ok, foreign_key_check empty. [Vectors](../fixtures/design/p0-late-fence-expiry.json) commit 8271432d6ed43eb99868a4b19f28df2a7383dc04: 15/15 abstract reference cases matched. Cross-row transaction checks (five dimensions, receipt/state consistency, matching actual, legal transition, aggregate charge, outbox), actual simultaneous writer/crash, approved native SQLite >=3.53.4 and key-provider tests not established. Production migration remains D1-B; independent acceptance remains D-REV-01. |
| D0-B2 | P0-D | Author-side privilege, hierarchy, exact schema prototype and port contract completed by D0-B2a/b | See those two closed subtasks. Author design closure only; D1-B integrates the tested schema, validates cross-row transactional invariants and migration/native-engine acceptance; D-REV-01 independent security review remains blocked. |

| SR-P0-B | P0-D | Bounded author self-review of completed authorization/budget sublayer: four concrete contract defects corrected, 19/19 reference regression cases matched | [corrected contract](../specifications/12-P0-privilege-and-hierarchy.md), commit 327bb6a75c69b3a9b85fd5fcd0fc9ae547520f0b; [regression vectors](../fixtures/design/p0-self-review.json), commit 3cebb9956ab330440bd38d9d82bd0a8195c1d909. D1-B must incorporate descriptor binding and clock/ancestry transactional checks into migration; no independent/security implementation acceptance claimed. |

| D0-C1 | P0-D | SEC EDGAR candidate adapter profile, exact endpoint/mapping/availability policy and ten synthetic reference checks | [profile](../research/05-sec-edgar-profile.md), commit 2e2da548af4f18d851c25dc3a34c8714962c0057; [vectors](../fixtures/design/sec-edgar-design.json), commit bd37635b17f7ac2919b8020313dbc9de996c3446; 10/10 reference checks, no live API or parser acceptance. |
| D0-C2 | P0-D | Twelve-operation documentary matrix for candidate sources; candidate evidence separated from runtime permission; 6/6 rights intersection cases | [screening](../research/source-operation-screening.json), commit dc0d64271640bca61aa89d9bde91467e639114d5. No runtime ALLOW or legal approval. BLS prior profile reused, not rewritten. |

| D0-C | P0-D | Source rights mechanism, candidate profiles and free-first activation policy complete; no blanket external legal sign-off required for offline design | D0-C1/C2 and [SRC-002](../research/06-free-first-source-activation.md), commit 28f36671d69dd8ff48a053d167ea7499220e6ac3. Owner clarified scope; actual source permissions remain conditional, engineering independent review unchanged. |

## Remaining queue
| ID | Gate | Needs (design artifacts, not implementation completion) | Status | Next deliverable / unblock condition |
|---|---|---|---|---|
| D0-A | P0-D | D-BASE-01 | BLOCKED | Isolated actual native dependency compatibility run, pinned lock/SBOM/advisories; requires toolchain and package access. Do not repeat candidate-version research absent new evidence. |
| D0-C-LIVE | Source activation (conditional) | D0-C | PARKED | Per dataset/operation: documentary permission evidence and accountable review, provider/qualified review only if needed, actual acquisition validation before enabling. Unknown operations disabled. Not a global design predecessor. |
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

Current next task: D1-A1 (missing wire contracts and standard schema validation), D1-B (migration), or D2-A (runtime and research) as dependencies allow. D0-C design DONE under SRC-002; D0-C-LIVE is per-source conditional activation, not a core design blocker. Do not repeat completed profiles or screening without new evidence. D0-B2 and SR-P0-B are author-side DONE; D1-B incorporates the self-review corrections. Continue the unaffected design queue, then perform the finite layer exit self-review; independent acceptance remains separate.
