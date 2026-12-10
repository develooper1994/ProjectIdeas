# SR-P1 — Bounded author self-review

Date: 2026-12-10. Reviewer: design author only. Scope: DL-I01–10, ST-C01–10, P0 prerequisites and P1 contracts. Not independent approval, production readiness or an implementation test run. Earlier documented findings and actual synthetic evidence retained. The following is the finite review record, not an instruction to repeat unchanged work.

| Finding | Severity | Defect and resolution | Evidence |
|---|---|---|---|
| SR1-01 | High | Legacy quality could permit an unvalidated actionable recommendation or override conflicting sources by trust score. Require intended-use grade, abstention and all-pairs comparison, V2 for actionable evidence; V0 context only. | DataLayer.md and Core.md reconciled; specification 25, quality reference 27/27 recorded; read-back checks 1,4,5. |
| SR1-02 | High | Legacy raw archival default indefinite and FRED examples could conflict with source permissions. Explicit current operation rights, bounded lawful retention, no assumed FRED/ALFRED activation; live source gate separate. | DataLayer.md, P0/P1 phase cards, SRC-001/002; read-back checks 2,5. |
| SR1-03 | High | fetched_at as knowledge time could leak public or unaccepted history. Separate trusted receipt/acceptance and independently evidenced latest public availability. | DataLayer.md, specification 10, H01 and wire PIT fixtures; read-back check 3. |
| SR1-04 | High | Old CAS retry wording allowed silent rebase, empty receipt and checkpoint rules unclear. Exact scoped idempotency, explicit replan/new logical key, verified empty receipt with proof and no fake manifest; no coverage holes. | Specifications 09/10/14/22, prior integrated group/publication/coverage evidence; checks 7,8. |
| SR1-05 | High | Active pin protected file deletion but did not block normal manifest retirement. Keep pinned manifest available through active guard drain; corruption/revocation separately fail closed. | Migration 0006 final DDL; maintenance integration 39/39 rerun this turn; specification 26. |
| SR1-06 | High | Old generic budget language capped charge at reservation and generic transaction sketch exposed adapter authority. Preserve measured overrun and late usage, typed atomic ports, model zero direct authority. | Specifications 00/10/11/12/18/19–21, P0 cards; read-back checks 9,11; prior reference accounting checks in ledger. |
| SR1-07 | High | Old cursor and SnapshotSet sketches omitted generation and current epoch/authority binding. Exact manifest generation and scoped pin/cursor policy; current rights rechecked at output, no latest substitution. | Specifications 09/14/23 and 01, digest/cursor reference 27/27 recorded; checks 6,10. |
| SR1-08 | High | P1-05 lacked closed typed config registry and durable activation. Freeze 24 keys, operator ceiling/task narrowing, actual authority intersections, no implicit alternative backend, atomic root/outbox/epoch. | Specification 27; migration 0007; actual 15/15 reduced activation checks and 34/34 exact seven-prefix checks, 55 tables; checks 12–14. |
| SR1-09 | High | Root and empty same-scope task could alias under initial config body. Explicit kind and base_root_hash in canonical identity. | Final config resolver 28/28 and integrated 34/34 (same-scope regression); exact read-back blobs 8be1985c48dd0c6bb940685ac4e2072c013aab40 and 86e1672d0d1981e8860fc61678a7bea3ee5a2732. |

## Invariant review disposition

DL-I01/ST-C07: file/directory durability and commit before ack, FI-01–46 protocol, reduced process-death reference plus full-schema transaction rollback. Native power-loss acceptance unexecuted.

DL-I02/ST-C01–03: atomic manifest/receipt/outbox/coverage and fenced replay, budget effects settled separately; maintenance does not fabricate ingest or advance source watermark.

DL-I03/ST-C04/ST-C08: immutable digest and seal verification, explicit unavailable/recovery, retention holds, pin retirement and backup/scrub/restore protocols. Actual native file/Parquet and disaster drills pending.

DL-I04/ST-C09: canonical decimals, UTC micros, cutoff before revision selection, explicit unknown, conflict and missing. Current wire fixtures and exact physical layout; native Arrow/Parquet roundtrip and full canonicalization pending.

DL-I05/ST-C05: exact SnapshotSet, one atomic group publication, no mixed generation or substitution; lease/read guard and GC distinct from authorization.

DL-I06: immutable metric policy, all-pairs tolerance, independent roots or specific reviewed authority exception, conservative freshness upper bound; no grade override by LLM or operational trust score.

DL-I07: explicit stale context only; optional source outage and denied live source do not prevent offline boot; no inferred completion or automatic fallback.

DL-I08: compaction maintains canonical logical digest, original receipts and source history. Backup cut and migration lineage exact; approved deletion overrides ordinary retention.

DL-I09/ST-C10: finite queues/deadlines/pages/budgets, disk headroom, scrub and measured scale trigger; 100m workload target not measured. No speculative alternate engine or universal ORM.

DL-I10/ST-C06: current scope/rights and config binding on admission, dispatch, access and bounded output. Source and config epoch invalidates old eligibility; historical pin/hash is not authorization. Real authority/key provider, native concurrency and source activation separately gated.

## Actual regression read-back

14/14 targeted current-main text/manifest assertions executed through GitHub connector after corrections: quality abstention, bounded raw retention, PIT split, actionable V2, offline gate, snapshot generation, no silent rebase, verified empty, overrun preservation, complete cursor binding, zero model authority, config backend enum, distinct config identity, seven-prefix manifest. These are document consistency checks, not code coverage. Exact seven-prefix integration test uses eleven pinned SQL blobs; 34/34 actual checks. Final config schema validated with Draft 2020-12 and exact schema/registry Git blobs; 28/28 actual tests. Reduced SQL 15/15. Re-run of previous 39/39 is regression, not new distinct evidence.

Reference manifest commit d9423c27c475eed16a6e9d88a2ab6eddb69ce1f4; final config specification a73d2ae49f15b0f3e99a0941d152130c69543e35. Reconciled current docs: DataLayer.md a4f7b06872c2f6d1cafb4567ef9b7db73fb772de, Core.md c670c8c87256f48371216478725547602ab1cde8, S00 3bd1d49c81a36eeaa0bcf4ca51ccdfe0fb909ac6, STOR-001 7d5229ed5b6b6c7f3329b2e1c034dda011d30dc5, P1 Cards fd5bdd6e3c20107b983f01b91ac0086af11de7d8, H01–H10 9bce23b5820a73aef3a91c241b985b49c415e3c5, metadata ports 69c76d72964f89217fe0b99cc7c8f02643233e90, S01 5eb091155c931f9c8dbc7fa6da5981d88803ad41.

## Closure boundary

All nine recorded concrete findings have an author-level correction and bounded reference/document evidence. No known unresolved design choice in these findings; native and real implementation tests explicitly unexecuted. SR-P1 author review may close; exact P0/P1 implementation leaves and planning/readiness tooling contract remain D-PLAN-03. D0-A blocked in this environment: no cargo/rustc, no pyarrow/DuckDB, GitHub DNS unavailable (getent exit 2); connector access and locally cached exact DDL worked. Reference SQLite 3.46.1 is below required native profile. Independent review not available or claimed. P1-D remains blocked, no application code or P2. Reopen this review only for a specific contradictory finding or failed check.
