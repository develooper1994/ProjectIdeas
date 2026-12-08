# P2 — Research runtime and deterministic tools

Status: PLANNED — specifications only; implementation prohibited until global and phase design gates close. Read [baseline](../../planning/00-baseline.md), [contract book](../../planning/03-contract-book.md), [MasterPlan](../../MasterPlan.md), [AGENTS](../../AGENTS.md), [technical specification](../../specifications/02-runtime-and-research.md).

Goal: Bounded agent framework, research exchange, math and validated evidence-first reports.

Traceability: R03,R04,R05,R11,R12; T04,T05,T07–T09,T12,T17,T19.

## Card index

| Card | Owner | Dependencies | Title |
|---|---|---|---|
| P2-D | AI + Research + Quant + Security | P0-D,P1-D | Design gate |
| P2-01 | AI | P2-D,P1-05 | Durable bounded workflow runtime |
| P2-02 | Quant | P2-D,P1-03 | Financial Math and numeraire engine |
| P2-03 | AI + Security | P2-01,P0-02 | Tool registry and adaptive router |
| P2-04 | Research | P2-02,P2-03 | Research Exchange and evidence lifecycle |
| P2-05 | Independent verifier | P2-04 | Research vertical slice acceptance |
| P2-06 | Economist + Quant | P2-04 | Initial reusable research packs |
| P2-07 | Research + Risk | P2-04,P1-05 | Thesis-as-code and trigger evaluator |

## P2-D — Design gate

**Owner:** AI + Research + Quant + Security · **Depends on:** P0-D,P1-D · **Status:** PLANNED

**Target paths / artifacts:** contracts/v1/{job,tool,model,evidence,claim,hypothesis,report,metric,thesis}.schema.json specifications (future implementation repository unless design artifact).

**Implementation sequence / contract:** Freeze job transitions, lease/fencing, tool capability interface, numeric units/precision, report schema, evidence coverage and abstention rule, exact routing budgets, golden examples. Pin model adapter protocol independent of vendor; optional mock and no-model.

**Acceptance fixtures / expected behavior:** All transitions and errors specified, F07/F08 and known-answer financial fixtures reviewed; no model-only arithmetic; independent reviewer.

**Failure handling / exclusions:** BLOCKED until phase design review.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P2-01 — Durable bounded workflow runtime

**Owner:** AI · **Depends on:** P2-D,P1-05 · **Status:** PLANNED

**Target paths / artifacts:** crates/runtime; migrations/jobs; fixtures/P2-01 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Persist DAG, reject cycle before execution; reserve task budget; ready only when mandatory predecessors complete; claim lease transaction increments fencing token; heartbeat, timeout, cancel propagation; use outbox for events; retry only transient errors with cap and deterministic backoff policy; child budget <= parent remaining.

**Acceptance fixtures / expected behavior:** F08 old lease publish denied; cancel before commit prevents artifact; duplicate callback effect once; cycle INVALID_ARGUMENT; restart resumes eligible job; budget/recursion/deadline fail closed.

**Failure handling / exclusions:** No arbitrary shell, no unbounded agent loops.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P2-02 — Financial Math and numeraire engine

**Owner:** Quant · **Depends on:** P2-D,P1-03 · **Status:** PLANNED

**Target paths / artifacts:** crates/finmath; fixtures/P2-02 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Implement typed simple/compound returns, CAGR by declared day convention, cashflow-aware TWR/MWR distinction, volatility/drawdown, FCF=operating cash flow-capex (sign normalized from source), ratios with zero/negative denominator state, FX/numeraire/deflator transforms. All outputs carry input refs, convention and precision. Complex pricing use validated library worker only.

**Acceptance fixtures / expected behavior:** F04/F12 exact, 100→120 return .2; max drawdown 120→90=-.25; 1000→1100 before external contribution return .1; denominator zero missing not infinity; no implicit currency conversion.

**Failure handling / exclusions:** No unvalidated options pricing; no claims about predictive power.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P2-03 — Tool registry and adaptive router

**Owner:** AI + Security · **Depends on:** P2-01,P0-02 · **Status:** PLANNED

**Target paths / artifacts:** crates/runtime; workers/research; registries/tools,models; fixtures/P2-03 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Tool manifest input/output schema, cost/privacy/capability, version/hash, timeout; model manifest context, task eval, cost, provider, permitted scopes. Route by task class, privacy and budget; default deterministic/no-model or local; fallback only authorized and within cap; external model receives minimized input; validate every tool proposal server-side.

**Acceptance fixtures / expected behavior:** F07 no tool side effect; mock backend works offline; invalid structured output bounded retry then partial; provider outage fallback only allowed model; no private export by default; record routing decision and actual cost.

**Failure handling / exclusions:** No model API credentials in fixtures; no specific paid model dependency.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P2-04 — Research Exchange and evidence lifecycle

**Owner:** Research · **Depends on:** P2-02,P2-03 · **Status:** PLANNED

**Target paths / artifacts:** crates/research; contracts/v1; fixtures/P2-04 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Create Evidence, Claim, Hypothesis, ResearchRequest and Report objects per contract book. Deduplicate root origin, retain contradictions, distinguish observed fact/inference/forecast/opinion. Build dependency graph and scope checklist; query only authorized sources; numeric claim must reference metric artifact. Report material claim coverage, missing data, uncertainty, expiry and validator.

**Acceptance fixtures / expected behavior:** F03 conflict visible; unreferenced material claim not verified; facts with unknown source location rejected; identical sources one origin; incomplete scope yields PARTIAL not actionable.

**Failure handling / exclusions:** No free-form report is canonical evidence; no invented citations.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P2-05 — Research vertical slice acceptance

**Owner:** Independent verifier · **Depends on:** P2-04 · **Status:** PLANNED

**Target paths / artifacts:** fixtures/P2-05; tests/research_e2e (future implementation repository unless design artifact).

**Implementation sequence / contract:** Synthetic question macro vintage + company/ETF FCF and returns. Generate plan, evidence, deterministic metrics, contrary case, validator, brief and drill-down. Exercise no-model then mock LLM paths; trace every material claim and numeric value; inject stale data, denied source, conflict and cost limit.

**Acceptance fixtures / expected behavior:** Known output matches golden reference; F01 older value, F07 injection deny, unsupported material fact -> abstain/partial; zero hidden critical data failure; no external spend in fixture.

**Failure handling / exclusions:** Independent execution required before VERIFIED.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P2-06 — Initial reusable research packs

**Owner:** Economist + Quant · **Depends on:** P2-04 · **Status:** PLANNED

**Target paths / artifacts:** crates/research/packs; registries/departments; fixtures/P2-06 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Macro/regime rules (trend/realized vol/rate-inflation), company statements/FCF/ROIC and ETF methodology/holdings overlap, descriptive technical indicators. Each pack defines required inputs/units/lookback, explicit missing cases, metric method/version, scope and citations; ETF weights stale flag and denominator. No strategy until tested.

**Acceptance fixtures / expected behavior:** Golden statements/ETF weights and simple moving average fixtures; no denominator/period mismatch; stale holdings label; missing benchmark no relative claim.

**Failure handling / exclusions:** No recommendation; no model-generated scores without explicit calibration.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P2-07 — Thesis-as-code and trigger evaluator

**Owner:** Research + Risk · **Depends on:** P2-04,P1-05 · **Status:** PLANNED

**Target paths / artifacts:** crates/research/thesis; crates/policy; fixtures/P2-07 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Typed restricted expression AST, allowed arithmetic/comparison/lag/rolling/trend/zscore, unit checker, no loops/effects; freeze snapshot, horizon and invalidation rule; three-valued true/false/unknown; deterministic event trigger and dedupe. Transition proposed→active→review_due→invalidated/expired; append event, no automatic orders.

**Acceptance fixtures / expected behavior:** Synthetic threshold crossed once -> review; missing/stale metric -> unknown not false; forbidden expression rejected; revision marks thesis review without rewriting prior event.

**Failure handling / exclusions:** No general-purpose eval; triggers are research requests, not execution.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.
