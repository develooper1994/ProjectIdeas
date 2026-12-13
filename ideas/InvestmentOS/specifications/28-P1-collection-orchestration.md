# COL-001 — Data collection architecture and orchestration boundary

[← Önceki](28a-P1-collection-diagrams.md) · [Tasarım rehberi](../TASARIM.md) · [Sonraki →](29-P1-cpi-journey.md)

Date: 2026-12-12. Target: existing P1 Evidence Core (0.1.0), SourceOps/EconData Core and conditional later expansion. Status: owner-requested bounded design refinement; author-side planning, independent review and native compatibility still blocked. No application implementation, live provider calls, subscription, new service or gate. This is an additive architecture decision and reconciliation input, not a replacement wire schema, new scheduler product or parallel implementation register.

## 1. Existing design assessment

The project already has detailed P0/P1 contracts: typed provider requests, immutable registry and export, exact receipts/coverage, rights/budget transactions, snapshot/recovery, metric quality and bounded repair. Existing author design closure must not be repeated. The catalog has 349 research records and 367 access profiles, of which 31 sources have documentary programmatic access; none is thereby activated. Current P1 v1 allows only observation, instrument, corporate_action and filing_metadata, with exact provider kinds in contract 13. The large catalog is an expansion queue, not 349 required adapters or schemas. Current owner delta (SRC-004 and research/15) requires precise ownership and a collection coordination design before P1 acceptance.

| Finding | Existing evidence | Resolution / impact |
|---|---|---|
| COL-F01: SourceOps described as owning publication in provider contract 13; SRC-004 says EconData owns canonical publication. | 13, 15, 22, SRC-004 | SourceOps requests publication and consumes receipts; EconData validates semantic publication, storage performs atomic physical transaction. No direct canonical write from connector/SourceOps outside typed command. |
| COL-F02: Existing P1-06d delivery card and proposed file paths are SourceOps, while canonical quality is EconData responsibility. | 25, product decomposition, responsibility architecture, leaf P1-06d | Delivery owner unchanged until reconciled. Distinguish provider operational health and source candidate validation (SourceOps) from canonical MetricQualityPolicy/QualityAssessment (EconData); SourceOps may invoke shared pure rules via typed ports, not own accepted facts. Before READY, reviewer resolves exact package/file ownership and updates only affected briefs/pins if necessary. |
| COL-F03: Discovery profile unions could be mistaken for approved data paths. | research/15, 15 | Candidate metadata is non-authoritative. Match profile predicates jointly and exact dataset binding, current rights, purpose, version and scope independently. |
| COL-F04: On-demand, backfill, trigger and self-healing responsibilities need coordination without P2/P6 scheduler duplication. | P0-05 parked, P1-06/08, P6-01, 22, 25 | P1 synchronous/request-driven bounded collection; use existing ingest state, leases and receipts. Generic scheduler/runtime later; P0-05 only conditional authorized archive. No always-on crawler or new durable job schema now. |
| COL-F05: Public data, transient processing and storage permission differ. | 15, SRC-001/002/004, 22 | Standalone authorized stream can avoid DB; managed P1 published evidence needs permitted normalized persistence. If only transient access allowed, do not invent a durable receipt/manifest containing restricted payload; return gap for persistent evidence request. Optional managed non-persistent evidence interface requires future explicit rights and schema review. |

## 2. Components and dependency direction

| Component | Owns | Interface / output | Must not own |
|---|---|---|---|
| Candidate Catalog (SourceOps discovery projection) | Tags, source/dataset candidates, access profiles, documentary evidence, ranks, metadata freshness | Search/filter/explain candidate; research only | Effective permission, active registry mutation from public docs |
| Runtime Source Registry (SourceOps) | Versioned source, dataset binding, root origin, profile hash, active generation and approved rights reference | Existing resolve/register_candidate/activate_dataset/suspend_dataset (15) | Policy permission grants, canonical observations |
| Acquisition Coordinator (SourceOps) | Exact dataset selection, bounded request planning, per-source work, resume/coverage request, alternative candidate selection, status | Existing IngestRequest/FetchPlan and IngestReceipt; read canonical coverage through port | Generic scheduler, database, finance math, direct canonical publication |
| Capability/Quota Authority (Risk & Policy) | Current authorization, per-operation rights, shared budget reservations, lease/fence, config epoch | Existing P0/P1 authority ports and effective min limits | Provider-specific parsing or facts |
| Fetch-only Connector (standalone library/CLI or internal adapter) | Source request serialization, bounded I/O, pagination, lossless decode, source-local keys, observed metadata | Native response / untrusted collector stream and safe diagnostic | Durable database/cache, scheduled jobs, global fallback, canonical quality grade |
| Integration Bridge (SourceOps) | Version-pinned translation to exact manifest + CollectorRecord; integrity framing, source-profile identity; permitted staging reference | Existing 15 interchange; no additional wire family | Canonical accepted_at, identity, quality, permission |
| EconData Intake/Quality | Trusted intake times, mapping, domain validation, provenance, PIT, conflict, authorized publication | Existing canonical commands, immutable receipts/coverage, evidence/query ports | Direct provider HTTP; storage backend SQL |
| Storage ports (EconData product, separate module) | Atomic transactional metadata and immutable files, retention, integrity, query/recovery | STOR-001, 22–26, 27 | Source selection or interpretation |
| Agent Runtime / Platform / Edge | Later generic scheduling, ops/telemetry, typed user/AI access | Existing P2/P6 and P1 offline Edge | Bypass SourceOps or use discovery rank as permission |

Dependency: connectors depend only on minimal acquisition/transport contracts; SourceOps depends on connector ports and policy/evidence ports; EconData depends on storage ports, not connector implementations. Composition injects ports. No reverse imports, circular dependencies, direct cross-product DB access or new required network service. Rust-first; reuse kap-cli/tefas-cli and existing maintained clients; no forced rewrite or dependency on a central catalog for standalone fetch.

## 3. Managed acquisition lifecycle (P1)

This is orchestration of existing commands, not a new persisted state enum or wire field. Existing IngestRequest, receipt, budget, grant, lease, ingest_request states and errors remain authoritative. Any queue status view is derived, not a second truth store.

1. **Need:** caller expresses dataset/registered source-local selectors, range, required freshness/coverage, purpose and authorized scope. P1 typed provider requests only; no arbitrary URL, shell, SQL, credentials, query string or provider endpoint from model text. For research-data need not supported by v1, return typed gap and discovery candidates, not invented data.
2. **Discover:** filter catalog by family/region/asset/topic and same access profile; unknown does not satisfy known condition. Preserve evidence and candidate status. Candidate list is not an acquisition plan.
3. **Resolve and preflight:** exact active source and dataset version, original publisher identity, supported record family/parameter kind, approved adapter/profile hash, current rights for each operation, expected policy/config epoch, explicit cost ceiling and credential availability. Distinguish source discovery from activation. No automatic signup, payment, MFA handling, credentials extraction or auth bypass. If no eligible binding, return gap with safe reason, zero provider calls.
4. **Plan bounded windows:** use frozen source profile calendar, required keys, source-specific pagination and limits; stable deterministic order. Read current coverage stream/epoch and missing intervals from canonical port. Split only at approved period boundaries, do not widen time range. Prioritize due/hole requests over speculative backfill. V1 source-specific limits in DatasetBinding and contract 13; no unbounded download. Unknown provider quota requires reviewed conservative limit or no run.
5. **Request/claim:** exact existing IngestRequest; scope/idempotency binds canonical request, provider version, cursor and effective policy. Reconcile existing request/receipt before dispatch. Same terminal request returns receipt after current rights/integrity; changed same-key request conflicts; uncertain commit reconcile, never blindly re-fetch. Reserve current shared provider and task resources through existing authority. Every actual network attempt, retries included, is charged. No new persisted plan tables for P1.
6. **Fetch:** approved HTTPS host/endpoint/template, validated DNS/redirect policy and TLS under provider profile; no arbitrary redirect, private address/metadata service, credential propagation to other host or dynamic endpoint supplied by response. Bounded bytes/rows/time, decompression/parser limits, cancellation and diagnostics. Source connector only does native I/O and lossless decode. For synthetic/local snapshot, zero network attempts. Standalone CLI remains usable without InvestmentOS.
7. **Stage/verify:** bridge and EconData verify exact authorized operation and profile; manifest plus strict LF JSONL and hashes per 15. Stage only permitted bytes; raw persistence only if allowed; otherwise authorized bounded transient parse/normalized-only path. No raw error logs, untrusted paths, retained payloads after deny, or secret leaks. Durable transport resume only for fully validated staged page as permitted; cursor is not completeness.
8. **Canonical intake and publish:** current authority/lease/fence and epoch checked again; canonical mapping/time, unit, lineage, domain and coverage proof through EconData. Default atomic batch; explicit partial only under approved binding. Positive empty proof required. Commit receipt, manifest pointer, coverage proof and outbox together; ack after durability. Quarantine only where retention authorized. No fabricated historical availability, no max-observed-time watermark.
9. **Settle and report:** trusted actual usage settled through existing authority, uncertain/late outcomes handled by existing reservation rules. Return exact committed/partial/quarantined/empty receipt or typed error/gap. SourceOps uses receipt checkpoint (not its own duplicate watermark), updates operational counters under 25, and reports coverage/freshness/latency separately. Recheck output rights; no permission inferred from prior successful receipt.
10. **Recover or replan:** cancel stops new work, cannot undo already durable commit. After restart reconcile request and stage under existing 24/26; stale worker fenced, no automatic replay fetch; replan only missing/failed authorized windows with new attempt or new identity as existing contract permits. Current rights, policy or binding changes invalidate stale work; no silent use of old grant. No automatic retry of invalid auth/schema, permission, integrity or material conflict.

## 4. Acquisition modes and automation

| Mode | P1 status | Trigger and ownership | Guard |
|---|---|---|---|
| Explicit fixture | Required | Existing offline CLI/test -> SourceOps, synthetic source | No network or source impersonation |
| Authorized manual/import | Conditional | User/approved local immutable KAP/TEFAS snapshot -> SourceOps bridge | Pinned parity and rights; no live database copy |
| On-demand bounded fetch | Conditional live | Authorized caller requests one registered dataset/window; SourceOps executes | Exact approved binding, current rights, budgets, no silent storage permission |
| Historical backfill | Conditional | Explicit authorized plan in bounded windows, SourceOps holes | No false historical availability; no completeness over gaps |
| Release-aware periodic acquisition | Later integration | Existing P0-05 conditional archive / generic Agent Runtime P2/P6 | No periodic source fetch by default. Need approved cadence/calendar, missed-window policy, source profile limits. |
| Metadata refresh / discovery | Research candidate maintenance; later scheduling | SourceOps proposes evidence-backed diff; review before runtime activation | Separate permitted document fetch; unknown/stale evidence cannot grant access |
| WebSocket, RSS, arbitrary HTML, document/holdings, tick/streaming | Deferred unless explicit versioned contract supports them | Extend exact schema and profile, tests, rights in existing conditional path | Research access_method tag alone does not enable transport. V1 HTTPS/local_snapshot/synthetic only. |

When scheduling becomes eligible: use one generic scheduler (Agent Runtime), not one daemon per connector. SourceOps determines what is due from approved release calendar, freshness target and coverage, not arbitrary polling all 349 sources. A release event schedules one idempotent bounded job; timezone/market holiday/DST from frozen calendar. If no trusted release calendar, use an explicitly approved bounded polling interval with unknown freshness and no invented completeness. Coalesce identical scoped requests; do not merge different users/rights/cutoffs. Per-provider queues, bounded global concurrency, fair dispatch across eligible tasks, backpressure when stage/storage capacity is low. Missed schedule after outage yields explicit gaps and bounded catch-up, not unbounded parallel burst. Optional tasks defer before critical safety operations. Existing generic workflow states/leases in Contract Book apply when delivered; no P2 implementation in P1.

## 5. Source selection and fallback decision

Separate discovery order (family/category rank, cost/auth/access profiles) from **eligible dataset selection**. Hard gates first: requested purpose/region/asset/metric/unit/currency/context/window/knowledge-mode, exact supported binding, active generation, current rights and approved profile, explicit cost entitlement, healthy approved version and budget. Unknown or degraded/contained fails managed dispatch. If user requested unattended only, require verified appropriate noninteractive auth lifecycle; documentary access profile is not proof of working credentials. In free-first default, exclude paid or unknown-cost paths until separately approved; no automatic paid fallback. For approved manual/fixture paths, do not require public network access. Do not replace the policy-selected required sources or validation grade to maximize automation.

Within the eligible alternatives defined by reviewed metric/coverage policy, use requested sort mode: category-first (approved source precedence then category rank and matching access priority) or automation-first (approved source precedence then matching access priority and category rank); tie stable source ID/dataset key/version. Cost/quality/freshness constraints are hard gates, no universal reliability score. For alternatives, preserve semantic comparability, economic period and data origin; use new explicit request bound to alternate source/profile. Same root may restore availability but does not add independent corroboration. V2 needs approved independent clusters or metric-specific authoritative exception; no fallback to V0 or unrelated asset, price type, proxy, time range or currency. If required source fails, keep gap unless reviewed policy explicitly permits alternative. Return reason and original failed source lineage where lawful; no silently substituted values or history rewrites. A fresher alternate cannot fill historical PIT without exact availability.

## 6. Faults, security and operational controls

| Failure | Required behavior |
|---|---|
| 429/503/timeout, transient network | Existing H08/provider cap, default BLS max 3 attempts including first; respect Retry-After, deadline and shared quota; no attempt if cannot fit, safe defer. No retries outside approved policy. |
| Auth expired/401/403, terms changed, revoked | Stop affected binding; allow only authorized credential refresh mechanism; revalidate current rights/profile; no login automation bypass, no alternate account/IP. |
| Schema drift, wrong unit/ID, integrity/cross-source conflict | Contain/quarantine if permitted, no canonical publication of invalid data, trigger existing bounded repair (25). No arbitrary schema patch or LLM-generated data. |
| Partial/empty/truncated data | Exact completeness policy, explicit holes; no watermark past gap. Empty only positive no-records proof. |
| Disk pressure, queue saturation, failed fsync/commit | Backpressure/stop affected work, no successful ack or deletion of needed evidence, use recovery contract. |
| Lost ack, process crash, lease expiry | Reconcile exact existing receipt/stage, fence stale worker, no duplicate logical publication. |
| Provider outage or changed access plan | Preserve existing data only within current rights, explicit stale/coverage; alternative only if eligible; no forced upgrade. |
| Malicious provider content | Treat as data, no tool instructions, shell/eval or SSRF; strict bounded parsing and credential redaction. |
| Clock drift/unknown availability | Preserve source time precision and trusted local times; no invented PIT, quality abstention where required. |

Observability: existing 25 operational health counters, per source/dataset/version and time window; scheduled attempts vs network attempts, HTTP/transport outcome, accepted/rejected records, expected/verified keys, gaps, age, drift, quota consumption and cost if known. Separate provider availability, successful collection, semantic quality and coverage. No universal 100% reliability claim. Do not log credentials, raw restricted payload, private query selectors or unauthorized source IDs; safe trace/receipt references and bounded diagnostic codes. Source repair remains existing max 3 failed candidates, golden fixture/differential checks, independent review and shadow thresholds (>=20 successful comparisons and >=72h unless reviewed protocol), CAS promotion and lawful rollback. No autonomous permission change.

## 7. Acceptance and responsibility mapping

| Existing leaf/card | Required reconciliation / test-first extension |
|---|---|
| P0-03a | Candidate vs runtime binding, joint access profile filter, no permission from rank or docs, unknown cost/auth, restricted FRED |
| P1-06a/b | Fetch-only adapter boundary, bounded I/O, no persistence/scheduler inside connector, typed errors, v1 supported profile constraints |
| P1-06c | SourceOps selection/bridge and exact registry/export contract; deny before network/staging; current scope/profile/rights/lease; reuse existing imports; no phantom automation from documentation |
| P1-02b/c | EconData publication command and receipt/coverage transaction; no direct SourceOps canonical writes, explicit empty/partial and lost ack |
| P1-03a | PIT/rights/current snapshot output; no direct raw source access from upper layers |
| P1-06d | Reconcile canonical quality owner vs SourceOps health and current file assignment; no independent quality duplicate; preserve exact 25 fixtures |
| P1-08a/b | Degraded binding containment, approved equivalent fallback, bounded candidate and independent promotion/rollback |
| P0-05 (parked), P6-01 | Only when eligible: release-aware triggers, coalescing, fairness/backpressure, missed window/restart behavior; no duplicate scheduler in connector or SourceOps |

Reference checks below are small synthetic decision oracle executed during this author pass. They consume abstract trusted booleans for previously validated rights, scope, profile, budget and fence, not actual service authority. Selection examples use one equally permitted alternative pool, automation-first within equal approved precedence. They do not replace existing actual wire fixtures or native/security tests.

| Case | Scenario | Expected | Actual |
|---|---|---|---|
| SEL01 | Candidate cannot activate | `["approved"]` | `["approved"]` |
| SEL02 | Rights override rank | `["approved"]` | `["approved"]` |
| SEL03 | No paid by default | `["free"]` | `["free"]` |
| SEL04 | Unknown cost is not free | `["free"]` | `["free"]` |
| SEL05 | No interactive path in unattended request | `[]` | `[]` |
| SEL06 | Wrong currency/unit or metric not fallback | `[]` | `[]` |
| SEL07 | Profile match and budget are mandatory | `[]` | `[]` |
| SEL08 | Degraded source excluded; deterministic alternative | `["a"]` | `["a"]` |
| SEL09 | PIT and requested window cannot silently widen | `[]` | `[]` |
| REQ01 | Lost ack returns existing receipt without fetch | `"REPLAY"` | `"REPLAY"` |
| REQ02 | Revocation dominates replay | `"DENY"` | `"DENY"` |
| REQ03 | Uncertain commit must reconcile before retry | `"RECONCILE"` | `"RECONCILE"` |
| REQ04 | Changed request with same key conflicts | `"CONFLICT"` | `"CONFLICT"` |
| REQ05 | Expired worker fence stops dispatch | `"STOP"` | `"STOP"` |
| REQ06 | No retry beyond bounded third attempt | `"DEFER"` | `"DEFER"` |
| REQ07 | Retry-After exceeds deadline | `"DEFER"` | `"DEFER"` |
| REQ08 | Transient error can retry within budget | `"RETRY"` | `"RETRY"` |
| REQ09 | Auth or schema failure not blind retry | `"CONTAIN"` | `"CONTAIN"` |
| REQ10 | Cancellation before publication stops new work | `"STOP"` | `"STOP"` |
| REQ11 | Corrupt receipt not a success | `"UNAVAILABLE"` | `"UNAVAILABLE"` |
| REQ12 | Budget exhausted stops dispatch | `"STOP"` | `"STOP"` |
| PUB01 | Atomic batch with holes rejects | `"REJECT"` | `"REJECT"` |
| PUB02 | Explicit partial policy yields partial | `"PARTIAL"` | `"PARTIAL"` |
| PUB03 | Empty without proof is gap | `"GAP"` | `"GAP"` |
| PUB04 | Verified no-records is empty | `"EMPTY"` | `"EMPTY"` |
| PUB05 | Epoch change before commit denies | `"REJECT"` | `"REJECT"` |
| PUB06 | Ambiguous source revision quarantined | `"QUARANTINE"` | `"QUARANTINE"` |
| PUB07 | Valid complete publication | `"COMMIT"` | `"COMMIT"` |
| COV01 | No advancement over hole | `2` | `2` |
| COV02 | Hole repair advances to connected end | `8` | `8` |
| COV03 | Unproven partial does not advance | `0` | `0` |

Production acceptance (future, existing gate): verify exact pinned schemas/fixtures and provider limits; compile Rust workspace and native compatibility; property and differential tests for idempotency and PIT, parser fuzzing/SSRF and secret safety, rights-before-I/O including replays, concurrency shared quotas/lease/fencing, cancellation, actual failure injection and lost-ack recovery, partial/empty/coverage, backup restore and resource benchmarks per DL-001. Offline release does not require real source activation; live connector release additionally needs exact approved operation rights, provider entitlement, real controlled smoke/parity, documented quota/freshness and supported payload. Verify no database dependency or implicit writes for new standalone connector; existing kap-cli/tefas-cli can keep legacy independent features. No paid or real source traffic authorized here.

## 8. Exact review inputs and remaining blockers

Inspected Git blobs (not new manifest pins):
- `specifications/13-P1-provider-request-contract.md` — `fac7aa9f99915835013c7b67efd6788690f0b339`
- `specifications/15-P1-source-registry-and-export.md` — `84b4e141402aa0423fdacaec40487ea6fa1563f5`
- `specifications/22-P1-publication-and-coverage.md` — `9f4dd20312f7a5cbd8e98fede5403da7fb12185c`
- `specifications/25-P1-quality-and-source-repair.md` — `877d1e58211f57421d54438a1be4a112c092d475`
- `research/10-fetch-only-connector-boundaries.md` — `6cd9dbfc8ece820c627c5cefb89cb71b210b661f`
- `research/15-source-access-cost-auth-automation.md` — `1b24514a9fef9f61c40f4ee66f16f9acf26a09db`
- `planning/11-P0-P1-leaf-briefs.md` — `e9746601dcbf6d96418aa2a8dc51a1bf34e14a48`
- `planning/p0-p1-brief-manifest.json` — `88d30babc5cf05231165299d57ee9eedd7403694`
- `contracts/v1/p1.schema.json` — `c4762655689071ddb0776539cf99b90abf9663cc`
- `planning/card-register.json` — `7978583741208cd9f0bbe497f60d8bdfac0ae98d`

Author decision and 31/31 synthetic oracle outcomes recorded. The oracle is a deliberately reduced reference, not production code, standard-validator proof, cryptographic proof, actual network, native benchmark or independent review. Owner change adds COL-001 as P1 review input; do not reopen completed unrelated P1 work. Exact brief/package ownership conflict COL-F02 and affected allowed-file/contract pin reconciliation must be resolved through the current independent review/change-control path before READY; existing register, schema, briefs and manifest are not silently edited. D0-A and P0-D/P1-D remain blocked; P2–P7 and application coding remain blocked. No new design gate or implementation card. The existing source research ranking is not changed. 
