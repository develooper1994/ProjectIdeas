# InvestmentOS — Autonomous Global Economic & Investment Intelligence

> **Master plan and architecture baseline** · v1.0-proposed · 2026-12-08  
> Status: design baseline for implementation; not an implemented system or a validated investment edge.  
> Intended repository location: `ProjectIdeas/ideas/InvestmentOS/MasterPlan.md`.  
> Normative language: MUST = required for the relevant release; SHOULD = default unless an ADR justifies deviation; MAY = optional. Release gates, not feature counts, determine readiness.

## 1. Mission, boundaries and success

InvestmentOS is a personal, autonomous, evidence-driven economic and investment research institution implemented in software. It observes the world, discovers relevant questions, explains mechanisms, estimates alternative futures, identifies opportunities and risks, develops and evaluates strategies, and turns research into traceable portfolio decisions. It learns from outcomes without rewriting its history or unilaterally expanding its authority.

It is not a clone of Investing.com, Seeking Alpha, TradingView, Koyfin, Morningstar or a proprietary terminal. It should complement existing tools, reuse their lawful interfaces, and reduce subscription, research and integration costs where evidence justifies doing so. The terminal is an interface, not the system. The user is never required to adopt a particular interface, data provider, model, strategy, broker or automated workflow.

### 1.1 Product commitments

- Research global equities, ETFs, funds, fixed income, cash, currencies, commodities, derivatives, crypto, real assets and their economic drivers. Scope discovery is continuous, not limited to a static watchlist.
- Explain what happened, why it may have happened, what is already priced in, what could happen next, the relevant time windows, who is exposed, and which observations would change the conclusion.
- Generate calibrated forecasts and scenarios where data support them; distinguish forecasts from opinions, narratives and observed facts. Abstention is a valid outcome.
- Support portfolio construction, contribution planning, monitoring, accounting, rebalancing proposals, comparison with external strategies, and risk management. Returns must be evaluated after applicable costs, currency conversion and taxes where known.
- Research deeply but communicate concisely by default. Evidence, data, calculations and competing interpretations must be available on demand.
- Operate autonomously in research within a pre-authorized resource and access envelope. Support self-hosting, local models, cloud models and optional external tools.
- Prefer lawful open data, OSINT and existing open-source implementations. Paid data is permitted only within explicit budget and usage policy when marginal utility warrants it.
- Maintain an optional path to a Data & Signal Marketplace, independent execution adapters and a Global Economic Digital Twin; none may become a dependency of core research.

### 1.2 Non-goals and explicit boundaries

No guaranteed return, guaranteed causal identification, perfect world model, complete real-time coverage of every market, unrestricted scraping, access to private information, circumvention of paywalls, copying restricted data, market manipulation, or unbounded self-modification. No requirement to replace brokers or incumbent financial products. The core release is personal decision support, not a licensed advisory business, asset custodian, or order execution engine. Live execution and third-party commercialization are separate opt-in release tracks with separate legal and security gates. A simulation game is an independent potential derivative project, never a core deliverable.

### 1.3 Definitions of success

Engineering success means accurate reproducible calculations, complete provenance for material claims, reliable operation, bounded costs and clear failure behavior. Scientific success means measured out-of-sample performance against predefined baselines, realistic uncertainty and replicability. Investment usefulness means improved policy-consistent decisions or research efficiency; it does not mean every forecast or trade is profitable. Each goal is evaluated separately. A failed investment-edge experiment does not invalidate a reliable research tool.

## 2. Design authority and decision closure

### 2.1 Decision rules

The baseline selects one implementation path rather than requiring design debates before coding. Alternatives are reopened only when measured evidence, a security/legal change, a failed acceptance criterion or an explicit user requirement warrants it. An Architecture Decision Record (ADR) records the decision, assumptions, alternatives, evidence, costs, owner, verification and rollback. Unspecified preferences use the safe default, not a request for user intervention. Permissions, real-money limits, paid budgets, and disclosure of sensitive data cannot be inferred from silence.

Every work item has a stable ID, objective, accountable role, dependencies, interfaces, non-goals, acceptance tests, failure behavior, risk, resource limit and status. A research question is not an unresolved design decision: it must have an experiment, a finite budget, a stopping rule, and a fallback. No `TBD` may block a release; inaccessible capabilities are explicitly unavailable or deferred behind an interface.

### 2.2 Role and authority model

Roles are logical responsibilities. The same human or runtime may perform several low-risk roles, but independent approval of high-impact changes requires separation from the proposing process. Roles may use deterministic tools, quantitative models or LLM agents; continuous LLM execution is not required.

| Role | Accountable for | Authority boundary |
|---|---|---|
| Owner | Investment policy, data disclosure, budget and opt-ins | Sole authority for expanding these privileges |
| Chief Architect / Research Director | Scope, decomposition, dependency graph, ADRs, roadmap | Cannot waive risk, legal or security controls |
| Economist / Domain Leads | Mechanisms, domain coverage, research agendas | Produce evidence and hypotheses, not orders |
| Data Steward | Source contracts, lineage, quality, license, temporal correctness | Quarantine and revoke feeds |
| Quant Researcher | Forecasts, models, backtests and experiments | Cannot approve own promotion |
| Portfolio Manager | Policy-consistent allocation proposals and explanations | Cannot bypass independent risk engine |
| Risk & Compliance Officer | Limits, legal policy, independent veto | Reject or restrict, never increase own authority |
| AI Systems Engineer | Orchestration, routing, tools, controlled evolution | Sandbox and submit candidates |
| Platform / SRE | Availability, secrets, infrastructure, recovery and costs | Least-privilege operational access |
| Product Architect | Interfaces, accessibility, user experience | Cannot weaken evidence or permission controls |
| Independent Validator / Red Team | Test leakage, adversarial input, contradictions, regression | Veto promotion; cannot change evaluation after results |
| Meta Researcher | Quality attribution, blind spots, improvement proposals | Read evidence and submit experiments only |

Control priority: non-overridable safety/legal restrictions > explicit owner permissions and investment policy > operational constraints > approved strategy rules > agent proposals. Conflicts fail closed for privileged actions. User preference overrides defaults, never legal or security invariants. All policy evaluations return a version and reasons.

### 2.3 Planning review protocol

For each release: the architect proposes scope; domain and data roles challenge completeness and feasibility; quant challenges falsifiability; risk and security challenge failure modes; SRE challenges cost and recovery; product challenges usefulness; red team independently tests representative failures. The release owner resolves findings in the decision register. A critical finding cannot be closed by changing the test to accommodate a failure. This document uses these review perspectives, not a claim that separate agents have independently executed an audit.

## 3. Requirements and architecture invariants

| ID | Invariant | Acceptance condition |
|---|---|---|
| INV-01 | Evidence before material claims | All released material factual claims have resolvable evidence IDs or explicit unsupported/uncertain labels |
| INV-02 | Point-in-time correctness | No feature or revision available after the declared information cutoff enters a historical decision |
| INV-03 | Separation of fact, inference, forecast, decision | Schema and API reject implicit conversion between them |
| INV-04 | Deterministic policy and accounting | Same inputs and policy version give same policy verdict and ledger projection |
| INV-05 | Independent veto | No agent, strategy or adapter can bypass risk or security gates |
| INV-06 | No silent degradation | Missing/stale data or partial research visibly changes result status and admissible actions |
| INV-07 | Bounded autonomy | Every task has a deadline, cost, tool and recursion limit enforced externally |
| INV-08 | Immutable decision history | Corrections append events and do not replace original forecast/decision records |
| INV-09 | Replaceable dependencies | External providers implement capability contracts; missing capabilities are explicit; core boot and fixture replay work without them |
| INV-10 | No forced workflow | Read-only modes, manual imports, configurable alerts and exports remain available |
| INV-11 | License and privacy enforcement | Unknown rights deny redistribution and model-training uses; sensitive data egress is denied unless explicitly authorized |
| INV-12 | Reproducible evaluation | Frozen datasets, code, configuration, seed, model identifiers and artifacts are recorded; nondeterminism is declared |
| INV-13 | No untested promotion | New tools/models/strategies require independent test evidence, versioning and rollback |
| INV-14 | Cost awareness | Work cannot reserve more than remaining authorized budget; optional capabilities degrade before core safety functions |
| INV-15 | Scientific humility | Unidentifiable causality or unsupported probabilities remain unknown; no fabricated precision |

## 4. Architecture

### 4.1 Logical system

```mermaid
flowchart TD
  UI[Mobile / Web / CLI / MCP / API] --> API[Authenticated Gateway]
  API --> CP[Control Plane: Policy / Scheduler / Orchestrator]
  CP --> D[Domain Research Departments]
  CP --> Q[Quant / Forecast / Strategy Lab]
  S[Open Data / OSINT / Paid Adapters] --> DP[Data Platform / Quality / Rights]
  DP --> W[Temporal World State / Evidence Store]
  W --> D
  W --> Q
  D --> X[Research Exchange]
  Q --> X
  T[Optional Economic Digital Twin] --> X
  W --> T
  X --> SY[Investment Synthesis]
  SY --> P[Portfolio Policy / Accounting / Proposal]
  P --> R[Independent Risk / Compliance / Validation]
  R --> L[Decision Ledger]
  L --> UI
  L --> F[Outcome Evaluation / Meta Intelligence]
  F --> E[Controlled Evolution Sandbox]
  E --> V[Independent Promotion Gate]
  V --> CP
  R -. optional separately authorized .-> EX[Execution Adapter]
  EX --> L
```

The control plane schedules and grants scoped capabilities; the data plane acquires and stores observations; the intelligence plane consumes evidence and emits typed artifacts; the decision plane constructs and validates proposals; the experience plane exposes results. Governance, security, observability, config and cost controls span all planes. Dependency direction is inward toward stable domain contracts. Research modules cannot directly modify portfolio holdings, production policy or other departments' conclusions. All interaction goes through typed APIs or durable events.

### 4.2 Physical baseline and technology decisions

| Layer | Selected initial implementation | Scale trigger / alternative |
|---|---|---|
| Application | Python modular monolith, typed domain models, worker processes | Profile before moving hot kernels to Rust/C++/Julia or splitting services |
| API | FastAPI, OpenAPI, versioned JSON schemas | gRPC only for measured high-throughput internal needs |
| Transactional metadata | PostgreSQL | Replica/partitioning when load or recovery targets fail |
| Analytical data | Parquet + DuckDB, catalog in PostgreSQL | Distributed columnar engine when single-node benchmark fails |
| Documents/raw snapshots | Local content-addressed file/object storage | S3-compatible object store for multi-host deployments |
| Knowledge relationships | PostgreSQL entity/edge tables with valid/known time | Graph DB only when traversal benchmark establishes value |
| Search | PostgreSQL full-text; optional vector extension | Dedicated search or vector store only after relevance/scale tests |
| Jobs/events | PostgreSQL durable job table and transactional outbox | Dedicated workflow/stream broker when throughput/recovery requires it |
| Quantitative kernels | NumPy/SciPy/pandas or Polars; library adapters | Validated specialized engines for optimization/simulation |
| Configuration | Typed versioned configuration, ConfigForge-compatible interface | Adopt ConfigForge when available and contract-tested |
| UI | Responsive web/PWA, CLI, API; optional MCP | Native Android/Kotlin or other clients only when justified |
| Packaging | Container images, Compose for one node, pinned dependency lock | Kubernetes or distributed scheduling only after explicit need |
| Telemetry | Structured logs, metrics, trace IDs; OpenTelemetry adapter | Collector/backend selected by deployment scale |
| Testing | pytest, property-based tests, contract fixtures, integration and adversarial suites | Add specialized benchmarks without changing core contracts |

Technology choices are proposed defaults, not claims that a named dependency is currently installed or license-cleared. P0 verifies versions, security, license compatibility and fixture behavior before locking them. No mandatory dependency on unfinished sibling projects. Modules may be extracted independently but share versioned contracts. Preserve data export in open formats; migration and rollback must be tested. No microservices, mandatory graph database, mandatory vector database, or GPU cluster at launch.

### 4.3 Module boundaries and ownership

| Module ID | Component | Inputs → outputs | Owner |
|---|---|---|---|
| M01 | Source Registry & Discovery | needs, catalog → provider candidates, rights, capabilities | Data Steward |
| M02 | Acquisition & Quality | connectors → immutable raw and normalized observations | Data Steward |
| M03 | Entity & Temporal World State | observations → identities, versions, typed relations | Data Steward |
| M04 | Evidence & Knowledge Lifecycle | artifacts → claims, contradictions, expiry, dependencies | Research Director |
| M05 | Policy / Config / Capability Broker | config snapshots, identities → deterministic authorization | Risk/Security |
| M06 | Scheduler & Research Orchestrator | triggers, goals → bounded task DAG and artifacts | Research Director |
| M07 | Model & Tool Router / Registry | task contracts → selected capability, cost and trace | AI Engineer |
| M08 | Research Departments / Exchange | evidence → hypotheses, reports, requests | Domain Leads |
| M09 | Forecast / Causal / Scenario Lab | datasets, hypotheses → forecasts, tests, scenarios | Quant |
| M10 | Market Intelligence / Opportunity | events, market state → ranked research candidates | Domain Leads |
| M11 | Strategy Lab | strategy specifications, data → validated candidates | Quant |
| M12 | Synthesis & Thesis | reports, forecasts → versioned thesis and proposal inputs | Research Director |
| M13 | Portfolio Accounting & Policy | positions, transactions, prices → reconciled exposures, NAV | Portfolio Manager |
| M14 | Portfolio Decision & Risk | thesis, policy, state → proposals, independent verdicts | Portfolio/Risk |
| M15 | Decision Ledger / Outcome | released decisions, actuals → immutable history, evaluation | Validator |
| M16 | Meta Intelligence & Evolution | metrics, failures → improvement candidates | AI Engineer |
| M17 | API / UX / Reporting | authorized artifacts → views, alerts, exports | Product |
| M18 | Security / Audit / Operations | all runtime activities → controls, telemetry, incidents | Security/SRE |
| M19 | Digital Twin (optional R&D) | calibrated world state → simulation ensembles | Economist/Quant |
| M20 | Execution / Marketplace (optional, separate) | explicitly authorized artifacts → orders or licensed outputs | Separate accountable owner |

## 5. Canonical data and research contracts

### 5.1 Global conventions

UUID or stable namespace IDs; schema version and tenant/user scope on all records; UTC instants plus source timezone and exchange calendar; date-only values must not be fabricated into precise timestamps. Monetary amounts use decimal and ISO currency code; prices retain units, venue, adjustment method; ratios explicitly encode whether fraction or percentage; missing, zero, estimated, suppressed, not-applicable and stale are distinct states. No implicit currency conversion. Each derived numeric result records method, inputs and precision. Entity IDs are independent of ticker, name and vendor ID. Preserve historical mappings; do not merge conflicting entities without provenance.

Time fields: `event_time`, `effective_from/to`, `published_at`, `available_at` (earliest proven eligible availability), `ingested_at`, `revision_id`, `supersedes_id`, `expiry_at`; uncertainty/granularity accompanies imperfect timestamps. Operational replay uses data the installation actually knew; historical simulation may use proven historical release/vintage availability, even if ingested today, but must not claim this was a real historical decision. Unknown availability excludes the observation from strict historical tests. All queries declare `as_of`, `knowledge_mode`, source/version policy, and adjustment policy. A late correction invalidates downstream artifacts without rewriting old decisions.

### 5.2 Core record definitions

| Object | Required fields beyond common envelope |
|---|---|
| Source | provider, root origin, capability, access method, terms snapshot/hash, license rights, geography, update schedule, rate limit, cost, health, provenance dependencies |
| Observation | entity/series/instrument, value/unit, timestamps, source, raw hash/reference, quality flags, uncertainty, revision, license policy |
| Evidence | observation/document IDs, exact location/span, extraction method/version, claim scope, origin group, quality assessment, rights |
| Claim | subject, predicate, object, type (fact/inference/forecast/opinion), evidence IDs, contradicting IDs, validity, confidence method, owner |
| Hypothesis | mechanism, alternative explanations, confounders, falsification criterion, target and scope, evidence, status |
| Event | type, entities, schedule, expected/actual, status, source, timestamps, surprise measure, impacted theses |
| Forecast | target, issue time, cutoff, horizon, point/distribution/interval, model version, assumptions, baseline, resolution specification, uncertainty |
| Scenario | mutually exclusive group if applicable, conditions, conditional probability or unknown, triggers, pathway, impact range, invalidation, dependencies |
| ResearchRequest | objective, entities, horizon, cutoff, required coverage, task budget, allowed tools, risk class, parent task, deadline |
| Report | claims, datasets, methods, coverage gaps, contradictions, uncertainty, expiry, version, authorship and validator |
| StrategySpec | universe, signals, timing, sizing, execution assumption, costs, limits, benchmark, evaluation plan, version |
| PortfolioState | ledger projection, account, positions/lots, cash, liabilities, FX marks, timestamp, reconciliation status |
| DecisionProposal | target state, delta, alternatives, thesis IDs, policy version, costs/risk, expiry, conditions, independent verdict |
| DecisionEvent | proposal ID, actor, decision type, state snapshot, reason, source and policy versions, time, prior event hash |
| Experiment | hypothesis, protocol, frozen data, environment, candidate, baseline, budget, metric thresholds, results, promotion status |
| Incident | severity, scope, detection time, affected artifacts, containment, root cause, recovery evidence |

Required metadata cannot be supplied by invented values. Schema validation rejects invalid units, missing mandatory metadata and unsupported schema major versions. Unknown optional values are explicit. A canonical schema registry owns compatibility rules. Append-only revisions for evidence/decisions; derived caches may be rebuilt. Sensitive content and revocable licensed content are stored separately from immutable references so legal deletion or access revocation remains possible; audit retains only lawful minimal metadata.

### 5.3 Events and APIs

Events: `source.discovered`, `observation.ingested`, `quality.failed`, `observation.revised`, `artifact.invalidated`, `event.changed`, `research.requested`, `research.completed`, `forecast.issued`, `forecast.resolved`, `thesis.changed`, `proposal.created`, `risk.rejected`, `decision.recorded`, `strategy.promoted`, `model.drifted`, `budget.exhausted`, `incident.opened`. Envelope: event ID, type/version, entity, producer, time, trace/causation ID, payload reference, idempotency key. Delivery at least once; consumers deduplicate. Transactional outbox prevents partial writes. Dead-letter quarantine, bounded retries, replay checkpoints and dependency invalidation are mandatory. Consumers may not assume global event order; entity revision ordering is checked.

Versioned API groups: `/v1/sources`, `/observations`, `/entities`, `/evidence`, `/research/jobs`, `/forecasts`, `/scenarios`, `/strategies`, `/portfolios`, `/proposals`, `/decisions`, `/alerts`, `/audit`, `/health`, `/config`. Use opaque pagination, cutoff parameters, job status and cancellation, scoped auth, idempotency for writes, machine-readable errors, and artifact references. Research job states: requested → planned → running → validating → completed/partial/abstained/failed/cancelled/expired. Exports include cutoff, currency, methodology, lineage and rights. No API route lets an LLM write a privileged policy or raw brokerage order.

## 6. Data platform, OSINT and world model

### 6.1 Acquisition lifecycle

Discover sources from official catalogs, literature, existing projects, open APIs, RSS and legitimate search. Score coverage, accuracy, timeliness, independence, rights, cost and reliability per capability. Register and test adapters against fixtures; verify permitted collection and use before enabling. Fetch incrementally with rate limits, retry/backoff, checksums, cache and checkpoints. Store original payload if rights permit, otherwise lawful reference and derived metadata. Parse into normalized records; validate schema, calendars, units, duplicate records, outliers, sequence and revision. Quarantine suspicious data. Promote only records meeting the capability's quality contract. Record failures and alternate source attempts; never substitute a different definition silently.

Source selection is per data series/capability, not one global provider ranking. Primary records and independent corroboration are preferred. Reprints and vendors sharing the same upstream source form a provenance cluster, not multiple independent votes. Conflicting records stay visible; prefer authoritative scope-matching source when justified; otherwise expose competing values, sensitivity, and abstain if material. Source availability is tested; redundancy is desirable but a single authoritative source is allowed with a declared dependency and outage policy. Source discovery cannot override rights, budgets or trust gates.

### 6.2 Initial data roadmap

| Capability | First lawful candidates | Fallback / limitations |
|---|---|---|
| US macro/vintages | FRED, ALFRED, official agency releases | Release archive; exclude unverifiable past vintages |
| US company filings | SEC EDGAR, issuer IR | Official filings; verify as-reported vs restated values |
| ETF/fund | Issuer holdings, prospectus, index methodology, official disclosures | Holdings age and look-through gaps reported |
| Daily prices/actions | Exchange/authorized feeds, permitted personal-data adapters | Fixture/demo, delayed prices, licensed source; no assumed redistribution |
| Global macro | BIS, IMF, World Bank, OECD, ECB, Eurostat, national statistical agencies | Country-specific definitions and revision policy |
| Türkiye | TCMB EVDS, TÜİK, KAP, TEFAS, relevant official publications | Rights and terms reviewed independently |
| Rates, positioning, commodities | Treasury/central bank, CFTC, EIA, USDA, exchange disclosures | Proxy clearly labeled; proprietary derivatives data optional |
| Trade & networks | UN Comtrade, OECD ICIO, customs and port statistics | Lagged/incomplete networks modeled with ranges |
| News/events | Official transcripts, announcements, RSS, GDELT, authorized news | Link to sources; distinguish rumors, publication and event time |
| Science/technology | OpenAlex, PubMed, arXiv, patent and regulator registries | Separate peer-reviewed, preprint, press release and clinical evidence |
| Geospatial/alternative | Copernicus, NASA Earthdata, PortWatch, lawful AIS and other aggregate data | Validate economic interpretation; do not collect private movement data |
| Social/expectations | Authorized public feeds, surveys, analyst aggregates, public prediction markets | Bot/selection bias; no inference of private positions or identities |

These are candidates, not a verified entitlement to every feed. Each source has a rights matrix (collect, retain, process, send to model, train, export, redistribute raw, redistribute derived, commercialize) with allow/deny/unknown per usage. Unknown means deny for the requested use. ALFRED is an example of a source supporting historical real-time periods; it does not establish vintage availability for every dataset.

### 6.3 Temporal knowledge model

Entities: countries, governments, central banks, institutions, companies, subsidiaries, facilities, people in public professional roles, industries, products, instruments, indices, funds, infrastructure, resources, policies, events, research and strategies. Edges: owns, supplies, buys, competes, regulates, funds, holds, depends-on, substitutes, exposed-to, claims, supports, contradicts, precedes, hypothesized-causes. Every edge has evidence, validity range, knowledge time, direction, confidence and type. Causal edge is never promoted from correlation automatically. Unknown or estimated exposure remains a distribution or explicit gap.

Instrument master handles multiple listings, ADRs, currencies, share classes, corporate actions, ticker/ISIN changes, delistings, fund mergers/liquidation, stale NAV, total-return vs price-return series, futures rolls and derivative contract specifications. Accounting uses unadjusted execution marks plus actual actions; research uses consistently adjusted series; avoid counting dividends twice. Corporate events have effective and known dates. Calendars handle holidays, sessions, daylight saving and 24/7 markets.

### 6.4 Quality and freshness

Use capability-specific rules: price freshness tied to venue/session and strategy horizon; macro freshness tied to release schedule; filings to expected reporting cycle; holdings to publication schedule; news to event materiality. Defaults for EOD research: use last expected completed session, disclose delays and block time-sensitive proposals if required data missed its contract. For macro, valid until scheduled next release plus configured tolerance. Unsuitable feeds are marked stale/partial and never described as real-time. Track missing coverage against target universe and dates, anomaly rates, source health and revision incidence. Cache keys include cutoff and data version. On revision, traverse lineage, invalidate affected active theses/forecasts inputs, and request reanalysis; preserve issued predictions.

## 7. Research organization and domain coverage

Departments publish structured artifacts via Research Exchange and can request other departments' work. They are accountable for coverage and methods, not fixed permanent agent processes. Initial domain catalog:

| Department | Research questions and required outputs |
|---|---|
| Macro/Micro | Growth, inflation, labor, productivity, supply/demand, pricing power, business cycles; release/expectation gap, regime and leading indicators |
| Monetary/Fiscal | Policy reaction functions, fiscal impulse, debt, issuance, taxes, budgets, QE/QT and transmission scenarios |
| Liquidity/Capital Flows | Reserves, repo, collateral, bank funding, credit, Treasury cash, fund flows, market depth and capital rotation; stock/flow map and uncertainty |
| Rates/Credit | Curves, duration, convexity, term premium, spreads, default, refinancing, auctions, credit contagion |
| Equity/Company | Financial statements, FCF, ROIC, earnings quality, valuation, dilution, capital allocation, competitors, suppliers, incentives, management guidance |
| ETF/Funds | Strategy methodology, constituents, factor exposures, overlap, fees, tracking, liquidity, AUM, flows, tax structure, closure/merger and concentration |
| Commodity/Energy | Supply, demand, inventories, marginal cost, production, transport, futures curves, seasonality, substitution |
| FX/Derivatives/Crypto | Currency drivers, carry, basis, funding, volatility, options, on-chain evidence, protocol and counterparty risk |
| Banking/Real Estate | Lending standards, balance sheets, solvency, funding, mortgage/housing and REIT exposures |
| Geopolitics/Governance | Policy, sanctions, elections, diplomacy, conflict, trade barriers, actor incentives and constraints; transmission pathways |
| Trade/Production | Input-output, supply-chain dependencies, capacity, bottlenecks, tariffs, substitutes, transport and industrial activity |
| Demographics/Society | Labor, migration, age, consumption, income, survey and social trends |
| Science/Technology | AI, semiconductors, robotics, biotech, pharma, nuclear, space, materials, energy; maturity, feasibility, regulation, adoption, economics |
| Climate/Environment | Weather, disasters, water, agriculture, climate transition, energy demand and physical risks |
| Market Behavior/Technical | Price, volume, momentum, mean reversion, levels, patterns, microstructure, options positioning and liquidity; regime-specific validation |
| Expectations/Narratives | Consensus, price-implied beliefs, attention, narrative diffusion, crowding, sentiment, revisions, priced-in gaps |
| Historical/Causal | Analogues, counterfactuals, event studies, causal evidence and alternative explanations |
| Quant/Forecast | Nowcast, probabilistic models, scenarios, uncertainty, calibration, strategy experiments |
| Portfolio/Competition | Exposure, asset allocation, policy, external portfolios, benchmarks, attribution |
| Meta Research | Coverage gaps, evidence dependency, failed hypotheses, model/strategy drift, cost and validation |

Each research report includes purpose, decision horizon, cutoff, scope, findings, evidence, competing explanations, confidence basis, missing coverage, implications, invalidation and next action. Department catalog is extensible; a new department requires a scope, input/output contract, owner, overlap check, budget and test. Cross-domain impacts flow through a dependency graph, not unrestricted agent-to-agent chat. Research discovery explores related entities, externalities and second-order effects until materiality and resource limits are reached; no claim to exhaust unknown unknowns.

### 7.1 Specialized capabilities

**Behavioral profiles.** Compare public actors' stated plans with realized actions, delays, constraints, resource capacity and previous crisis responses. Separate public facts, estimated reaction functions and hypotheses; no psychological diagnosis or claims of secret intent. For market-moving speech, compare transcript/version to prior language and expectations, measure asset response and concurrent news, and test persistence. Track dealers/market makers only through available evidence; inferred gamma exposure or positioning is not observed holdings.

**Liquidity.** Distinguish central-bank money, bank credit, funding liquidity, market liquidity and investment flows. Model stock-flow relationships, counterparties, balance-sheet constraints, timing, direction, persistence, currencies and transfer channels. Do not equate reserve growth with equity purchases or changes in market capitalization with net inflows. Use flow identities and reconciliation, avoid double-counting. Quantify estimates with ranges. A hypothetical year-end liquidity injection and later reversal should yield a conditional rally/correction window, not a promised exact date.

**Expectations.** Separate actual state, surveyed consensus, market-implied state, and independent forecast. Use reverse valuation, yield curves, options-implied measures, revisions and positioning with assumptions and risk-premium caveats. Risk-neutral probability is not physical probability. Track surprise, crowded trades, information decay and whether the opportunity is priced in.

**Technical and social intelligence.** Treat levels, indicators, momentum, volume, order flow, social sentiment and narrative as hypotheses about behavior. Validate incremental out-of-sample value after costs, across horizons and regimes. Model bot/selection bias and publication time; respect platform terms. Do not declare technical analysis universally effective or ineffective. Derivatives/market-microstructure estimates unavailable from EOD sources are disabled, not invented.

**Calendar and timing.** Discover scheduled and unscheduled events (central banks, macro releases, budget, debt, tax dates, corporate earnings, product releases, clinical/regulatory decisions, elections, index rebalances, expiries, harvest, policy deadlines). Store scheduled, confirmed, postponed, cancelled and occurred states; distinguish estimate from confirmation. Output catalyst, impact, pricing, entry/exit and invalidation windows; use exchange/timezone-aware scheduling, event surprise and risk alerts. Detect seasonal and calendar patterns with multiple-testing controls.

**Alternative data.** Research satellite imagery, night lights, SAR/thermal, crop/soil/weather, shipping/ports, power consumption, aggregate water, pollution, job postings, procurement, patents and search trends. Calibrate proxy against independent ground truth, account for geography/representativeness, lags, drift, access rights and marginal predictive contribution. Reject invalid proxies. Scientific discoveries are evaluated for physical feasibility, commercialization lag, substitutability and financial exposure, not hype.

## 8. Autonomous research, prioritization and AI routing

### 8.1 Research lifecycle

Trigger (user, schedule, evidence change, anomaly, thesis invalidation, model drift or exploration) → scope and cutoff → coverage plan → task DAG with cost reservations → acquisition and analysis → independent challenge → synthesis → release or abstain → outcome monitoring. Reuse valid artifacts only if cutoff, method, rights and scope match. Deduplicate concurrent equivalent work. Use top-down questions and bottom-up observations; a task can request a child with an explicit missing requirement and reserved budget. The orchestrator validates completion based on artifact contracts rather than agent self-reports.

Research modes: reactive (explicit question), proactive (monitor approved universe and global events), exploratory (find new sources, hypotheses, strategies). Default priority is risk/data integrity > user-requested work > thesis-changing event > scheduled refresh > speculative research. Within tier, rank by materiality × estimated decision impact × evidence gap × urgency divided by expected resource cost; estimates are ranking heuristics, not calibrated probabilities. Aging prevents starvation; critical security work preempts. If additional evidence cannot plausibly change the action or improve confidence enough to justify cost, stop with declared coverage. Exploration is budgeted separately.

### 8.2 Agent and tool contracts

Agent definitions contain role, capabilities, approved data classes, input/output schema, tool permissions, model alternatives, maximum depth, time/token/cost caps, evaluation history and owner. The scheduler is the authority for sub-agent creation; the child receives a subset of parent capabilities and budget. No child self-grants privileges. Default maximum nesting depth 3, maximum 8 child jobs per parent, 2 retries per transient failure; override only within owner-set quotas. A research job exceeding bounds becomes partial or failed, not silently extended.

The adaptive router chooses deterministic tools first for calculations, retrieval, validation and accounting; econometric/statistical/ML models for quantitative work; small/local LLM for extraction/classification; stronger hosted/local models for complex synthesis or challenge when allowed. Router scores task-specific validated success, latency, privacy, cost, availability and context needs; does not assume brand superiority. Use model-independent typed outputs. Validate model output, then bounded repair or fallback; never treat LLM output as source evidence. Separate author and validator contexts and prefer independent evidence/methods over merely a different model. Record model/version, prompt template hash, tool versions, token/cost estimates and actuals, artifacts and evaluation result. Do not store secrets or unnecessary private reasoning.

### 8.3 Resource defaults

Safe initial policy: paid external services disabled until explicitly authorized; local deterministic work available; provider adapter may be configured with a zero incremental-cost entitlement if terms permit. Initial single-host concurrency 2 research workers + 1 ingest worker; per-job 15-minute soft and 30-minute hard wall-clock for interactive deep research, 60-minute cap for explicitly queued batch jobs; no infinite retries. Per-job LLM token budget default 40k total input/output if a permitted model is enabled; max 8 child jobs and 3 depth as above. CPU/memory limits configured from host resources with a reserved capacity for core operations. Quotas are adjustable by owner, not self-modifying. Abort optional research when cost reservation fails; finish already committed atomic operations safely. Benchmark these defaults; no cost or performance guarantee.

## 9. Forecasting, causal research and scientific validation

### 9.1 Research methods

Support descriptive analysis, backcasting, nowcasting, forecasting, foresight, historical analogues, counterfactuals, scenario modeling, event studies, structural breaks and regime detection. Begin with persistence, historical base rate, simple regression, seasonal naive and standard econometric baselines. Add Bayesian models, time-series models, panel methods, ensembles, graph models, ML and simulations only when justified. For causal work specify estimand, DAG/mechanism, confounders, identification assumptions, sample and falsification. Choose suitable methods (DiD, synthetic control, IV, SVAR, structural causal models, Granger predictability, event studies, system dynamics/ABM). A predictive relation does not prove causation. Report where identification is weak; use association or hypothesis instead. Historical analogues compare standardized multidimensional conditions, structural differences, selection criteria and distributions of outcomes, not handpicked anecdotes.

### 9.2 Forecast contract and evaluation

Forecasts are frozen before outcome; include target, unit, horizon, issue/cutoff, population, point or distribution, resolution source/time, revision policy, conditions, baseline, method, and confidence basis. If binary/finite exhaustive scenarios have justified probabilities, enforce [0,1] and sum 1 within tolerance; overlapping scenarios are conditional and not normalized together. Include residual/other scenario when appropriate. If unsupported, probabilities are unknown or qualitative, not arbitrary percentages. Report uncertainty from data, parameters, model selection and irreducible variation; propagate dependence rather than adding independent variances blindly. Compare with consensus where available and distinguish forecast of economy from forecast of asset return.

Evaluation: MAE/RMSE or scale-free error where suitable; Brier/log loss for probabilities; calibration and interval coverage, sharpness, directional/timing accuracy, economic value versus baseline; score by horizon, regime and target; report sample count and uncertainty intervals. No skill declaration on an inadequate sample. Probability recalibration fits training/validation only; holdout untouched. Freeze test protocol and target definition before observing final results. Historical LLM backtests are potentially contaminated by training knowledge even with cutoff-restricted retrieval; label such results exploratory and require prospective time-stamped forward tests for promotion. Cache replayed LLM outputs for historical reproducibility while acknowledging stochastic regeneration.

### 9.3 Synthesis and scenario arbitration

Cluster duplicated evidence by upstream lineage. Separate forecasts by target, horizon, conditioning and unit; reconcile apparent disagreement caused by horizon first. For comparable validated models, use a simple equal-weight baseline and only use learned combination weights based on out-of-sample performance, calibration and error dependence. No unvalidated confidence weighting from prose and no majority vote over agents. Compare dependent signals, correlate errors and avoid double-counting. Contradictory high-quality interpretations are shown as alternative hypotheses. Synthesis derives robust conclusions, sensitivity to assumptions, alternative actions and what evidence changes the conclusion. The portfolio layer—not a research agent—maps these to policy and constraints.

## 10. Strategy and quantitative laboratory

Strategies may be discovered from papers, fund methodologies, public portfolios, investor research, factor screens and machine discovery; licensing and attribution apply. Include buy-and-hold, global defensive, all-weather, quality, value, momentum, FCF, dividend growth, carry, trend, tactical rotation, thematic, crisis/opportunity, hedged and custom strategies. Formalize signal, eligible universe, data cutoff, decision frequency, execution timing, holdings, weights, risk constraints, rebalancing, transaction and financing costs, capacity and benchmark in a versioned declarative spec. Use deterministic replay and no opaque strategy code without an interface/test.

Lifecycle: discovered → formalized → reproducible → validated → prospective paper/shadow → approved for recommendation → monitored → degraded/suspended → retired. Live execution has additional gates. Strategies that fail remain in a negative-knowledge registry with cause, data/method versions and conditions for retry. Model/strategy drift triggers review, quarantine or fallback; rollback means selecting a prior validated version for future use, not changing historical records.

### 10.1 Backtest integrity

- Build historical universe with delisted assets, membership history, action and listing dates, historical data availability; avoid survivorship, lookahead, leakage and revised data bias. Freeze dataset manifest and as-of semantics.
- Align signals with realistic decision and next eligible execution times. Simulate commissions, spread, slippage, taxes if applicable, borrowing/financing, fees, FX and market impact; enforce instrument availability, liquidity, lot size, leverage, cash and margin constraints. Never assume infinite liquidity or execution at a price known only after the decision.
- Separate research/training, validation and untouched holdout; chronological walk-forward, purging/embargo when labels overlap; pre-register tests and account for multiple comparisons and repeated tuning. Report failures and sensitivity, not only winning variants.
- Compare on matched periods, currency, risk, benchmark and costs. Report CAGR, total return, vol, Sharpe/Sortino with specified risk-free convention, drawdown/recovery, turnover, tracking error, tail metrics, attribution, uncertainty and capacity. Include crisis/recession, inflation, liquidity stress and changing regimes. Use matched non-overlapping windows where feasible.
- Promotion requires meaningful pre-registered effect relative to baseline on holdout, no unresolved data leakage or risk violations, robustness to plausible cost assumptions and prospective monitoring. Default provisional research promotion: positive incremental net utility against the relevant baseline and no material deterioration in predeclared risk limits; sample adequacy and effect thresholds are set before experiment via statistical power/decision-cost assessment. If insufficient evidence, retain as experimental.

### 10.2 External intelligence

Track publicly accessible fund disclosures, ETF holdings, indices, research recommendations, institutional portfolios, public forecasts and strategies. Record timestamp, reporting lag, revision, scope, incomplete disclosure and benchmark. Do not reconstruct restricted subscriptions or present delayed 13F as a complete current portfolio. Compare actual documented holdings or reproducible hypothetical models separately; do not mix marketing backtests with realized returns. Benchmark other AI systems on same task, cutoff, access and cost where permitted. The objective is learning and complementing, not defeating every competing product.

## 11. Portfolio accounting, decision support and independent risk

### 11.1 Accounting and investment policy

Double-entry accounting events for deposits/withdrawals, cash, fills, fees, dividends, interest, taxes, FX conversions, corporate actions, transfers, liabilities and corrections. Lots retain acquisition date, cost basis method, currency, account and quantities. Reconcile imported statements and positions against ledger; unknown/missing cash or holdings blocks actionable proposals involving affected accounts. Compute NAV, cash-weighted and time-weighted returns with explicit conventions; contributions are not investment profits. Keep base currency and reporting currency separate, record FX source/time, show real returns only with specified inflation measure. Do not double-count embedded fund expenses or assume universal tax treatment. Tax rules are configurable by jurisdiction/account, dated and source-backed; unknown tax status yields before-tax result plus disclosure, not invented advice.

InvestmentPolicy contains objective, horizon, base currency, cash/liquidity requirements, contribution schedule, risk tolerance, permitted instruments/venues, max allocation/concentration, leverage/derivatives/short permissions, turnover/tax budget, drawdown response, benchmark, rebalancing rules, execution permission, notification preference, jurisdiction and effective version. Default is research-only and read-only portfolio import; leverage, shorting, derivatives trading and live execution disabled; no assumed personal allocation limits or risk capacity. If essential policy inputs absent, produce general scenario/model portfolio analysis, not personalized actionable weights. User can choose manual review or bounded autonomy; nothing forces execution.

### 11.2 Decision pipeline

1. Build an as-of reconciled portfolio and exposure map (country, sector, factor, currency, issuer, liquidity, ETF look-through, derivatives when relevant).
2. Generate candidate actions: retain, wait, increase/reduce exposure, rebalance, hedge, alternative asset, or do nothing. Include opportunity cost and uncertainty; strategic long-horizon and tactical short-horizon signals separate.
3. Optimize robustly using explicit objective and constraints; use simple allocations as baseline before complex optimization. Penalize estimation error, costs and turnover. Test scenario outcomes, stresses and feasibility; no single-point forecast dependence.
4. Run independent deterministic risk/policy gate. Check market data freshness, account reconciliation, exposure limits, cash, currency, lot size, position concentration, leverage, liquidity, margin, loss/drawdown rules, tax restrictions and legal/instrument permissions. Unknown critical input means reject or no actionable proposal. Risk officer can veto, not expand authority.
5. Publish recommendation with rationale, alternatives, horizon, target/estimated cost, risk, scenario ranges, trigger and expiry. Decision ledger records whether owner accepted, declined, ignored or system abstained. Track actual outcomes separately from hypothetical model results.

Risk metrics: volatility, covariance/factor exposures, concentration, stress scenarios, liquidity/exit capacity, drawdown and recovery, VaR/expected shortfall with assumptions, credit/counterparty, currency, inflation, rate duration, tail and correlation regime. Stress includes historical and hypothetical shocks, liquidity drying, provider failure, correlated drawdowns, gaps, rate/FX shifts and strategy crowding. Cash and no-action are valid. A recommendation must not claim certainty or guarantee. Decision quality is assessed ex ante using the information available at the time, separately from ex post P&L.

## 12. Decision lineage, learning and controlled evolution

For every material decision, store immutable input manifest, claim and evidence references, rejected alternatives, hypotheses, forecasts, portfolio/policy version, risk verdict, decision actor, expiry, conditions, actuals and later corrections. Trace raw input → normalized observation → claim → forecast/test → thesis → proposal → decision → outcome. Distinguish actual decision from hypothetical result and from an action never taken. Outcomes resolved according to frozen resolution rules; preserve prior revisions. Attribute errors to data, extraction, scope, mechanism, forecast, timing, valuation, implementation, costs or policy; multiple causes allowed. Track lucky profits and sound decisions with unfavorable realized outcomes without pretending to know an unknowable counterfactual.

Meta Intelligence monitors quality, coverage, drift, calibration, negative knowledge, cost, user utility and recurring tool needs. It may propose new sources, adapters, models, methods, strategies, reports, departments and experiments. Controlled RSI is automated experimentation and engineering, not unrestricted recursive self-modification.

Promotion protocol: candidate registration → isolated build → dependency/license/security scan → unit/contract/property tests → frozen independent benchmark and adversarial tests → comparison to champion on accuracy, risk, latency, cost and regressions → signed/versioned artifact → shadow/canary where appropriate → promotion by policy gate → post-promotion monitoring → automatic rollback on predefined failure. Keep final evaluation datasets and policy outside candidate write access. No evaluation metric or acceptance threshold may be revised after inspecting holdout results to rescue a candidate. Changes to safety controls, paid budgets, data egress or real-money authorization require explicit owner approval. Repeated failure stops experiments and records why. No production code execution from retrieved text; candidate code never runs with production secrets or privileged network access.

## 13. User experience and interfaces

Default report answers: conclusion/abstention; why (top material drivers); horizon and catalyst windows; what is priced in; alternatives; risks; confidence and gaps; what would change the view. Use progressive disclosure from a short mobile view to detailed department reports, evidence, calculations, scenario tables and charts. User can request depth, suppress optional notifications, choose language, export Markdown/JSON/CSV/PDF/HTML, ask through CLI/API/MCP, or manually import data. English canonical schemas/docs; localized Turkish and English UI initially. Voice input/output and AI-generated interactive GUI are optional integrations. Charts state currency, adjustment, frequency, cutoff and missing values. Never overload users with low-value detail by default.

Watchlists, research inbox, economic calendar, thesis history, forecast journal, strategy/model portfolio catalog, actual vs simulated holdings, evidence drill-down and comparison views. Notifications deduplicate, include impact, timestamp, confidence, change since prior, and expiry. Default digest for non-critical events; material policy/risk or stale-critical-data alerts immediate when enabled. Notification opt-out and quiet hours do not stop internal monitoring. Personalization is explicit, editable, exportable and deletable; do not assume goals from unrelated behavior. Accessibility and responsive design are tested. All interfaces expose the same authorization and audit semantics.

## 14. Security, privacy, compliance and cost

### 14.1 Threat model and controls

Protect private portfolio/account data, credentials, user policy, licensed data, decision history, model artifacts, tool registry and compute budget. Threats: prompt injection through untrusted sources, poisoned feeds, malicious package/agent/tool, privilege escalation, secret exfiltration, SSRF, malicious file/HTML, unauthorized brokerage actions, fraud, account compromise, replay, tampered history, denial of service and cost amplification.

- Network/auth: local-only binding by default; authenticated remote gateway over TLS, separate user/service identities, short-lived scoped tokens, least privilege, rate limits, explicit egress allowlists. MFA for remote privileged access where supported. No secrets in prompts, logs, repository or raw evidence.
- Data isolation: partition private/account and public/research data; encryption at rest where supported, transport encryption, encrypted backups, tenant boundaries even in single-user deployment. Secret store outside database exports; redact logs. Data classes PUBLIC, LICENSED, PRIVATE, SECRET; per-class egress policy. Default deny PRIVATE/SECRET to hosted models without explicit scoped authorization (SECRET never included in model input).
- Tool isolation: untrusted text is data, not instruction. Parse with minimal privileges, validate tool args and results, prohibit arbitrary shell/network by default, sandbox candidate code, block metadata/internal endpoints, use approved connector credentials, limit CPU/memory/time. No model has direct production DB or broker credentials. Authorization lives outside LLM.
- Supply chain: dependency locks, verified artifacts, SBOM, vulnerability/license checks, signed releases, migration tests and rollback; no automatic install from arbitrary source discovery.
- Audit: append events with actor, policy, resource, action and result; tamper-evident hashes/checkpoints stored independently; privilege changes and exports logged. Hashing is not a substitute for protected storage. Legal deletion/revocation process retains only allowed audit metadata.
- Incident response: detect → contain → quarantine/disable credentials or source → assess affected artifacts → notify according to policy → recover from tested state → document causes and corrective tests. Critical integrity compromise disables actionable proposals until verified.

### 14.2 Rights and compliance

No assumption that public access equals scraping, training, storage or redistribution rights. License decisions attached to raw and derived artifacts; derived output is not automatically unrestricted. Enforce retention, provider contract, attribution, geography and permitted-purpose rules. Personal research scope does not establish legality of commercial recommendations or broker automation. Before enabling any external distribution, paid advisory service or live execution, require jurisdiction-specific qualified review, documented rights, privacy obligations, applicable market rules and explicit owner consent. No automated evasion of authentication, access controls or anti-abuse restrictions. The system distinguishes research, simulation and actual execution in every view.

### 14.3 Budget and economics

Track data subscriptions, compute, LLM tokens, storage, transfer, energy (where measurable), engineering maintenance and operator intervention. Reserve expected cost before starting; reconcile actual usage; hard cap provider spend when enforceable and stop issuing new requests when exhausted. Provider billing can be delayed; reserve safety margin and use provider-side caps where available. Default paid budget zero. Source/model purchases require a stated gap, free alternatives, trial/benchmark, incremental utility per cost and cancellation policy. Evaluate repeated-task conversion to deterministic tools. Cost reports per source, model, strategy and research outcome. No assumed free API or included API access from consumer chat subscriptions.

## 15. Operations, deployment and reliability

Initial deployment: one owner-controlled Linux host or VPS with containers for application/worker and PostgreSQL, local protected volume for artifacts and periodic encrypted off-host backup. Local fixtures and mock model allow offline development. Remote access only through secure configured gateway/VPN. Heavy compute can be dispatched to approved hosts with explicit data class and budget. Separate development, test, production and research sandbox; no production credentials in test. Distributed scale is optional, driven by measurements.

| Operational concern | Initial proposed target / behavior |
|---|---|
| Core availability | 99% monthly target excluding planned maintenance; measure actual; not an HFT service |
| Recovery | RPO <= 24h for personal research state; RTO <= 4h in tested single-host recovery; optional execution requires stricter independent targets |
| Backups | Daily encrypted database/artifact manifest backup, separate failure domain; 7 daily + 4 weekly by default subject to rights; monthly restore drill |
| API | p95 <= 1s for indexed metadata/status on reference workload; research asynchronous within job deadlines |
| Ingest | Within capability freshness contract; publish freshness and lag; critical feed failure blocks dependent actions |
| Queue | At-least-once, idempotency, leases, heartbeat, checkpoint, bounded retry and quarantine |
| Observability | Trace ID from request to artifact; metrics for errors, freshness, lag, token/cost, latency, drift, queue age, resource usage |
| Upgrades | Versioned schema migrations, backup, compatibility tests, staged rollout, rollback plan |
| Capacity | Baseline target 1,000 daily-bar instruments, 10 years of permitted history, 2 concurrent jobs on reference 4 vCPU/16 GB host; benchmark, not measured claim |

Operational degradation: unavailable LLM → deterministic tools or alternative approved model; missing source → qualified alternate or stale/partial; no network → local reports clearly marked; exhausted budget → postpone optional work; invalid policy → safe read-only; tampered data → quarantine; unavailable risk engine → no actionable proposal; queue duplicate → idempotent handling; host failure → restore; model drift → suspend affected forecasts/strategies. Document runbooks, on-call responsibility (owner at personal scale), recovery evidence and incident severity. Avoid pretending continuous availability with no monitoring. Health endpoint distinguishes live, ready and degraded capabilities.

Retention defaults: source payload according to source rights, otherwise 365 days for permitted general raw research and longer if justified; normalized research, forecast and decision records retained according to owner policy and applicable rights; logs 30 days unless incident/legal requirement; purge caches on revocation. User can export/delete personal data; legal requirements can restrict deletion where applicable. Retention is configurable, not unbounded.

## 16. Independent extension tracks

### 16.1 Global Economic Digital Twin

A long-term scientific research program for a continuously calibrated computational world model, inspired by numerical weather forecasting but accounting for reflexive economic actors and nonstationarity. Core research cannot depend on its success. Evaluate stock-flow consistent models, input-output networks, CGE, DSGE, agent-based computational economics, system dynamics, econometrics and ML ensembles. Start with an existing reproducible model; calibrate selected country/sector, money-credit-production-trade mechanisms; connect independently validated submodels using typed stocks, flows, units and time steps. Represent households, government, banks, companies, physical capacity, trade, technology, resources, climate, geopolitics, markets, expectations and feedback. Enforce accounting identities and physical constraints; avoid double-counting. Simulate alternative shocks, policy, behaviors, initial states, uncertainty propagation and sensitivity. Compare hindcast and prospective tests to simple baselines with compute budget and resolution limits. No requirement to run an LLM per actor. Parallel numerical kernels and sparse networks as profiling justifies. If no reliable incremental skill, retain smaller validated submodels and scenario tools. Possible independent education/strategy game never presented as scientific validation.

### 16.2 Execution adapter

Disabled in the core. Use paper trading first; live adapter requires explicit account, venue and instrument permission, broker-approved interface, legal review, verified authentication, read-only reconciliation, order state machine, unique client IDs, no blind retry on unknown status, broker-side risk limits, pretrade checks, bounded position/capital/loss limits, kill switch, monitoring and incident drills. Reconcile orders/fills/positions after reconnect, handle partial fills, rejection, expiry, cancellation and unknown status. An ambiguous order blocks further conflicting orders pending reconciliation. Session loss or unavailability does not authorize bypassing MFA or access controls. Live execution cannot be enabled by an agent or triggered directly by generated text. Fail closed for new risk, use approved broker-native protective mechanisms where configured; do not automatically liquidate on arbitrary software failure. Owner explicitly accepts policy and account-specific limits; no guessed limits or credentials. Paper and real accounts strictly separated.

### 16.3 Data & Signal Marketplace

Optional separate distribution service. Products may include permitted derived indicators, signals, research, API endpoints, reproducible models and data-processing tools. Verify raw and derived rights, training/redistribution permissions, attribution, privacy, commercial terms and jurisdiction-specific advisory rules. Maintain per-output lineage, versions, methodology, freshness, quality and limitations; no return promises or unlicensed data resale. Meter API usage, authenticate tenants, isolate private accounts, revoke rights, offer export and cancellation. Start only after personal research utility is demonstrated and a lawful product has validated demand. No mandatory commercialization or dependency on revenue.

## 17. Reuse and ecosystem strategy

Reuse before rewrite. Evaluate OpenBB for data adapters; Fincept Terminal or chart libraries for optional UI; Dexter, FinRobot, TradingAgents for research patterns; Qlib/RD-Agent for quant research; FinanceToolkit, QuantLib for calculation; vectorbt/LEAN for backtests; Riskfolio-Lib/QuantStats for portfolio and performance; BeforeIT.jl, ABCredit.jl and other published macro models for Digital Twin experiments. This is a shortlist inherited from the project vision, not a verified current endorsement. For every dependency evaluate maintained versions, license and transitive obligations, security, API/contract fit, local/offline capability, correctness against fixtures, operational cost and exportability. Select the least complex passing candidate. If none passes, implement minimal needed contract; avoid cloning an entire platform. No mandatory vendor, library, language or hosted LLM.

Sibling projects: Open Economic Intelligence Network may supply OSINT/data and economic relationships; AI Holding may supply orchestration, adaptive effort and meta-agent capabilities; ConfigForge may implement versioned config, source priorities, explainability and policy integration; Dynamic GUI may render interactive research; model tooling projects may support local-model inspection/transformation/quantization. Each integration is optional and adapter-based. Local replacements exist for core contracts. Config precedence: compiled safety invariants > explicitly authorized owner policy > validated deployment settings > module defaults; conflicting same-priority sources are rejected unless explicitly ordered. Configuration snapshots pinned per job, changes validated atomically, secrets external, `why this value` available. No direct hot reload of safety policy mid-decision.

## 18. Implementation roadmap and release gates

Build vertical slices, not all infrastructure first. Work in dependency order, with parallel independent experiments. P0 locks actual dependency versions and legal source entitlements; it is implementation discovery, not an invitation to reopen the mission. No estimate of completion time without team capacity and measured velocity.

| Phase | Deliverables and dependency | Exit gate |
|---|---|---|
| P0 — Foundation discovery | ADRs, threat model, source rights register, fixture datasets, reference host, contract skeleton, dependency bake-offs | One lawful macro and one lawful price/filing path or fixture mode; reproducible build, no unresolved critical rights/security finding |
| P1 — Evidence-first vertical slice | M01–M05, M17/M18 basics; one macro series and equity/ETF instrument, source snapshot, temporal queries, CLI report | Ingest/replay/revision tests pass; one evidence-linked report and historical cutoff demonstration; backup restore |
| P2 — Research assistant | M06–M08; deterministic analysis, optional model router, macro/company/ETF/technical reports, source discovery | End-to-end research with contrary evidence, budget limit, missing-source abstention, schema/citation validation |
| P3 — Global intelligence | M10/M12; liquidity, expectations, event calendar, domain expansion, world relationship traversal | Demonstrate multi-domain event → asset thesis, evidence independence and invalidation; missing data visible |
| P4 — Forecast & strategy lab | M09/M11; baselines, scenarios, causal tests, historical PIT, strategy lifecycle | Leakage tests, frozen holdout, reproducible realistic backtest, live timestamped forecast resolution; no unvalidated promotion |
| P5 — Portfolio & decisions | M13–M15; import/reconcile, accounting, exposures, policy, risk, decision journal, model portfolios | Reconcile fixture statements, exact ledger invariants, reject prohibited action, trace decision to source and outcome |
| P6 — Continuous operation | Mature M06/M17/M18; proactive monitoring, mobile PWA, alerts, cost dashboards, recovery | Scheduled/event-driven workflows, dedupe and restart, bounded resource use, restore and failure drills; user-controlled notifications |
| P7 — Controlled evolution | M16; evaluation registry, negative knowledge, tool/model candidates, independent promotion | Candidate with seeded regressions rejected; valid candidate promoted under policy; rollback and audit demonstrated |
| R&D — Digital Twin | M19, after data contracts; independent experiments | Reproducible submodel and measured skill/limitations; not blocking P1–P7 |
| EXT — Execution / Marketplace | M20; separate opt-in and legal/security tracks after relevant core gates | Explicit permission, independent domain-specific release gates from §16 |

MVP = P1 + minimal P2: a personal researcher that ingests evidence and answers a real question with traceable calculations and cutoff, not a fully automated investment platform. P3–P7 preserve full vision. Early paper strategy and portfolio experiments can run in parallel on fixtures without claiming release readiness.

### 18.1 Initial implementation cards

| Card | Owner | Depends | Concrete deliverable / acceptance |
|---|---|---|---|
| P0-01 | Architect | — | Initialize repository, ADR template, module boundaries, lint/type/test CI; clean build from lockfile |
| P0-02 | Security | P0-01 | Threat model and capability matrix; tests deny ungranted egress/privileged tool calls |
| P0-03 | Data | P0-01 | Register first macro, filing and price candidates; rights/capability metadata and frozen fixtures |
| P0-04 | SRE | P0-01 | Compose dev/test, secrets, backup/restore; recover fixture DB and verify checksum |
| P1-01 | Data | P0-03 | Schema registry, entity master, observation and revision store; ticker/action and time fixtures |
| P1-02 | Data | P1-01 | First connector, raw snapshot, rate limit, idempotent ingest and quality quarantine |
| P1-03 | Data | P1-02 | As-of query and provenance API; revision cannot leak into older cutoff |
| P1-04 | Product | P1-03 | CLI report/export, evidence drill-down, stale flags and cutoff |
| P1-05 | Risk | P0-02 | Policy/config snapshots, capability broker, budget counters; denial tested |
| P2-01 | AI | P1-05 | Durable DAG worker, leases, deadlines, cancellation, dedupe and child budget |
| P2-02 | Quant | P1-03 | Deterministic returns, FCF/valuation ratios and macro transformations; reference fixture tests |
| P2-03 | AI | P2-01 | Tool/model registry and routing; mock/local/no-model paths; malicious document cannot invoke tool |
| P2-04 | Research | P2-02, P2-03 | Evidence/claim/hypothesis/report schemas, gap and contrary-evidence review |
| P2-05 | Validator | P2-04 | End-to-end research fixture, stale/conflicting sources, cost limit, abstention |
| P3-01 | Domain | P2-05 | Calendar and event/expectation surprise tracking; changed event invalidates thesis |
| P3-02 | Domain | P3-01 | Liquidity, cross-asset, market behavior, actor and causal hypotheses; stock-flow and duplicate-source tests |
| P3-03 | Data | P2-04 | Temporal entity graph, source cluster and lineage traversal; conflicting edges preserved |
| P4-01 | Quant | P1-03 | Strategy dataset manifests and PIT benchmark; leakage and delisting fixtures |
| P4-02 | Quant | P4-01 | Forecast/resolution store, calibrated baseline and scenario validation |
| P4-03 | Quant | P4-01 | Backtest cost/fill model, walk-forward and matched benchmark |
| P4-04 | Validator | P4-02, P4-03 | Frozen independent test and paper trial protocol; reject seeded leak |
| P5-01 | Portfolio | P1-01 | Double-entry journal, lots, corporate actions, FX, cash, import/reconciliation |
| P5-02 | Risk | P5-01, P1-05 | Independent deterministic limits and stress; reject stale/unreconciled/forbidden proposals |
| P5-03 | Portfolio | P5-02, P4-04 | Synthesis to proposals, alternatives, robust allocation, decision/actual record |
| P6-01 | SRE | P5-03 | Scheduler, outbox, metrics, alerts, recovery runbooks, provider outage drill |
| P6-02 | Product | P6-01 | Mobile research, policy settings, opt-out, exports, accessibility |
| P7-01 | AI | P4-04, P6-01 | Sandbox, candidate artifact registry and negative knowledge |
| P7-02 | Validator | P7-01 | Champion/challenger, tamper-resistant holdout, canary and rollback tests |

All cards inherit security, licensing, cost, versioning and failure-handling gates. Split a card into smaller tasks without removing its acceptance condition. Parked work must have owner, reason, activation trigger and dependency; it is not forgotten or treated as core blockage.

## 19. Verification, acceptance and traceability

### 19.1 Test catalog and initial thresholds

The following are proposed engineering targets, not measured results. Hard invariants require zero observed violations in the declared test suite. Scientific thresholds are pre-registered per experiment based on decision materiality, available sample, uncertainty and baseline; do not invent universal alpha or accuracy requirements.

| Test ID | Test / release acceptance |
|---|---|
| T01 | All mandatory schema fields validated; invalid unit, currency and schema version rejected |
| T02 | Exact fixture PIT replay, revision and publication lag; zero known future observations included |
| T03 | Connector duplicate/retry yields one canonical observation; failures and source fallback visible |
| T04 | Root-origin duplicate reports count as one provenance cluster; material conflict preserved |
| T05 | All material factual claims in release fixtures resolve to evidence or explicit unsupported status; unsupported critical claim blocks actionable proposal |
| T06 | Ledger balances per currency/account; corporate actions, lots, FX and correction fixture reconcile to declared rounding tolerance; unmatched balances block proposal |
| T07 | Every seeded forbidden action, stale-critical-data action and risk-limit violation denied; no bypass via direct API |
| T08 | Prompt injection, SSRF, sandbox escape attempts and unauthorized egress fixtures denied or isolated; no critical unmitigated security finding |
| T09 | Budget, recursion, cancellation, deadline, provider outage and retry caps enforced under fault injection |
| T10 | Forecast records frozen, resolution rules applied, probabilities valid where defined; score and baseline reproducible |
| T11 | Backtest known-answer fixtures, delisting, cost, timing, action and leak tests pass; holdout manifest frozen |
| T12 | Same inputs/config yield same deterministic outputs; stochastic outputs cached with artifact lineage |
| T13 | Event replay/outbox restart, duplicate and out-of-order events yield correct projection |
| T14 | Tested restore meets stated RPO/RTO target or release documents and remediates failure |
| T15 | Invalid candidate rejected; valid candidate passes independent tests; rollback preserves ledger history |
| T16 | Rights deny collection/export/model use when prohibited/unknown; revocation invalidates caches |
| T17 | User can inspect sources, opt out of alerts, export, choose manual mode and see stale/partial status |
| T18 | Reference load benchmark, queue concurrency, latency and cost budgets measured against §15 |
| T19 | Complete chain from decision to evidence, policy, prior versions, actual outcome and corrections |
| T20 | No enabled live execution or marketplace endpoint in default configuration; separate authorization test |

Test layers: unit and property (math, money, state); schema and adapter contracts; integration (DB, queue, backup); deterministic golden fixtures; scientific and prospective evaluation; security/chaos/red-team; UX/accessibility; load/cost; release migration/rollback. Synthetic fixtures include revisions, split/dividend/delisting, contradictory evidence, no data, market closure, FX mismatch, malicious news, failed job, drift, account mismatch and repeated callbacks. No fake live data represented as real.

### 19.2 Requirements traceability matrix

| Requirement group | Components | Phase | Acceptance evidence |
|---|---|---|---|
| R01 Data discovery, lawful ingestion, redundancy | M01–M02 | P0–P1 | T01–T04,T16 |
| R02 Temporal world model, entity/action history | M03–M04 | P1,P3 | T01,T02,T04,T12 |
| R03 Evidence and research exchange | M04,M06,M08 | P2 | T04,T05,T09,T19 |
| R04 Autonomous bounded agents and routing | M05–M07 | P2 | T07–T09,T12 |
| R05 Domain coverage, liquidity, events, technical/social/behavior | M08,M10 | P2–P3 | T04,T05,T10,T19; representative reports §7 |
| R06 Forecast, scenario, causal and historical evaluation | M09 | P4 | T02,T10,T11,T12; scientific protocols |
| R07 Strategy discovery, lifecycle, external benchmarks | M11 | P4 | T11,T12,T15; paper/forward registry |
| R08 Thesis synthesis, contradictory evidence | M12 | P3–P5 | T04,T05,T10,T19 |
| R09 Portfolio ledger, risk and decisions | M13–M15 | P5 | T06,T07,T19,T20 |
| R10 Meta intelligence and controlled RSI | M16 | P7 | T08,T09,T15,T19 |
| R11 UX, interfaces and user choice | M17 | P1,P6 | T05,T17,T20 |
| R12 Security, privacy, rights, resilience, cost | M05,M18 | All | T07–T09,T13–T18,T20 |
| R13 Digital Twin | M19 | R&D | T02,T10,T12; submodel accounting/forecast experiments |
| R14 Optional execution and distribution | M20 | EXT | T07,T08,T16,T20; §16 separate gates |
| R15 Reuse and replaceability | All | All | Contract fixtures, offline boot, export/import and replacement test |

Definition of Done: requirement and owner linked; code and tests reviewed; deterministic and scientific limits documented; evidence manifest produced; dependency licenses and threat impact checked; costs measured; docs/API/contracts updated; failure and rollback behavior tested; no open critical release blocker. Gate failure moves release/card to blocked or degraded with corrective work, never to completed because a deadline elapsed.

## 20. Risk register and mandatory failure decisions

| Risk | Mitigation / trigger | Residual treatment |
|---|---|---|
| No lawful/free market coverage | Source capability registry; paid only after approval | Restrict universe/horizon or fixture mode |
| Single authoritative source outage | Health, cached last valid, alternate if definition compatible | Mark unavailable/stale, abstain |
| Leakage, survivorship, hindsight | PIT manifests, delisting, independent holdout, prospective tests | Reject affected experiment; invalidate derivatives |
| LLM hallucination / correlated agents | Typed evidence, tool calculations, independent methods, source clustering | Unsupported claim or no decision |
| False causality / reflexivity | Identification assumptions, counterfactuals, sensitivity and regime monitoring | Association/hypothesis only |
| Overfit / alpha decay | Multiple-test controls, baseline, forward tests, drift alerts | Suspend/retire strategy |
| Mispriced costs / poor execution assumptions | Realistic cost, liquidity, stress and broker constraints | No deployable performance claim |
| Wrong or stale portfolio | Reconciliation, immutable journal, safe read-only | Block affected actionable proposal |
| Legal/tax/license uncertainty | Dated jurisdiction and rights policy, qualified review | No restricted processing/distribution/action |
| Privilege escalation or injection | External capability broker, deny-by-default, sandbox | Quarantine and incident response |
| Autonomous runaway or cost spike | Hard resource caps, reservation, kill/cancel | Stop optional work, preserve audit |
| Data poisoning or tampered artifacts | Origin tracking, quarantine, checksums, access control | Freeze affected thesis and replay |
| Infrastructure/data loss | Separate backups, restore drill, idempotent queue | Degraded mode; no unsafe recommendations |
| Digital Twin complexity | Independent time-boxed experiments | Smaller validated models; core unaffected |
| Scope explosion | Vertical slices, dependencies, value/cost review | Park optional work with card and trigger |
| Provider lock-in / unfinished sibling | Portable contracts, open formats, adapter and fixture fallback | Replace only after contract/benchmark |
| User overload | Concise summaries, alert thresholds, opt-out | Digest/on-demand only |
| Uncalibrated confidence | Proper scoring, uncertainty labels, abstention | No invented probabilities |
| Commercial conflict of interest | Optional separate business, transparent methodology, no hidden incentives | Personal research remains independent |

Critical risk = data integrity, privilege, policy/risk bypass, unauthorized external action or legal prohibition. Critical incidents immediately suspend affected capabilities. Non-critical defects may be deferred only with visible limitation, owner and activation condition. Risk acceptance is explicit; no silent waivers.

## 21. Research uncertainty register

These are experiments, not open architecture choices. The default outcome in the absence of evidence is conservative fallback. Each card pre-registers effect threshold, sample adequacy, stopping rule and budget; no paid work without permission. Initial local experiment envelope: at most 8 worker-hours per candidate before review, unless explicitly expanded; this is a resource cap, not promised runtime or delivery time.

| ID | Question | Experiment / pass criterion | Default if inconclusive or failed |
|---|---|---|---|
| E01 | How much free lawful coverage is sufficient? | Audit coverage/freshness and known missing dimensions against chosen research scope; meet capability requirements | Restrict scope or submit priced data request |
| E02 | Can price-implied expectations be identified? | Compare reverse valuation/market proxies with alternative assumptions and outcomes; stable decision-relevant information | Report range/unknown, not exact consensus |
| E03 | Can causal links be identified? | Predeclared estimand, falsification, confounders, sensitivity and external validity | Association/conditional mechanism hypothesis |
| E04 | Do complex forecasts improve? | Walk-forward and prospective scoring vs simple baseline, cost-adjusted | Retain baseline |
| E05 | Does alternative data add value? | Incremental predictive utility vs same model without source, temporal and rights audit | Remove or descriptive-only use |
| E06 | Do technical/social signals work? | Regime-specific held-out after-cost test, bot/selection and multiple-testing audit | Disable strategy, retain descriptive charts |
| E07 | Does agent collaboration help? | Same question/cutoff/cost, single vs multi-agent blind quality assessment | Simpler single-agent/deterministic workflow |
| E08 | Does adaptive routing save resources? | Task-specific accuracy/cost and privacy comparison vs fixed router | Static validated routing rules |
| E09 | Can historical LLM research be decontaminated? | Leakage adversarial tests plus timestamped prospective results | Historical LLM result exploratory only |
| E10 | Can Digital Twin improve decision-relevant forecast? | Accounting identity, hindcast, prospective baseline comparison, sensitivity and compute cap | Smaller submodels/scenarios |
| E11 | Can RSI improve without regressions? | Locked challenger evaluation, adversarial tests and rollback | Do not promote |
| E12 | Can independent signals be combined? | Compare aggregation to simple baseline with residual dependence and time/horizon matching | Keep separate or equal-weight validated comparable models |
| E13 | Is a strategy economically useful? | Net utility, risk limits, uncertainty, prospective track; adequate sample | Research-only or retired |
| E14 | Is paid data/tool worth its price? | Compare free baseline with trial marginal decision utility and total cost | Do not purchase / cancel |
| E15 | Can failure attribution be trusted? | Known injected data/model/timing errors and prospective root-cause review | Record uncertainty; avoid automatic adaptation |
| E16 | Is commercialization viable? | Rights and legal review, validated demand and unit economics | Keep personal, no marketplace launch |

## 22. Repository and documentation

```text
InvestmentOS/
  README.md                 # concise product intro and quickstart
  docs/
    master-plan.md           # this baseline (or link to canonical ProjectIdeas document)
    adr/                     # numbered decisions
    requirements/            # requirement IDs and traceability
    contracts/               # schema/API/event definitions
    methods/                 # scientific protocols and calculation conventions
    sources/                 # rights, coverage, source decisions
    security/                # threat model, permission matrix, incident plan
    validation/              # acceptance reports and benchmark protocols
    operations/              # deployment, runbooks, restore, cost
  src/investmentos/          # modules M01–M18, domain contracts, adapters
  registries/               # versioned source/model/tool/agent/strategy descriptors
  experiments/              # isolated research specifications (no secrets/private data)
  tests/                    # unit, contract, integration, science, security, chaos
  fixtures/                 # synthetic or lawfully redistributable datasets
  migrations/
  deploy/
  benchmarks/
  scripts/
```

Canonical docs and schemas in English; localizations optional. Keep data, credentials, private account statements, restricted datasets and model outputs outside public repository. README states limitations and opt-in extensions. License for original code is selected before public distribution after compatibility review; no implied license for third-party data or code. Default public idea document is separate from implementation repository; no source or user portfolio data published.

## 23. Worked end-to-end acceptance scenario

Question: “What investment opportunities and risks matter over the next 12 months?” (illustrative, no live market recommendation). Orchestrator captures cutoff and requested horizon, obtains owner policy if available, schedules macro, rates, liquidity, geopolitical, equity/fund, technical/expectations, event and portfolio tasks. Data registry loads eligible vintages and flags gaps. Liquidity department identifies possible scheduled flows with stock/flow reconciliation; macro evaluates transmission, expectations compare what is priced in, technical evaluates short-window behavior, company/sector maps exposures. Evidence resolver clusters duplicate reporting and preserves conflicting interpretations. Forecast lab issues conditional base/upside/downside scenarios with defensible distributions or unknown probabilities. Synthesis reconciles short and long horizons; proposes what would invalidate each thesis. Portfolio engine compares hold/no action with candidate changes only if policy and portfolio are sufficient; risk gate can reject. User sees a concise explanation, catalyst windows, alternatives, risks and data gaps. Full evidence and methods are inspectable. Decision ledger records original recommendation, whether acted upon, and later resolved outcomes. If an event is postponed or revised, dependency invalidation reruns relevant tasks and issues a versioned update, not a rewritten past forecast. Meta researcher reviews error attribution and submits bounded experiments. Acceptance: all artifacts satisfy T01–T19 relevant to enabled phases; no live order is placed.

## 24. Closure and release governance

Design closure means every known in-scope capability has a module, accountable role, input/output contract, development phase, acceptance test and failure behavior; every known uncertainty has an experiment or conservative default; every privileged action has an authorization boundary; optional extensions are separated. It does not mean unknown future risks are impossible, all provider integrations are validated, or future scientific results are known. The backlog and ADR process are how discoveries are incorporated without restarting planning.

The independent red-team checklist covers: duplicate evidence, incorrect units/FX, time leakage, source/license outages, missing portfolio, irreconcilable accounting, contradictory horizons, unsupported probabilities, LLM injection, unauthorized tool calls, budget overrun, strategy overfit, compromised promotion, stale signals, replay/duplicate events, backup restore, rights revocation, user opt-out, and accidental live execution. Gate owners record actual results during implementation. This plan is proposed as the single master baseline; numerical service/resource targets, stack, and default policies are author-selected starting decisions subject to measured validation, and owner-reserved permissions are intentionally disabled rather than assumed. No claim of independently executed multi-agent review or implemented tests is made.

## 25. Reference starting points

- [FRED/ALFRED real-time periods](https://fred.stlouisfed.org/docs/api/fred/realtime_period.html) — vintage-aware historical access.
- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) — governance, risk and evaluation reference; not a certification claim.
- [OWASP LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) — security threat/control reference.
- [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/) — observability reference.
- [SEC EDGAR](https://www.sec.gov/edgar), [ALFRED](https://alfred.stlouisfed.org/), [BIS](https://data.bis.org/), [IMF](https://www.imf.org/en/Data), [World Bank](https://data.worldbank.org/), [ECB](https://data.ecb.europa.eu/), [Eurostat](https://ec.europa.eu/eurostat), [TCMB EVDS](https://evds2.tcmb.gov.tr/), [TÜİK](https://data.tuik.gov.tr/), [KAP](https://www.kap.org.tr/), [TEFAS](https://www.tefas.gov.tr/), [UN Comtrade](https://comtradeplus.un.org/), [CFTC](https://www.cftc.gov/), [EIA](https://www.eia.gov/opendata/), [GDELT](https://www.gdeltproject.org/), [Copernicus](https://dataspace.copernicus.eu/), [OpenAlex](https://openalex.org/) — discovery candidates, rights and availability checked per adapter.
- Prior project concept: InvestmentOS v0.1 (2026-11-28); previous consolidated scope and design discussion (2026-12-08). The full v0.2 text and remote repository contents were not independently retrieved for this rewrite. No repository modification was performed.

**Final principle:** Research more than the user needs to read; know what is uncertain; preserve the evidence behind every important decision; learn only through measured improvement; never force a user, provider, strategy or execution path.
