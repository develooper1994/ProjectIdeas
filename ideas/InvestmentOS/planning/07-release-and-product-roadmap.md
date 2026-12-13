# Release roadmap and independently reusable products

Status: PROPOSED design revision 0.2.0; no application release or READY implementation card exists. Owner instruction 2026-12-08: all work is card-based, with target versions, dependency and product boundaries; finish design before coding. This document and [machine-readable register](card-register.json) refine the [DevelopmentPlan](../DevelopmentPlan.md) and [product boundaries](02-products.md), without dropping original requirements. The 0.0.0-design gate applies to all eight core design gates before any application code; RD/EXT remain separate gates. Exact release numbers are initial planning decisions, not date promises.

## Integrated releases

| Version | Useful releasable increment | Mandatory exit gate | Parent implementation cards | Conditional cards |
|---|---|---|---|---|
| 0.1.0 — Evidence Core | Offline fixture-driven source registry, rights, ingestion, immutable snapshots, point-in-time query, CLI report; approved source capability only. | P0/P1 acceptance, T01–T03,T07,T14,T16 applicable subsets, restore and manifest parity; source coverage explicitly declared. | P0-01, P0-02, P0-03, P0-04, P1-01, P1-02, P1-03, P1-04, P1-05, P1-06, P1-07, P1-08 | None |
| 0.2.0 — Research Workbench | Deterministic financial calculations, evidence-linked research, bounded tasks, tool registry, thesis monitoring and no-model operation. | P2 acceptance, T04,T05,T07–T09,T12,T19 applicable subsets; no unsupported material claim promoted. | P2-01, P2-02, P2-03, P2-04, P2-05, P2-06, P2-07 | P0-05, P7-04 |
| 0.3.0 — World Intelligence | Calendar, temporal graph, liquidity, expectations, technical and multidisciplinary research with explicit gaps. | P3 acceptance; domain coverage fixtures, causal hypothesis labels, freshness and duplicate-origin tests. | P3-01, P3-02, P3-03, P3-04, P3-05, P3-06 | None |
| 0.4.0 — Quant Lab | PIT datasets, forecast scoring, scenario/causal research, event-driven backtest and strategy experiment registry. | P4 engineering and sealed evaluation acceptance, T10–T12,T15; prospective evidence required for individual strategy promotion, not fixture release. | P4-01, P4-02, P4-03, P4-04, P4-05, P4-06, P4-07 | None |
| 0.5.0 — Portfolio Decisions | Reconciled private multi-currency accounting, IPS, independent risk, alternatives and decision lineage; no live orders. | P5 acceptance, T06,T07,T19,T20; exact accounting and denied/stale inputs verified. | P5-01, P5-02, P5-03, P5-04, P5-05, P5-06 | None |
| 0.6.0 — Continuous Personal Research | Durable scheduling, alerts, web/API/MCP/CLI, recovery, cost and export, standalone package readiness. | P6 acceptance, T09,T13,T14,T17,T18,T20; measured recovery and resource targets, privacy/rights. | P6-01, P6-02, P6-03, P6-04 | None |
| 1.0.0 — Governed InvestmentOS | Stable integrated personal decision support with controlled evolution, independent review, candidate registry and rollback. | P7 acceptance plus complete cumulative T01–T20 release suite, version migration/rollback, documentation and security/rights review; no live trading or paid dependency by default. | P7-01, P7-02, P7-03 | None |
| 1.1.0 — Optional Extensions (conditional integration target) | Separately gated economic simulation, paper execution, lawful distribution or independently packaged products; none required for 1.0. | RD/EXT activation, rights/legal/security and independent experiment review. If unmet remain disabled and assign a later explicit minor; never block core release. | None | RD-01, RD-02, EXT-01, EXT-02, EXT-03 |

All earlier mandatory release gates are cumulative. A release is an installable version with a working fixture/demo, explicit coverage and disabled unapproved sources; not simply a phase completion label. Actual product versions must use SemVer, versioned public contracts and tested migration/rollback. Source and model permissions are checked at use, not implied by release. 0.1.0 can operate entirely offline. P0-05 and P7-04 are conditional 0.2.0 targets, may be activated before integrated release where prerequisites and independent review allow, and never block an unrelated milestone. If trigger arrives later, record explicit new minor target by ADR; no feature silently added to a published release. Optional RD/EXT integration target 1.1.0 is conditional; 1.0.0 must work without them.

## Product ownership and standalone roadmaps

All version targets below are proposed, not releases. One workspace initially; platform is integration coordinator, not an independent product. A standalone package may be released before its integration target only after independent package gates pass. No direct cross-product private database reads or implicit foreign type coupling. Implement public ports before considering extraction; avoid new repositories simply because a module exists.

### InvestmentOS Platform (platform)

- Status: integration-only. No; orchestration and integration only.
- Package boundary: `workspace, CI, ops`. Public contract: composition and release manifest.
- Version roadmap: `0.1.0` → InvestmentOS `0.1.0` (P0-01, P0-04); `0.6.0` → InvestmentOS `0.6.0` (P6-03); `1.1.0` → InvestmentOS `1.1.0` (EXT-03; conditional).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### EconData Core (econ-data-core)

- Status: standalone-candidate. Offline PIT data warehouse and provenance; coordinate with OEIN and existing adapters; no LLM or portfolio.
- Package boundary: `crates/contracts, crates/storage (owned data ports), econdata CLI`. Public contract: SourceDescriptor, Observation, Manifest, QuerySpec/QueryPage; Arrow/Parquet.
- Version roadmap: `0.1.0` → InvestmentOS `0.1.0` (P0-03, P1-01, P1-02, P1-03, P1-07); `0.2.0` → InvestmentOS `0.2.0` (P7-04; conditional).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### SourceOps (sourceops)

- Status: standalone-candidate. Adapter validation and repair for arbitrary permitted structured sources; no finance or storage engine requirement beyond ports.
- Package boundary: `crates/sourceops`. Public contract: SourceAdapter, HealthSnapshot, registry, drift and repair manifest.
- Version roadmap: `0.1.0` → InvestmentOS `0.1.0` (P1-06, P1-08); `0.2.0` → InvestmentOS `0.2.0` (P0-05; conditional).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Temporal World Graph (temporal-world-graph)

- Status: standalone-candidate. Temporal evidence-aware graph library/CLI; no investment decision dependency.
- Package boundary: `crates/research/graph (extractable library)`. Public contract: versioned Entity/Edge, PIT graph query, evidence refs.
- Version roadmap: `0.1.0` → InvestmentOS `0.3.0` (P3-03).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Financial Math (financial-math)

- Status: standalone-candidate. Pure math library and fixture CLI, no network or storage; compare existing libraries before rewriting.
- Package boundary: `crates/finmath`. Public contract: typed units, decimal, metric inputs/outputs and calculation convention.
- Version roadmap: `0.1.0` → InvestmentOS `0.2.0` (P2-02).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Research Exchange (research-exchange)

- Status: standalone-candidate. Evidence lifecycle, research orchestration contracts and provenance across domains.
- Package boundary: `crates/research (exchange and evidence ports)`. Public contract: Evidence/Claim/Hypothesis/ResearchRequest/Report; thesis AST.
- Version roadmap: `0.1.0` → InvestmentOS `0.2.0` (P2-04, P2-05, P2-07); `0.2.0` → InvestmentOS `0.3.0` (P3-05, P3-06).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Agent Runtime (agent-runtime)

- Status: standalone-candidate. Durable bounded generic tasks; evaluate reuse with AI Holding, no finance-specific logic.
- Package boundary: `crates/runtime`. Public contract: Job/Task, ToolManifest, ModelManifest, lease, budget, result refs.
- Version roadmap: `0.1.0` → InvestmentOS `0.2.0` (P2-01, P2-03); `0.2.0` → InvestmentOS `0.6.0` (P6-01).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Market Intelligence (market-intelligence)

- Status: standalone-candidate. Economic/calendar/liquidity intelligence as optional library or personal service; source rights required.
- Package boundary: `crates/market-intel, research packs`. Public contract: event, metric, scope and evidence-linked signal reports.
- Version roadmap: `0.1.0` → InvestmentOS `0.2.0` (P2-06); `0.2.0` → InvestmentOS `0.3.0` (P3-01, P3-02, P3-04).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Forecast Lab (forecast-lab)

- Status: standalone-candidate. Generic forecast evaluation plus optional financial methods; no portfolio dependency.
- Package boundary: `crates/forecast, optional workers/research`. Public contract: Forecast, resolution, calibration, Scenario, causal protocol.
- Version roadmap: `0.1.0` → InvestmentOS `0.4.0` (P4-02, P4-05, P4-06).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Strategy Lab (strategy-lab)

- Status: standalone-candidate. PIT backtest/evaluation using adapters; no real orders or provider lock-in.
- Package boundary: `crates/strategy`. Public contract: DatasetManifest, StrategySpec, Experiment and simulation journal.
- Version roadmap: `0.1.0` → InvestmentOS `0.4.0` (P4-01, P4-03, P4-04, P4-07).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Portfolio Ledger (portfolio-ledger)

- Status: standalone-candidate. Auditable multi-commodity accounting library/CLI; compare existing accounting engines.
- Package boundary: `crates/portfolio/ledger, performance`. Public contract: JournalTransaction, Posting, Lot, ReconcileSnapshot and valuation.
- Version roadmap: `0.1.0` → InvestmentOS `0.5.0` (P5-01, P5-05).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Risk & Policy (risk-policy)

- Status: standalone-candidate. General capability/rights layer plus separately feature-gated finance rules; ConfigForge bridge optional.
- Package boundary: `crates/policy`. Public contract: capability, rights, immutable policy, IPS, RiskVerdict.
- Version roadmap: `0.1.0` → InvestmentOS `0.1.0` (P0-02, P1-05); `0.2.0` → InvestmentOS `0.5.0` (P5-02, P5-04).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Decision Journal (decision-journal)

- Status: standalone-candidate. General decision lineage and counterfactual record; financial synthesis optional.
- Package boundary: `crates/portfolio/decision (journal boundary)`. Public contract: Proposal, DecisionEvent, outcome/postmortem refs.
- Version roadmap: `0.1.0` → InvestmentOS `0.5.0` (P5-03, P5-06).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Insight Edge (insight-edge)

- Status: integrated-first. Generic adapter patterns reusable, separate product only after non-InvestmentOS consumer and independent UX.
- Package boundary: `crates/edge, apps/web`. Public contract: OpenAPI, CLI JSON, scoped MCP; no DB access.
- Version roadmap: `0.1.0` → InvestmentOS `0.1.0` (P1-04); `0.2.0` → InvestmentOS `0.6.0` (P6-02, P6-04).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Research Governance (research-governance)

- Status: standalone-candidate. Model/tool/adapter/strategy governance independent of finance; no authority escalation.
- Package boundary: `crates/governance`. Public contract: Candidate, Experiment, independent review, promotion/rollback.
- Version roadmap: `0.1.0` → InvestmentOS `1.0.0` (P7-01, P7-02, P7-03).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Economic Simulator (economic-simulator)

- Status: conditional-standalone. Independent scientific simulator; not mandatory for InvestmentOS.
- Package boundary: `workers/research/twin`. Public contract: model manifest, calibrated state, scenario distribution and diagnostics.
- Version roadmap: `0.1.0` → InvestmentOS `1.1.0` (RD-01, RD-02; conditional).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.

### Distribution & Execution (distribution-execution)

- Status: conditional-separate-projects. Two independent optional candidates, never bundle commercial redistribution and execution privileges.
- Package boundary: `crates/distribution and crates/execution (separate trust domains)`. Public contract: export entitlement and authorized paper order lifecycle (separate).
- Version roadmap: `0.1.0` → InvestmentOS `1.1.0` (EXT-01, EXT-02; conditional).
- Compatibility: v1 canonical wire definitions, exact schema/contract hash and supported feature manifest; input/output contract test, no direct storage coupling; integrated build pins approved package commit/version and transitive lock. Major breaking changes require adapter or explicit migration, old consumers tested or rejected with SCHEMA_MISMATCH.
- Extraction gate: independent use case/demo with lawful synthetic fixtures, separate build/test and dependency DAG, approved license/SBOM and data rights, documented stable API, release and migration/rollback, maintenance owner, measured benefit compared with reusing existing tools. Publish no real restricted data. Until gate passes, keep as package in workspace.


Distribution and Execution are a shared planning family only, not a single trust domain. When their separate designs are activated, give each distinct product ID/version, isolated capabilities and standalone gate. Paper execution never confers live permission. Economic Simulator remains an independent experiment; its candidate package is not a prerequisite for any core release. ConfigForge, OEIN, AI Holding and Dynamic GUI are optional bridges, not compulsory dependencies. Candidate names are working names, not approved commercial brands or claims of market novelty.

## Card protocol and validation

The register contains 62 parent cards, 28 current subcards; every ID has owner, product, target InvestmentOS version and target product version, prerequisites, acceptance reference and conditional status. Parent completion requires its subcards and remaining parent acceptance; subcards inherit parent's original prerequisites rather than depending on parent completion. New subcards receive their own ID, exact scope and inherited/reviewed dependencies and target versions. Split until a small model can implement without choosing architecture, behavior, error semantics, data format or algorithm. The card register is the canonical authority; synchronize phase indexes and handoff in the same coherent change, re-run checks and record actual evidence. Design activities D0-A–D7-A from checkpoint are design tasks, not implemented features; their deliverables and dependencies must be expanded under design gates before global closure.

Read-back structural graph results: 90 unique IDs, missing edges 0, cycles 0, release-order violations 0, unknown products 0, mandatory dependency on conditional items 0; 15 requirement groups, 20 test groups mapped. No executable software acceptance or independent expert review took place. Per-card exact test vectors, product-level compatibility/port fixtures, extraction and license assessments, and full requirement-level coverage still require closure. All core design gates remain mandatory; no READY label.

## Review decision log
- V01: P0/P1 combine into a useful first evidence release instead of releasing an empty infrastructure skeleton.
- V02: Distinguish design revision, integrated release and standalone product SemVer; conditional releases do not silently block core.
- V03: P0-05 explicitly depends on P1-02/P1-06, not just prose activation. P1-02 requires P1-05 policy before canonical ingest, avoiding bypass.
- V04: Product boundaries based on ownership and standalone capability, not immediate microservice/repository split. External reuse/licensing and independent compatibility approval remain gates.
- V05: This is an author role review (architecture/product/data/security); independent experts were not invoked here. Actual scientific, implementation, legal and release evidence must never be inferred from graph checks.

Next: freeze detailed design contracts and fixture/test artifacts per [closure ledger](04-review-and-closure.md) and [P0/P1 checkpoint](06-P0-P1-design-checkpoint.md); decompose all remaining cards and design tasks, add exact per-product compatibility and extraction acceptance, update this roadmap and register as verified evidence accumulates. No application code.


## P0/P1 leaf planning checkpoint — 2026-12-10

Release 0.1.0 scope and owning products unchanged. P1-05 additionally needs P1-01, and P1-04 additionally needs P1-06. [Leaf briefs](11-P0-P1-leaf-briefs.md) and [pinned candidate manifest](p0-p1-brief-manifest.json) cover 28 mandatory P0/P1 leaves plus parked P0-05; [tool contract](12-planning-tool-contract.md) freezes common checks. 90 unique graph IDs, 17/17 reference graph/readiness cases; zero READY. Future native acceptance, exact dependency lock, independent reviewers and other phase decomposition remain required.

## B11 · US data coverage and archives · COL-R12

Core stages 0 and 1 measure operational coverage. InvestmentOS 0.1.0 is the offline Evidence Core. P1-06 supplies two synthetic adapter profiles, P1-04 reports actual gaps and P1-08 exercises isolation and repair. None counts as live coverage. Keep the existing conditional SourceOps 0.2.0 target under P0-05 for the first authorized scheduled captures. Start each approved vintage or option snapshot stream at the first permitted window after its prerequisites. No new service, feed subscription or required SDK. Data owns source bindings and SRE owns budget, idempotency, alarm and replay evidence.

| Core exit | Required evidence for the 0.2.0 coverage target |
|---|---|
| Stage 0 | At least three distinct approved original sources with successful receipts for two consecutive due windows each, zero unexplained holes, offline replay from authorized evidence and historical cutoff tests. A wrapper, duplicate feed or fixture contributes zero. |
| Stage 1 US | A US stock and ETF with raw close, venue and actions, Treasury par curve with tenor and rate unit, one commodity with market and delivery basis, major FX pair and crypto pair with explicit orientation, venue and cutoff, and an options chain snapshot with underlying, expiration, strike, side, multiplier, bid/ask, exchange time, delay and coverage gaps. Preserve the BLS, BEA, Treasury and CFTC vintage targets. Require coverage report, health and drift/rollback evidence. |

Reuse P0-03 rights, P1-02 publication, P1-06 bindings and P1-07 retention gates. Candidate paths in [source research](../research/13-cross-asset-and-economic-source-priorities.md) grant no rights. Prefer permitted user exports and documented original publisher data. Each missing market profile requires reviewed versioned extension to [provider parameters](../specifications/13-P1-provider-request-contract.md), units, calendar, deadline, provenance, fixtures and operation-specific grants before activation. No generic URL or fixture escape. With no lawful retention for a chain, record a gap and leave the stage open. Do not reconstruct earlier quotes. Disable on revocation, fence output, preserve only permitted evidence and replay under valid rights. The conditional milestone cannot certify Core stage completion by date alone.
