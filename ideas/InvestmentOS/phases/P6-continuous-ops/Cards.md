# P6 — Continuous operations and user interfaces

Status: PLANNED — specifications only; implementation prohibited until global and phase design gates close. Read [baseline](../../planning/00-baseline.md), [contract book](../../planning/03-contract-book.md), [MasterPlan](../../MasterPlan.md), [AGENTS](../../AGENTS.md), [technical specification](../../specifications/06-operations-and-evolution.md).

Goal: Proactive monitoring, durable notifications, minimal interfaces, recovery and cost controls.

Traceability: R04,R11,R12,R15; T09,T13,T14,T17,T18,T20; Edge.md.

## Card index

| Card | Owner | Dependencies | Title |
|---|---|---|---|
| P6-D | SRE + Product + Security | P0-D,P1-D,P2-D,P5-D | Design gate |
| P6-01 | SRE | P6-D,P5-06,P2-01 | Scheduler, event outbox and alert engine |
| P6-02 | Product | P6-D,P6-01 | Edge API, CLI, MCP and PWA |
| P6-03 | SRE + Security | P6-01,P6-02 | Operations, restore and observability |
| P6-04 | Product + Data | P6-02,P6-03 | Exports, interoperability and product packaging |

## P6-D — Design gate

**Owner:** SRE + Product + Security · **Depends on:** P0-D,P1-D,P2-D,P5-D · **Status:** PLANNED

**Target paths / artifacts:** API/OpenAPI and MCP tool specifications; UI states; alert and runbook contracts (future implementation repository unless design artifact).

**Implementation sequence / contract:** Freeze Edge API routes and auth scopes, CLI mapping, accessibility, opt-in controls, scheduling/retry/recovery, notification consent, threat model, telemetry and SLO/benchmark envelopes. Specify zero external calls for fixture mode and per-user privacy classes. No deployment without restore plan.

**Acceptance fixtures / expected behavior:** Exact request/response examples, all partial/stale/error states, unauthorized route cases, resource limits and recovery targets reviewed.

**Failure handling / exclusions:** BLOCKED until independent review.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P6-01 — Scheduler, event outbox and alert engine

**Owner:** SRE · **Depends on:** P6-D,P5-06,P2-01 · **Status:** PLANNED

**Target paths / artifacts:** crates/runtime/scheduler; crates/edge/alerts; fixtures/P6-01 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Schedule by UTC or source calendar zone, durable next_due, lease and idempotency, missed-run policy (bounded catch-up or explicit gap), event-triggered invalidation, deterministic rule checks without continuous LLM; dedupe by rule/event/recipient/time window; notify only opted-in channels; retries capped, dead letter and health state.

**Acceptance fixtures / expected behavior:** Restart same alert not duplicated; DST/calendar test triggers correctly; missed job gap visible; opt-out prevents send; provider outage degrades; budget cap suspends noncritical tasks; no background model polling.

**Failure handling / exclusions:** No notification to external channel without permission; no guaranteed delivery across provider outage.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P6-02 — Edge API, CLI, MCP and PWA

**Owner:** Product · **Depends on:** P6-D,P6-01 · **Status:** PLANNED

**Target paths / artifacts:** crates/edge; apps/web; contracts/openapi; fixtures/P6-02 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Versioned local REST/SSE, typed CLI and scoped MCP tools over same service layer; pagination, job status/cancel, evidence drill-down, as-of mode and artifact export; PWA research summary, source health, forecast/thesis/portfolio/policy and decision journal; show partial/stale/uncertainty, costs and opt-out. Default local bind, remote optional separately authorized OAuth/tunnel; private data excluded from external MCP unless allowed.

**Acceptance fixtures / expected behavior:** Same fixture query same canonical artifact via CLI/HTTP/MCP; unsupported scope 403; expired proposal cannot act; keyboard access and labeled controls; user can inspect evidence and disable alerts; offline fixture mode.

**Failure handling / exclusions:** No direct browser DB; external model narration not authoritative decision view; no compulsory PWA, external AI or notifications.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P6-03 — Operations, restore and observability

**Owner:** SRE + Security · **Depends on:** P6-01,P6-02 · **Status:** PLANNED

**Target paths / artifacts:** ops/runbooks; crates/runtime/telemetry; fixtures/P6-03 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Expose local health/readiness, queue age, source lag, bytes/row, job cost/latency, model/connector errors, risk denials and trace lineage; optional OpenTelemetry exporter, private payload redaction. Test disk-full, provider timeout, crash during manifest/ledger transaction, expired secrets, backup and restore. RPO/RTO and performance target measurements stored.

**Acceptance fixtures / expected behavior:** F10 fault cases preserve last committed snapshot; corrupted restore rejected; restore drill validates ledger+manifest hashes; local startup works without network; metrics have no secret/private text; reference SLO failures recorded.

**Failure handling / exclusions:** No assertion of high availability or automatic disaster recovery until measured.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P6-04 — Exports, interoperability and product packaging

**Owner:** Product + Data · **Depends on:** P6-02,P6-03 · **Status:** PLANNED

**Target paths / artifacts:** crates/edge/export; docs/products; fixtures/P6-04 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Produce per-product CLI/package documentation, versioned contract exports, sample fixture bundles, import/export roundtrip; reports Markdown/JSON/HTML with scope, source and rights, no restricted/raw leakage. Optional OpenLineage mapping, ConfigForge/OEIN/AI Holding adapters behind capabilities and tests; maintain release matrix and license inventory.

**Acceptance fixtures / expected behavior:** Standalone EconData and Financial Math fixture boot without other products; export/import same logical hashes for lawful public data; revoked record excluded; optional adapter disabled default; compatibility major mismatch explicit.

**Failure handling / exclusions:** No forced external dependencies; no commercial redistribution without review.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.
