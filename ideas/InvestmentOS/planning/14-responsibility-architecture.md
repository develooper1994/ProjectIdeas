# InvestmentOS — Responsibility architecture and ownership map

Date: 2026-12-12. Status: owner-requested architecture index, design only. This is a cross-layer responsibility inventory, not a new phase plan, implementation register, independently approved design or runtime contract. Existing [canonical card register](card-register.json), [product boundaries](02-products.md), [engineering baseline](00-baseline.md), [MasterPlan M01–M20](../MasterPlan.md), [SRC-004](../research/10-fetch-only-connector-boundaries.md) and exact specifications retain their authority. The register blob inspected is `7978583741208cd9f0bbe497f60d8bdfac0ae98d`. Do not start P2–P7 design prematurely or change a pinned contract on the basis of this overview.

## Principles

One accountable owner per responsibility and authoritative artifact; callers may request work, not duplicate its owner. Logical layers, products, repositories, deployment units and release phases are different axes. L00–L17 below are logical responsibility groups, not 18 new products, repos, processes or gates. The existing 17 product IDs and P0–P7 remain unchanged. Use existing interfaces and independent packages when useful, no mandatory new framework. Owner column refers to the product accountable for the listed **runtime responsibility**, not a reassignment of the referenced card's implementation owner. Card IDs are trace anchors; gates and acceptance remain with current register. Cross-cutting controls apply to every layer. Standalone tools remain independent of InvestmentOS. Unknown/denied data, rights or validation never become implicit permission.

## Logical layers and contracts

| Layer | Scope | Existing primary product | Existing phases | Input | Output | Forbidden ownership |
|---|---|---|---|---|---|---|
| L00 | Foundation & Contracts | platform | P0 | Versioned contracts, configuration primitives, composition and engineering standards | Domain-neutral contracts and release manifest | Provider semantics, database business logic, analytics or runtime authorization decisions |
| L01 | Data Acquisition | sourceops | P0–P1; conditional expansion P3 | Explicit bounded provider request and approved transport context | Native records or raw permitted stream with source metadata and partial/error status | Persistent DB/cache, scheduled jobs, canonical identity, research or cross-provider decisions |
| L02 | Source Registry & Acquisition Operations | sourceops | P0–P1; expansion P3; evolution P7 | Data need, source descriptors, active rights and budgets | Eligible acquisition plan, typed job outcomes and source status | Canonical data publication, provider-specific parsing, unreviewed activation |
| L03 | Canonical Evidence & Data Quality | econ-data-core | P1; extension P7 | Untrusted collector stream, exact bindings, current rights and quality policy | Accepted versioned evidence, gaps/conflicts, snapshot manifests and PIT queries | Direct provider HTTP, backend-specific SQL, signals or portfolio decisions |
| L04 | Storage & Persistence | econ-data-core | P1; scale-out P7 | Typed storage commands and authorized retention/deletion instructions | Durable records, transaction receipts, snapshot reads and recovery evidence | Provider choices, economic interpretation, rights grants, research |
| L05 | Security, Authority & Policy Control Plane | risk-policy | P0–P1; cross-cutting | Identity, versioned rights/IPS/config policy, capability requests and budget context | Deterministic allow/deny/abstain, grants, reservations and audit events | Self-granted authority, source business parsing, financial recommendations |
| L06 | Financial & Scientific Calculation Primitives | financial-math | P2 | Typed observations, explicit units and deterministic method parameters | Reproducible metrics and calculations with input/method provenance | Portfolio journal mutation, recommendations, data fetch, model promotion |
| L07 | Workflow & AI Runtime | agent-runtime | P2; maturity P6 | Authorized task goals, triggers, capabilities and resource budget | Bounded job DAG, typed tool/model results, task status and traces | Source semantic decisions, research truth, policy overrides, strategy approval |
| L08 | Research & Evidence Synthesis | research-exchange | P2–P3 | Authorized evidence, questions, calculations and domain findings | Claims, hypotheses, research reports, theses, counter-evidence and invalidation triggers | Raw data acquisition, unauthorized model access, final risk verdict or real orders |
| L09 | Temporal World Intelligence | market-intelligence | P2–P3 | Canonical observations, typed evidence and entity relations | Market/domain events, signals, temporal world graph, opportunity candidates | Canonical raw facts, statistical proof by assertion, portfolio sizing or trade execution |
| L10 | Forecast, Causal & Scenario Lab | forecast-lab | P4 | Frozen PIT datasets, explicit hypotheses and experimental protocol | Forecasts, causal estimates/limitations, scenarios, uncertainty and scoring | Trading decisions, guaranteed causality, sealed strategy validation authority |
| L11 | Strategy & Backtesting Lab | strategy-lab | P4 | Strategy specification, PIT dataset and simulated execution assumptions | Reproducible backtests, strategy candidates, experiment results and evaluation evidence | Real orders, holdout bypass, approval of own candidate, portfolio accounting authority |
| L12 | Portfolio Accounting & Reconciliation | portfolio-ledger | P5 | Authorized imports, transactions, prices, FX and corporate actions | Reconciled journal, lots, cash, holdings, NAV and performance views | Strategy selection, risk permission or direct broker order execution |
| L13 | Investment Decision & Independent Risk | decision-journal | P5 | Versioned thesis, validated strategy, reconciled portfolio and current IPS | Alternatives, proposed allocation, risk verdict, authorized decision record | Broker orders by default, rewriting historical decisions, self-approval |
| L14 | User Access & Reporting | insight-edge | P1; maturity P6 | Authorized typed queries and released artifacts | CLI/REST/MCP/PWA, reports, alerts and portable exports | Direct source HTTP/DB access, calculations with hidden semantics, authorization bypass |
| L15 | Platform Operations & Reliability | platform | P0; maturity P6 | Component telemetry, deployment manifest and operator policy | Service health, deployment, incident handling, restore and operational evidence | Economic quality promotion, portfolio decisions, rights waiver |
| L16 | Governance, Evaluation & Controlled Evolution | research-governance | P7; independent gates earlier | Candidate artifacts, evaluations, operational/decision outcomes and policy | Independent acceptance/rejection, promotion approval, rollback and improvement backlog | Self-certification, changing authority ceilings, writing facts/decisions retroactively |
| L17 | Optional Extensions | distribution-execution | RD/EXT only | Separately authorized released artifacts, calibrated model or explicit order request | Optional simulation, paper execution or permitted distribution | Mandatory core dependency, default live trading, unrestricted data redistribution |

## Responsibility inventory

### L00 — Foundation & Contracts

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-001 | Schema and contract versioning; compatibility and canonical primitives | platform | P0-01 |
| RESP-002 | Build, CI/CD, reproducible dependency lock and SBOM | platform | P0-01 |
| RESP-003 | Package composition, dependency graph, feature toggles and optional ConfigForge adapter integration | platform | P0-01 |
| RESP-004 | Design ADRs, traceability, implementation/release gate coordination | platform | P0-D |
| RESP-005 | Shared deterministic time/decimal/identifier conventions; schema migration compatibility rules | platform | P1-01 |

### L01 — Data Acquisition

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-006 | Source-specific request/authentication, pagination and fetch | sourceops | P1-06 |
| RESP-007 | Lossless source-local decoding, native units/IDs and capture metadata | sourceops | P1-06 |
| RESP-008 | Native catalog and source-specific capabilities; standalone CLI/library | sourceops | P0-03, P1-06 |
| RESP-009 | Shared bounded transport, timeout, cancellation, within-call retry and structured errors | sourceops | P1-06 |
| RESP-010 | Connector fixture tests, versioned export bridge and maintenance of source-specific parser | sourceops | P1-06, P1-08 |

### L02 — Source Registry & Acquisition Operations

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-011 | Source and dataset registry, stable versions, facets, capability search and alternate candidates | sourceops | P0-03 |
| RESP-012 | Source discovery, connector reuse/build investigation and root publisher lineage | sourceops | P0-03, P3-05 |
| RESP-013 | Rights evidence attachment, activation/suspension intent and approved runtime binding | sourceops | P0-03, P1-06 |
| RESP-014 | Acquisition planning, ranges, paging continuity, incremental durable checkpoints after accepted publication | sourceops | P1-06, P0-05 |
| RESP-015 | Provider-specific budgets, rate enforcement, retries across jobs, circuit breaker and permitted fallback | sourceops | P1-06 |
| RESP-016 | Source availability, freshness observation, drift detection, repair candidate preparation and shadow comparison | sourceops | P1-08 |
| RESP-017 | Controlled repair activation only after governance/rights approval; rollback to approved binding | sourceops | P1-08, P7-02 |

### L03 — Canonical Evidence & Data Quality

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-018 | Trusted intake/receipt time, collector integrity and semantic validation | econ-data-core | P1-02, P1-06 |
| RESP-019 | Canonical entity/instrument/series identity, units, currencies, calendars, corporate-action mapping | econ-data-core | P1-01 |
| RESP-020 | Bitemporal observations, release/revision availability, vintage and restatement tracking | econ-data-core | P1-01, P1-03 |
| RESP-021 | Quality V0/V1/V2, independent origin clusters, conflict resolution rules, quarantine and coverage gaps | econ-data-core | P1-06 |
| RESP-022 | Provenance, raw artifact entitlement, immutable lineage and canonical publication decision | econ-data-core | P1-02 |
| RESP-023 | Coherent SnapshotSet manifests, exact as-of/replay, invalidation and authorized evidence queries | econ-data-core | P1-03 |
| RESP-024 | Data-level deduplication, idempotent publication and schema/unit mismatch detection | econ-data-core | P1-02, P1-06 |

### L04 — Storage & Persistence

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-025 | Backend-private SQL/schema/migrations; typed transaction and query ports | econ-data-core | P1-02 |
| RESP-026 | Metadata control plane, CAS/raw object and Arrow/Parquet analytical storage | econ-data-core | P1-02 |
| RESP-027 | Atomic durable writes, concurrency, fences and recovery primitives | econ-data-core | P1-02 |
| RESP-028 | Indexing, bounded query execution, cache TTL implementation, compaction, integrity checks | econ-data-core | P1-03, P1-07 |
| RESP-029 | Authorized retention, deletion, encryption-at-rest primitives and backup/restore mechanisms | econ-data-core | P0-04, P1-07 |
| RESP-030 | Backend conformance, portability, capacity benchmark and measured scale-out | econ-data-core | P1-07, P7-04 |

### L05 — Security, Authority & Policy Control Plane

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-031 | Authentication, identity/tenant isolation, role hierarchy and least privilege | risk-policy | P0-02 |
| RESP-032 | Capability broker, scoped grants, dispatch/fencing, revocation and denial | risk-policy | P0-02, P1-05 |
| RESP-033 | Rights policy intersection, operation authorization, privacy, egress and model-use restrictions | risk-policy | P0-02, P0-03, P1-05 |
| RESP-034 | Config resolution, immutable snapshots, operator ceilings and effective policy activation | risk-policy | P1-05 |
| RESP-035 | Global budget reservation/settlement and task capability ceilings | risk-policy | P1-05 |
| RESP-036 | Secret/key access policy, credential isolation, prompt-injection trust boundary and sandbox permissions | risk-policy | P0-02 |
| RESP-037 | Policy audit decision semantics; deny privileged changes from AI/connector | risk-policy | P0-02, P1-05 |

### L06 — Financial & Scientific Calculation Primitives

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-038 | Decimal-safe returns, compounding, annualization, volatility and benchmark metrics | financial-math | P2-02 |
| RESP-039 | FCF, margins, valuation, ratios, factor and cash-flow calculations | financial-math | P2-02 |
| RESP-040 | FX/numeraire conversion, real/nominal adjustment, calendar alignment and unit transforms | financial-math | P2-02 |
| RESP-041 | Reusable statistics, technical indicators and deterministic numeric primitives | financial-math | P2-02, P3-04 |
| RESP-042 | Reference fixture parity, numerical precision and explicit missing/invalid results | financial-math | P2-02 |

### L07 — Workflow & AI Runtime

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-043 | Durable generic job scheduling, DAG planning/execution, leases, cancellation, dedupe and recovery | agent-runtime | P2-01, P6-01 |
| RESP-044 | Tool/model capability registry, adaptive model/effort routing, deterministic/no-model fallback | agent-runtime | P2-03 |
| RESP-045 | Agent/subagent coordination, delegation, context and bounded resource accounting through broker | agent-runtime | P2-01, P2-03 |
| RESP-046 | Tool dispatch, sandbox mediation and untrusted input handling | agent-runtime | P2-03 |
| RESP-047 | Event delivery/retry, outbox consumption, generic trigger dispatch and notification job execution | agent-runtime | P6-01 |
| RESP-048 | Workflow-level observability and replay metadata; no certification of result correctness | agent-runtime | P2-01, P6-01 |

### L08 — Research & Evidence Synthesis

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-049 | Research question/priority, scope and evidence needs; request workflows through runtime | research-exchange | P2-04, P2-06 |
| RESP-050 | Claim/evidence linkage, contradictions, source citation, counter-evidence and uncertainty | research-exchange | P2-04 |
| RESP-051 | Research Exchange, department outputs, scientific literature and evidence lifecycle | research-exchange | P2-04, P3-05 |
| RESP-052 | Thesis-as-code, falsification criteria, trigger semantics and evidence expiry/invalidation | research-exchange | P2-07 |
| RESP-053 | Cross-domain synthesis, opportunity research triage, coverage gaps and abstention | research-exchange | P3-06 |
| RESP-054 | Research report validation of claims and references; independent acceptance remains separate | research-exchange | P2-05 |

### L09 — Temporal World Intelligence

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-055 | Macro/company/ETF/technical and sector research packs | market-intelligence | P2-06 |
| RESP-056 | Economic/earnings/policy calendars, expectation snapshots, surprise and event interpretation | market-intelligence | P3-01 |
| RESP-057 | Liquidity, capital flows, credit, stock-flow consistency, market regimes and transmission hypotheses | market-intelligence | P3-02 |
| RESP-058 | Temporal entity graph, ownership/supply/exposure links, evidence-qualified relationship history and traversal | temporal-world-graph | P3-03 |
| RESP-059 | Valuation/expectations, technical and behavioral signals, crowd positioning and price discovery | market-intelligence | P3-04 |
| RESP-060 | Domain-specific alternative/social/physical-economy features and coverage signals | market-intelligence | P3-05 |
| RESP-061 | Ranked domain opportunities as research inputs (not final thesis/portfolio decisions) | market-intelligence | P3-06 |

### L10 — Forecast, Causal & Scenario Lab

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-062 | Forecast baselines, nowcasting, horizon-specific probability/distribution and issue-time recording | forecast-lab | P4-02 |
| RESP-063 | Outcome resolution, calibration, scoring and forecast error decomposition | forecast-lab | P4-02 |
| RESP-064 | Causal methods, historical event study and confounding/sensitivity checks | forecast-lab | P4-05 |
| RESP-065 | Scenario construction, conditional pathways, uncertainty propagation and stress inputs | forecast-lab | P4-06 |
| RESP-066 | Reproducibility manifests, assumptions and forecast-specific method evaluation | forecast-lab | P4-02, P4-06 |

### L11 — Strategy & Backtesting Lab

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-067 | Dataset/split builder, frozen manifests, leakage/survivorship/selection-bias controls | strategy-lab | P4-01 |
| RESP-068 | Event-driven simulation, execution/cost/slippage/liquidity models and matched benchmarks | strategy-lab | P4-03 |
| RESP-069 | Strategy experiment lifecycle, walk-forward, OOS, paper protocol and external comparisons | strategy-lab | P4-04, P4-07 |
| RESP-070 | Candidate artifacts and reproducibility evidence; sealed validation protocol with independent evaluator | strategy-lab | P4-04 |
| RESP-071 | Strategy-specific evaluation and capacity/turnover/drawdown comparison; submit for promotion | strategy-lab | P4-07 |

### L12 — Portfolio Accounting & Reconciliation

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-072 | Private double-entry ledger, cash, positions/lots and settlement representation | portfolio-ledger | P5-01 |
| RESP-073 | Broker/manual imports, reconciliation, correction events and corporate actions | portfolio-ledger | P5-01 |
| RESP-074 | Portfolio valuation, exposures as factual position views, performance and numeraire reporting | portfolio-ledger | P5-05 |
| RESP-075 | Costs, fees, tax estimate/known tax inputs and accounting conventions | portfolio-ledger | P5-05 |
| RESP-076 | Real/paper/shadow portfolio separation and auditable state history | portfolio-ledger | P5-01, P5-06 |

### L13 — Investment Decision & Independent Risk

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-077 | Decision synthesis, do-nothing alternative, allocation/sizing/rebalancing proposals and rationale | decision-journal | P5-03 |
| RESP-078 | Investment policy/IPS ownership, constraints, dynamic IPS and controlled user-authorized overrides | risk-policy | P5-04 |
| RESP-079 | Independent portfolio risk, exposure constraints, concentration, liquidity/stress and hard veto | risk-policy | P5-02 |
| RESP-080 | Decision journal, evidence lineage, alternatives, user choice/approval and immutable history | decision-journal | P5-06 |
| RESP-081 | Outcome linkage and factual decision record correction via append-only events | decision-journal | P5-06 |
| RESP-082 | Decision validity/expiry, insufficient-data abstention and no automatic execution | decision-journal | P5-03, P5-06 |

### L14 — User Access & Reporting

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-083 | Unified gateway, CLI/API/MCP/web/PWA and versioned client contracts | insight-edge | P1-04, P6-02 |
| RESP-084 | Source/evidence discovery presentation, facet filtering and drill-down through authorized ports | insight-edge | P1-04, P6-02 |
| RESP-085 | Reports, charts, summaries, citations, freshness/gap display and explanation | insight-edge | P1-04, P6-02 |
| RESP-086 | User preferences, accessibility, notification subscriptions, delivery presentation and opt-out | insight-edge | P6-02 |
| RESP-087 | Authorized interoperable exports, client compatibility and independent product packaging interface | insight-edge | P6-04 |

### L15 — Platform Operations & Reliability

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-088 | Local/self-hosted deployment, secrets provisioning integration and release composition | platform | P0-04, P6-03 |
| RESP-089 | Health aggregation, metrics/logs/traces, redaction, resource usage and cost dashboard data | platform | P6-03 |
| RESP-090 | Incident response, fault drills, backup scheduling and restore runbooks using storage ports | platform | P0-04, P6-03 |
| RESP-091 | Operational recovery, upgrade/rollback coordination, service-level monitoring and capacity planning | platform | P6-03, P7-04 |
| RESP-092 | Dependency/security patch and release operational evidence; independent product release evaluation | platform | P0-01, EXT-03 |

### L16 — Governance, Evaluation & Controlled Evolution

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-093 | Candidate registry, sandbox, evaluation protocols and immutable experiment evidence | research-governance | P7-01 |
| RESP-094 | Independent challenger/holdout review, review separation and promotion/rollback decisions | research-governance | P7-02, P4-04 |
| RESP-095 | Meta intelligence, postmortem, negative knowledge, failure attribution and research ROI | research-governance | P7-03 |
| RESP-096 | Improvement proposals, bounded RSI, tool/model/strategy lifecycle approval and monitoring | research-governance | P7-01, P7-02, P7-03 |
| RESP-097 | Governance review of connector repair/activation, security and risk evidence without overriding domain authority | research-governance | P1-08, P7-02 |

### L17 — Optional Extensions

| Responsibility ID | Responsibility | Accountable product | Existing card references |
|---|---|---|---|
| RESP-098 | Economic digital twin, stock-flow consistent simulation and ensemble validation | economic-simulator | RD-D, RD-01, RD-02 |
| RESP-099 | Separately authorized execution adapter and paper execution/reconciliation handoff; live execution requires its own approval | distribution-execution | EXT-D, EXT-01 |
| RESP-100 | Data/signal marketplace, contractual entitlement and lawful derived artifact distribution | distribution-execution | EXT-D, EXT-02 |

## Critical ownership handoffs and conflict resolution

| Concern | Authority | Other products' role / explicit boundary |
|---|---|---|
| Source catalog vs provider-native catalog | SourceOps owns registered source/dataset versions and facet search | Connector reports native capabilities; Edge presents; P0-03 is an existing EconData-owned foundation delivery card, not a runtime transfer. |
| Source selection vs evidence conflict | SourceOps selects acquisition candidate; EconData Core owns accepted factual resolution | Market intelligence may reason over competing evidence; must not change accepted values. |
| Rights vs acquisition vs access | Risk & Policy owns deterministic authorization; SourceOps owns source-specific binding/activation and enforces checks | Connector receives bounded capability; EconData rechecks before intake/publication/retrieval; Edge checks export authority; storage executes retention/deletion, never grants rights. |
| Transport retry vs generic scheduling | Source connector handles bounded in-call transport retry; SourceOps owns acquisition-job plan and durable source cursor; Agent Runtime owns generic scheduler/lease execution | No duplicate scheduler or persistent checkpoint in connector. Cursor advances only after canonical accepted publication. |
| Canonical data vs physical persistence | EconData Core owns semantic publication, quality, revision and PIT rules; Storage ports own physical atomicity and migrations | Same product initially, separate modules; no cross-product SQL. |
| Database vs backup operations | Storage owns backup/restore mechanism and integrity; Platform owns scheduling, monitoring and restore runbook | Platform calls typed ports and does not interpret records. |
| Cache vs rights | SourceOps/calling policy specifies allowed freshness/retention; Storage implements physical TTL/cache | No mandatory connector cache; deletion/revocation overrides normal retention. |
| Identity vs relationships | EconData owns canonical instrument/entity IDs and mappings; Temporal World Graph owns relationship assertions/history | Graph refers to canonical IDs, does not mint conflicting master identities. |
| Fact vs claim vs signal | EconData owns accepted observations; Research Exchange owns evidence-linked claims/theses; Market Intelligence owns domain signals; Graph owns typed relationship assertions | Each is a distinct versioned artifact, with source/lineage, uncertainty and validity. No automatic promotion from claim to fact. |
| Deterministic math vs model | Financial Math owns reusable numerical primitives; Forecast Lab/Strategy Lab own experiment method, assumptions and outputs | Portfolio Ledger owns actual accounting/valuation views, reuses math; no second return engine. |
| Research vs runtime | Research Exchange owns research objective, evidence sufficiency and thesis; Agent Runtime owns job execution and routing | Model outputs are candidates; no LLM authorization or direct data writes. |
| Signal vs thesis vs proposal | Market Intelligence owns signals; Research Exchange owns cross-domain thesis; Decision Journal owns portfolio proposal/alternatives | Risk & Policy independently vetoes; user authorization/choice applies where required. |
| Actual positions vs simulated positions | Portfolio Ledger owns private accounting; Strategy Lab owns simulated positions under experiment | No mixing real/paper/shadow or writing real positions from model results. |
| Portfolio exposure vs risk | Portfolio Ledger owns factual positions/NAV/exposure views; Risk & Policy owns limits, stress interpretation and veto | Proposal cannot approve itself. |
| Forecast outcome vs decision outcome vs meta learning | Forecast Lab owns forecast scoring; Decision Journal owns decision/outcome linkage; Governance owns cross-system learning/evaluation | Original forecast/decision never overwritten. |
| Alert trigger vs scheduling vs presentation | Domain owner defines semantic trigger; Agent Runtime schedules/dedupes dispatch; Edge owns subscription and presentation | Platform aggregates health; no duplicate alert semantics. |
| Outbox publication vs event transport | Each domain owns its event semantics and transaction; Storage implements atomic persistence; Agent Runtime owns generic delivery | Consumers dedupe; runtime never edits domain history. |
| Source repair vs model/strategy improvement | SourceOps detects and builds connector candidates; domain labs build their candidates; Governance owns independent promotion protocol | Risk & Policy still controls authority; current P1 independent repair review remains binding even before P7. |
| Authentication vs user gateway | Risk & Policy owns identity/grants/authorization semantics; Edge applies them at client boundary | Platform provisions secrets via approved mechanism; no gateway privilege escalation. |
| Audit vs domain journal | Domain products own immutable business events; Risk & Policy owns security decision semantics; Platform owns protected operational telemetry; Governance consumes authorized review evidence | No separate conflicting truth store or unredacted secret logs. |
| Execution vs accounting vs decision | Optional Distribution & Execution owns authorized order adapter; Ledger reconciles actuals; Decision Journal owns proposal and recorded authorization | No real execution enabled by core scope. |

## Dependency and data-flow rules

Compile-time dependency direction: foundational contracts and typed ports are depended on by adapters/domain products; application composition wires them; Edge calls composed authorized services. Avoid cycles and direct cross-product DB access. A runtime request can travel downward and a typed result return upward; this is not a reverse compile-time dependency. The following is a typical managed data/research flow, not a mandatory path through every layer:

```text
Client / Edge -> application composition -> SourceOps -> fetch-only connector -> provider
Provider -> connector -> authorized collector bridge -> EconData Core -> Storage ports
Accepted evidence / PIT view -> Financial Math / Graph / Market Intelligence / Research
Research & frozen evidence -> Forecast / Strategy Lab -> decision synthesis
Portfolio Ledger + current IPS + proposal -> independent Risk verdict -> Decision Journal
Released artifacts -> Edge -> user
```

Security/authority checks wrap every privileged boundary. Runtime schedules work using typed ports; Platform operates services; Governance reviews candidate promotion and rollback. Direct standalone fetch is possible without registry/database/AI installation, subject to actual lawful access; no direct unapproved source path inside InvestmentOS.

## Mapping to existing development phases (not a new sequence)

| Phase | Primary responsibility delivery |
|---|---|
| P0 | L00, L02 groundwork, L05 and L15 foundation |
| P1 | L01–L05 evidence data, initial L14 and L15 |
| P2 | L06–L08 research runtime, initial L09 packs |
| P3 | L08–L09 world intelligence and conditional source expansion |
| P4 | L10–L11 quantitative/scientific labs |
| P5 | L12–L13 accounting, decisions and independent risk |
| P6 | L07, L14–L15 continuous operation and client access |
| P7 | L16 governed evolution, conditional replacement/scale-out under L02/L04 |
| RD/EXT | L17, separately gated and optional |

## Existing-card coverage and verification

100 responsibility entries, 18 logical groups, 17 existing products. All 52 non-design-gate parent cards have at least one responsibility reference; design gates remain governed by the canonical register, not by the new IDs. The current card owner/version/status is unchanged. For traceability, below is the complete parent-card snapshot (including gates); references are not a second task queue.

| Card | Canonical product | Responsibility references |
|---|---|---|
| P0-D | platform | RESP-004 |
| P0-01 | platform | RESP-001, RESP-002, RESP-003, RESP-092 |
| P0-02 | risk-policy | RESP-031, RESP-032, RESP-033, RESP-036, RESP-037 |
| P0-03 | econ-data-core | RESP-008, RESP-011, RESP-012, RESP-013, RESP-033 |
| P0-04 | platform | RESP-029, RESP-088, RESP-090 |
| P0-05 | sourceops | RESP-014 |
| P1-D | econ-data-core | Existing design gate; no new responsibility assignment |
| P1-01 | econ-data-core | RESP-005, RESP-019, RESP-020 |
| P1-02 | econ-data-core | RESP-018, RESP-022, RESP-024, RESP-025, RESP-026, RESP-027 |
| P1-03 | econ-data-core | RESP-020, RESP-023, RESP-028 |
| P1-04 | insight-edge | RESP-083, RESP-084, RESP-085 |
| P1-05 | risk-policy | RESP-032, RESP-033, RESP-034, RESP-035, RESP-037 |
| P1-06 | sourceops | RESP-006, RESP-007, RESP-008, RESP-009, RESP-010, RESP-013, RESP-014, RESP-015, RESP-018, RESP-021, RESP-024 |
| P1-07 | econ-data-core | RESP-028, RESP-029, RESP-030 |
| P1-08 | sourceops | RESP-010, RESP-016, RESP-017, RESP-097 |
| P2-D | research-exchange | Existing design gate; no new responsibility assignment |
| P2-01 | agent-runtime | RESP-043, RESP-045, RESP-048 |
| P2-02 | financial-math | RESP-038, RESP-039, RESP-040, RESP-041, RESP-042 |
| P2-03 | agent-runtime | RESP-044, RESP-045, RESP-046 |
| P2-04 | research-exchange | RESP-049, RESP-050, RESP-051 |
| P2-05 | research-exchange | RESP-054 |
| P2-06 | market-intelligence | RESP-049, RESP-055 |
| P2-07 | research-exchange | RESP-052 |
| P3-D | market-intelligence | Existing design gate; no new responsibility assignment |
| P3-01 | market-intelligence | RESP-056 |
| P3-02 | market-intelligence | RESP-057 |
| P3-03 | temporal-world-graph | RESP-058 |
| P3-04 | market-intelligence | RESP-041, RESP-059 |
| P3-05 | research-exchange | RESP-012, RESP-051, RESP-060 |
| P3-06 | research-exchange | RESP-053, RESP-061 |
| P4-D | strategy-lab | Existing design gate; no new responsibility assignment |
| P4-01 | strategy-lab | RESP-067 |
| P4-02 | forecast-lab | RESP-062, RESP-063, RESP-066 |
| P4-03 | strategy-lab | RESP-068 |
| P4-04 | strategy-lab | RESP-069, RESP-070, RESP-094 |
| P4-05 | forecast-lab | RESP-064 |
| P4-06 | forecast-lab | RESP-065, RESP-066 |
| P4-07 | strategy-lab | RESP-069, RESP-071 |
| P5-D | portfolio-ledger | Existing design gate; no new responsibility assignment |
| P5-01 | portfolio-ledger | RESP-072, RESP-073, RESP-076 |
| P5-02 | risk-policy | RESP-079 |
| P5-03 | decision-journal | RESP-077, RESP-082 |
| P5-04 | risk-policy | RESP-078 |
| P5-05 | portfolio-ledger | RESP-074, RESP-075 |
| P5-06 | decision-journal | RESP-076, RESP-080, RESP-081, RESP-082 |
| P6-D | insight-edge | Existing design gate; no new responsibility assignment |
| P6-01 | agent-runtime | RESP-043, RESP-047, RESP-048 |
| P6-02 | insight-edge | RESP-083, RESP-084, RESP-085, RESP-086 |
| P6-03 | platform | RESP-088, RESP-089, RESP-090, RESP-091 |
| P6-04 | insight-edge | RESP-087 |
| P7-D | research-governance | Existing design gate; no new responsibility assignment |
| P7-01 | research-governance | RESP-093, RESP-096 |
| P7-02 | research-governance | RESP-017, RESP-094, RESP-096, RESP-097 |
| P7-03 | research-governance | RESP-095, RESP-096 |
| P7-04 | econ-data-core | RESP-030, RESP-091 |
| RD-D | economic-simulator | RESP-098 |
| RD-01 | economic-simulator | RESP-098 |
| RD-02 | economic-simulator | RESP-098 |
| EXT-D | distribution-execution | RESP-099, RESP-100 |
| EXT-01 | distribution-execution | RESP-099 |
| EXT-02 | distribution-execution | RESP-100 |
| EXT-03 | platform | RESP-092 |

Author checks performed when generating: unique responsibility IDs, valid layer and existing product references, valid canonical card references, coverage of every non-gate parent card. This inventory does not prove every detailed requirement/fixture or future design is complete, production-tested or independently approved. Later active-layer reviews must resolve concrete boundary conflicts against the actual exact contracts before coding; if a contract must change, update affected pins/briefs/fixtures and canonical register through existing change control. No new card, gate, runtime service, implementation status or release commitment added. No application code or live execution performed.
