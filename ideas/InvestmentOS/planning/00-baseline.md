# InvestmentOS — engineering baseline and conflict resolution

Status: proposed binding design for new cards, 2026-12-08; not implemented or benchmarked. Preserve the older documents. Read MasterPlan.md plus Core.md, DataLayer.md, AI.md, Research.md, Quant.md, Edge.md and Traceability.md.

| Decision | Conflict / resolution | Reopen condition |
|---|---|---|
| B01 | Core ADR-012 Rust vs MasterPlan Python-first: Rust stable core (Tokio/axum); isolated optional Python scientific worker; optional TypeScript/SvelteKit PWA; no mandatory LLM. | Reference workload demonstrates a better alternative. |
| B02 | Core SQLite vs MasterPlan PostgreSQL: SQLite for transactional control plane and private ledger; Parquet/DuckDB for bulk data, local content-addressed objects. PostgreSQL, Iceberg, distributed queries and serving projections are separately gated. See [Storage](01-storage.md). | Measured scale gate. |
| B03 | Research graph DuckDB vs MasterPlan PostgreSQL: temporal entity/edge tables in analytical snapshots; bounded Rust traversal; no graph server required. | Measured graph workload. |
| B04 | systemd vs Compose: native single-user systemd deployment; optional Compose for isolated workers and test environment; same ports. | Target requires different packaging. |
| B05 | Legacy phases 0–6 vs MasterPlan P0–P7: P0–P7 dependency DAG governs implementation, with legacy requirements mapped to cards. Start lawful archival capture early. | Explicit dependency analysis. |
| B06 | AI autonomy vs deterministic decisions: agents propose typed artifacts only; tools perform numeric calculations; deterministic independent risk/rights/capability gates cannot be overridden by model. | Invariant, not negotiable via RSI. |
| B07 | Product independence vs monolith: one workspace, separately usable library/CLI/worker packages and stable contracts. Separate repository/deployment only when independent consumers or measured need appear. | Measured coordination or release need. |
| B08 | Free-first, not free-only: no paid data, external model, live broker or marketplace required to boot; paid access opt-in under budget and verified data rights. | User policy. |
| B09 | Two PIT modes: local-known (received and accepted by cutoff) and reconstructed public-known (documented availability by cutoff; label reconstruction). Never silently substitute. | Invariant. |
| B10 | Personal mode local bind, separate encrypted private storage; no portfolio export to outside models by default. Edge is sole remote entry. | Separately authorized review. |
| B11 | Preserve legacy domain specifics: dynamic IPS cooldown, override journal, thesis DSL, numeraire and deflators, shadow user/system books, US-first multi-asset, future geographic plugins, early options/vintage archive where lawful. | Explicit measured or regulatory reason. |
| B12 | Deterministic policy ordering: hard security/rights > risk ceilings > user-authorized investment policy > task configuration > default preferences. ConfigForge adapter optional; core must expose provenance and immutable effective config hash. | Invariant. |

## Source-specific override
SRC-001 ([source rights](../research/02-source-rights.md)) supersedes FRED/ALFRED archival and AI-use assumptions in older documents. Use original publishers with verified per-operation rights; FRED remains disabled unless specific permission is obtained. No ingestion through another wrapper to evade restrictions.

## P0/P1 refinements

DEP-001/002 ([dependency research](../research/03-dependency-security.md)) and H01–H10 ([handoff](../specifications/09-P0-P1-implementation-handoff.md)) refine this baseline for new P0/P1 cards: fixed engine minimum, exact wire primitives and versions, cursor/rights, same-database outbox. [Checkpoint](06-P0-P1-design-checkpoint.md) tracks open validation. No design gate closed.

## Authority and readiness
For new cards: security and user authorization > this reconciliation and storage architecture > frozen phase contracts and approved cards > compatible legacy detail > MasterPlan overview. A remaining conflict is a design blocker; no coding agent may choose silently. These are proposed decisions by the planning author; no independent review has been executed yet.

The future implementation repository (not ProjectIdeas) uses Cargo workspace under crates/, optional workers/research/, apps/web/, contracts/, fixtures/, tests/, ops/. Design files remain here. D00-01 will pin toolchain and package versions after compatibility/license review. Single-user Linux x86_64, 4 cores/8 GiB RAM, SSD is proposed reference envelope; ARM and larger nodes are separate benchmarks. No fake performance or security results.

Card status: PLANNED = documented scope; BLOCKED = missing design evidence/dependency; READY = independently reviewed, every type/field/path/error/algorithm/fixture/dependency pinned; IN_PROGRESS; VERIFIED = executable acceptance passed; PARKED = defined activation condition; RETIRED = explicit rationale. No coding until the global design gate and the relevant phase design gate are satisfied. Design work is not code. A small model executes a READY card, not an unresolved ADR.

## Expert review roles
Architect owns ports/DAG; Data owns PIT, retention, rights and scale; Economist owns domain units and mechanisms; Quant owns leakage and statistical validation; Portfolio/Risk owns accounting and independent gates; AI owns bounded runtime and eval; Security owns threat model and publication permissions; SRE owns recovery/budgets; Product owns optional integrations/accessibility; Independent reviewer checks all. These are role assignments, not evidence of separate agents having run. Each review records findings, severity, evidence and closure; author cannot self-certify an independent check.
