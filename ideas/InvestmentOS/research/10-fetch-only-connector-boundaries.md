# SRC-004 — Fetch-only source connectors and responsibility boundaries

Date: 2026-12-12. Status: owner-directed planning clarification, design only. The owner requests small tools that simply retrieve data, with database creation and other duties assigned separately. No application implementation, new repository, dependency installation or live acquisition is authorized by this decision.

## Decision and reconciliation

Reuse [SRC-002](06-free-first-source-activation.md), [SRC-003 and ACQ-01–15](07-source-project-roadmap.md), [source catalog](09-source-catalog-expansion.md), [product decomposition](../planning/02-products.md), [DL-001](../specifications/14-P1-data-layer-reliability.md), [registry/export contract](../specifications/15-P1-source-registry-and-export.md) and [STOR-001](../specifications/18-storage-abstraction-and-conformance.md).

SRC-004 supersedes **only the future acquisition-project scope** in SRC-003/ACQ roadmap where it suggests SQLite/cache, historical archives, persistent checkpoints, offline querying, revision tracking, cross-source reconciliation, fund overlap or syndicated-news clustering inside new source connectors. Those features belong to the products below, not to fetch-only adapters. Existing approved versioned collector interchange and registry/rights contracts remain intact. Existing kap-cli and tefas-cli may retain their standalone storage features; InvestmentOS shall consume their fetch/export interface or authorized read-only versioned snapshot adapter. Do not rewrite or migrate working sibling repositories merely to impose the new boundary.

The source-specific connector is the smallest independently testable and callable acquisition unit. One logical connector per upstream API/source family where technically justified; several datasets may share one connector. Protocol implementation is reusable across providers (e.g. SDMX). Avoid duplicating an existing capable client. A tool can be selected/installed without requiring the other tools, InvestmentOS, an AI model, a database or a central service.

## Ownership and explicit non-goals

| Component / accountable owner | Owns | Must not own |
|---|---|---|
| Source connector / source maintainer | Authorized provider request, source-local parameter validation, request serialization, bounded response decode/pagination, native fields/units/IDs, observed capture metadata, typed transport errors; optional native catalog/describe and raw or lossless structured output | Database/schema/migrations, durable cache/checkpoints, scheduling, cross-provider fallback, historical revision management, canonical identity, economic normalization, data quality promotion, investment analytics, independent permission grants |
| Shared acquisition library / acquisition maintainer | Small reusable transport primitives as needed: HTTP, credential interface, timeout, bounded retry/backoff, pagination helpers, request limits, cancellation and structured error/output helpers | Persistent state, registry authority, provider-specific semantics, global budget authority, mandatory configuration service, business logic |
| Source Registry (within SourceOps) / Data | Stable source and dataset identities, discovery, facets, capabilities, versioned profiles, approved activation intent, upstream lineage and policy references | Storage of collected financial datasets, inference of rights from tags, source-specific scraping logic |
| SourceOps / Data-SRE | Source selection and approved activation, current per-operation rights check, shared rate/budget authority, acquisition plan, scheduling, incremental ranges/checkpoints, retries across jobs, permitted alternative source selection, health/drift and controlled adapter repair | Canonical publication, direct writes to another product's private DB, AI analysis, permission bypass |
| EconData Core / Data | Trusted intake and time, semantic mapping, canonical identity, unit/calendar validation, cross-source quality/conflict handling, revision/vintage and PIT semantics, provenance, accepted evidence and coverage; canonical publication via storage ports | Provider-specific HTTP, source scheduling, backend-specific SQL, finance/AI decisions |
| Storage abstraction / storage maintainer | Physical persistence, transactional publication primitives, cache/TTL, archives, durability, integrity, backups, deletion, backend migrations and local query execution behind typed ports | Independent rights decisions, provider selection, interpretation of economic data, financial analysis |
| Insight Edge / Product | Authorized discovery and queries over existing application ports; unified CLI/REST/MCP presentation | Direct provider calls bypassing SourceOps, direct DB reads or unauthorized export |
| Research/Quant/AI / domain maintainers | Research, feature and signal construction, cross-source comparisons, forecasts and investment analysis | Direct unreviewed source activation, source scraping, own duplicate acquisition/storage subsystem |

SourceOps may persist job/control metadata only through its authorized control-plane ports. EconData Core owns semantic records and publication decisions; storage owns physical representation and guarantees. The scheduler/checkpoint state and source connector process lifetime are separate. Cache selection/retention is governed by source-specific rights and calling policy; storage is an implementation of the permitted decision, never a grant. Transport may buffer bounded bytes in RAM and keep an opaque page cursor in one invocation; no implicit disk cache or persistent cursor. Explicit streaming/export to caller-approved destination is not a database or archive service, and must be authorized for that operation. A caller may request a bounded date range for historical retrieval, but the connector never invents or maintains a historical archive.

## Minimal standalone connector contract (proposed for future implementation)

A Rust library and thin CLI expose the same capabilities, with no DB or InvestmentOS dependency; optional existing SDK is acceptable under SRC-003. Do not introduce a new universal framework to wrap one working client.

| Operation | Responsibility |
|---|---|
| `fetch` (required) | Explicit dataset/resource, provider-specific validated parameters, range/page limit, cancellation and approved credential/transport context → raw permitted response or lossless structured stream plus source metadata; no automatic background collection |
| `describe` (recommended) | Static or authorized provider capability/parameter/output documentation; no fabricated coverage |
| `catalog` (optional) | Native dataset listing only where supplied by provider; registry owns cross-source discovery |
| `--version`, `--help` | Machine-readable version/capability description and ordinary help |
| `--format` (optional) | JSON/JSONL or supported native format; preserve values, identifiers, units, missingness and original timestamps; no lossy coercion |

Output to stdout (data), stderr (redacted diagnostics), typed errors and documented exit statuses. No secrets in command arguments/logs. One invocation uses explicit budgets/timeouts; incomplete pages are marked partial, not complete. Preserve source URL/ID and capture evidence as permitted; do not claim trusted receipt, canonical acceptance, rights or verified historical public availability. Direct standalone use must observe provider conditions and credentials, but the connector must never grant itself authority inside InvestmentOS. Within InvestmentOS, authorized SourceOps resolves the exact binding and policy, passes bounded transport capability, and rechecks current rights as required by the existing contract. A thin integration bridge maps connector output to the pinned manifest/CollectorRecord schema and stages only permitted data; EconData independently validates the untrusted stream. No new wire family, alternate registry, or unsupported payload admitted under this clarification.

Forbidden mandatory connector features: `sync`, persistent `checkpoint`, `query` of a local DB, `archive`, scheduler daemon, automatic source selection, financial analysis or AI agent. Existing tools may offer such features outside their fetch-only port. Do not require parity with legacy tool feature sets. Transport retry applies only within caller budget; retries across jobs, shared provider quotas across processes, fallback, freshness and durable cursor advancement are SourceOps responsibilities.

## Repository and packaging strategy

Default proposal: one Rust acquisition workspace for new connectors, small source modules/crates with separate tests and independently selectable packages/binaries; logical groups from ACQ-01–15 (SDMX, US macro, market, energy, trade, funds, physical economy, policy/news/science) are optional build/distribution groupings, not monolithic runtime services. Keep existing KAP/TEFAS repositories in place. No one-repository-per-website mandate; extract an independent repository only if maintenance, deployment or consumer demand justifies it. Shared protocol logic (SDMX, RSS, XBRL as applicable) should have one owner and only be built as needed. One source connector may serve several domain groups; aliases reference the same connector identity rather than duplicating code or capture.

A possible layout, not yet a physical repo:
```text
acquisition-workspace/
  crates/transport/         # optional small shared primitives
  connectors/bls/
  connectors/bea/
  connectors/sdmx/
  connectors/sec-edgar/
  connectors/eia/
  apps/                     # optional domain CLI aggregators
  fixtures/                 # synthetic or expressly licensed
```
Provider crates depend on a minimal contract/transport library, not each other, storage, SourceOps, EconData or InvestmentOS. Shared protocol libraries are permitted dependencies. Domain aggregators depend on selected connectors only. The higher-level registry invokes connectors via the existing versioned boundary, never through a connector-owned database. ConfigForge is optional at application/configuration boundaries. Reuse the common Rust CI/template where compatible; do not create a mandatory shared platform before a second real consumer proves benefit.

## Execution sequence and future acceptance

1. Before building a connector, check official permitted interface and maintained existing implementation; prefer reuse and thin adaptation.
2. Use one small approved original-publisher candidate (e.g. BLS, with synthetic fixtures until exact rights approval) to validate the fetch-only port and integration bridge; do not invent a new storage backend.
3. Add independent source modules incrementally according to the existing ACQ priority and tagged catalog; group only common technical dependencies. SourceOps/EconData/Storage integration is separate work owned by existing cards P0-03/P1-06/P3-05, not a requirement for standalone fetch.
4. Preserve the existing single active layer, conditional integration release targets, independent review and all P0-D–P7-D coding-start gates. No new mandatory product, card, gate or target release introduced by SRC-004. Evaluate exact contract/brief changes during the existing review before coding if required.

Future connector acceptance: (a) builds/tests/runs in a read-only working directory with no database, scheduler or InvestmentOS runtime (using a synthetic local transport fixture); (b) a known response is emitted losslessly with provenance, units and explicit missingness; (c) malformed/over-limit/partial/auth-denied responses fail or return explicit partial outcome, no silent substitution; (d) cancellation/retries obey supplied limits; (e) no implicit persistent files, secret leakage or network on denied capability in managed mode; (f) repeated equivalent fixture input yields equivalent records apart from explicitly observed timestamps; (g) approved integration bridge satisfies existing exact manifest/rights/quality and coverage tests. SourceOps tests durable checkpoint only after accepted publication, shared budgets and fallback separately; storage tests database/cache/recovery separately. No runtime test has been executed by this document.

Verification: author compared ACQ roadmap, existing product decomposition and P1 registry/export boundaries and recorded explicit scope conflict and resolution. No source permission, production readiness, native execution, independent review or application code claimed. Pinned roadmap, contracts and leaf manifest remain unchanged; this owner clarification is linked from the product plan and agent workflow so future work can reconcile it rather than silently following older scope.
