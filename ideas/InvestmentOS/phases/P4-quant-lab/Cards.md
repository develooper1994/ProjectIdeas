# P4 — Forecast and strategy laboratory

Status: PLANNED — specifications only; implementation prohibited until global and phase design gates close. Read [baseline](../../planning/00-baseline.md), [contract book](../../planning/03-contract-book.md), [MasterPlan](../../MasterPlan.md), [AGENTS](../../AGENTS.md), [technical specification](../../specifications/04-forecast-and-quant.md).

Goal: Separate prediction, causal inference, backtest, prospective validation and strategy lifecycle.

Traceability: R06,R07; T02,T10–T12,T15,T19; MasterPlan §9–10,§21; Quant.md.

## Card index

| Card | Owner | Dependencies | Title |
|---|---|---|---|
| P4-D | Quant + independent verifier | P0-D,P1-D,P2-D | Design gate |
| P4-01 | Quant + Data | P4-D,P1-03 | PIT dataset and split builder |
| P4-02 | Quant | P4-01,P2-02 | Forecast, resolution and calibration |
| P4-03 | Quant | P4-01,P2-02 | Event-driven backtest reference engine |
| P4-04 | Independent verifier | P4-02,P4-03 | Sealed validation and paper protocol |
| P4-05 | Quant + Economist | P4-01,P3-06 | Causal and historical research toolkit |
| P4-06 | Quant + Research | P4-02,P3-06 | Scenario engine and uncertainty |
| P4-07 | Quant | P4-03,P4-04 | Strategy lifecycle and external benchmarks |

## P4-D — Design gate

**Owner:** Quant + independent verifier · **Depends on:** P0-D,P1-D,P2-D · **Status:** PLANNED

**Target paths / artifacts:** contracts/v1/{dataset,forecast,scenario,strategy,experiment,backtest}.schema.json specifications; protocol register (future implementation repository unless design artifact).

**Implementation sequence / contract:** Freeze feature and label time semantics, split/embargo rules, market calendars, execution/cost model, reference math, baseline definitions, forecast resolution and scoring, experiment registry and promotion protocol. Specify expected fixtures for corporate actions, delistings, fees and missing prices. Define holdout access separation and thresholds before evaluation.

**Acceptance fixtures / expected behavior:** Fixture data, exact timestamps, formula conventions and decision thresholds independently reviewed; no unresolved method choice assigned to coding agent.

**Failure handling / exclusions:** BLOCKED until design evidence; prospective tests cannot be marked successful by historical simulation.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P4-01 — PIT dataset and split builder

**Owner:** Quant + Data · **Depends on:** P4-D,P1-03 · **Status:** PLANNED

**Target paths / artifacts:** crates/strategy/dataset; workers/research; fixtures/P4-01 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Create immutable dataset manifest listing observation snapshot IDs, eligibility mode, instrument universe and membership history, feature version, target formula, label start/end, sample IDs and calendar. Filter features by known-time before join; include delisted names and historical membership; order split by time; purge any training label interval intersecting validation/test interval and apply frozen gap/embargo; persist split IDs and SHA-256. Restrict holdout permission to reviewer; training process never receives holdout rows.

**Acceptance fixtures / expected behavior:** Synthetic membership includes later-delisted asset on historical date; future revised CPI not in training; train label ending after test begins is purged; repeated generation same manifest; altered input changes manifest; missing membership returns unsupported, not present-day survivors.

**Failure handling / exclusions:** No random cross-validation for temporal samples; no contemporary web or LLM recollection as historical fact.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P4-02 — Forecast, resolution and calibration

**Owner:** Quant · **Depends on:** P4-01,P2-02 · **Status:** PLANNED

**Target paths / artifacts:** crates/forecast; fixtures/P4-02 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Append immutable forecast before horizon: issue_time, cutoff, target, unit, horizon, interval/distribution, baseline, method and resolution source/rule. Implement naive/no-change, historical frequency and appropriate simple trend baselines under frozen protocol; event resolution only when eligible official observation arrives; record provisional/revised resolutions separately. Brier=(p−y)^2, log loss with disclosed clipping, MAE/coverage by target/horizon, calibration bins with sample counts; compare same samples and cost.

**Acceptance fixtures / expected behavior:** F06 p=.8,y=1 -> .04; p outside [0,1] invalid; unresolved forecast not scored; frozen issue time prevents retrospective insertion; revised actual preserves original evaluation; unknown event source unresolved. Continuous target and categorical target scores not pooled.

**Failure handling / exclusions:** No arbitrary point forecasts from LLM; calibration unknown until sufficient sample.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P4-03 — Event-driven backtest reference engine

**Owner:** Quant · **Depends on:** P4-01,P2-02 · **Status:** PLANNED

**Target paths / artifacts:** crates/strategy/backtest; fixtures/P4-03 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Deterministic event order by timestamp and declared tie-break; as-of feature access; signals evaluated only at declared decision instant; order eligibility next tradable event unless valid pre-close protocol; model fill, lot size, spread/slippage/fees, currency conversion, cash and corporate actions; reject impossible fills and unavailable price. Maintain cash/positions ledger, benchmark identical universe dates/fees where appropriate, return distribution, turnover, drawdown, trade log; store engine version/seed and assumptions. Vectorized research allowed but never promotion gate.

**Acceptance fixtures / expected behavior:** F11 day1 close signal fills day2 open only; cash1000 buy2 at100 fee1 ->799; sell2 at110 fee1 ->1018, gross profit20 fees2; no quote no fill; split preserves value; delisting not erased; no accidental lookahead under modified future row. Known expected trade list and balances.

**Failure handling / exclusions:** No claim fill equals broker reality; conservative assumptions and stress sensitivity required.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P4-04 — Sealed validation and paper protocol

**Owner:** Independent verifier · **Depends on:** P4-02,P4-03 · **Status:** PLANNED

**Target paths / artifacts:** registries/experiments; tests/quant_validation; fixtures/P4-04 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Freeze protocol, metric, minimum sample, effect threshold, baseline, costs, scenario grid and holdout before training; challenger receives train/validation only; reviewer scores once on sealed test; record every trial and multiple-testing correction; prospective paper track logs timestamped signals before outcomes and uses executable rule; no promotion until independent acceptance.

**Acceptance fixtures / expected behavior:** Seed deliberate future leakage -> rejected; modified holdout protocol after viewing results -> invalid experiment; repeat run same manifest outputs; failing candidate retained with reasons; paper-trial start and end evidence mandatory, no simulated claim of completed prospective trial.

**Failure handling / exclusions:** Holdout reuse requires new protocol; no live capital; historical improvement alone never sufficient.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P4-05 — Causal and historical research toolkit

**Owner:** Quant + Economist · **Depends on:** P4-01,P3-06 · **Status:** PLANNED

**Target paths / artifacts:** workers/research; crates/forecast/causal; fixtures/P4-05 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Each study declares estimand, DAG/assumptions, comparison, treatment/control/time window, confounders, identification caveats, sensitivity and falsification. Implement descriptive event study first, matched historical analog distances with scaled features frozen before test, optional DiD/IV/synthetic control only via validated worker. Granger treated as predictive association. Record statistical interval and sample size, not fabricated causal probability.

**Acceptance fixtures / expected behavior:** Known synthetic intervention yields expected effect under specified assumptions; omitted confounder fixture flags invalid identification; future events excluded from analog search; changed treatment definition changes manifest; no causal conclusion when assumptions fail.

**Failure handling / exclusions:** No universal causal discovery guarantee; failed identification returns association/hypothesis.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P4-06 — Scenario engine and uncertainty

**Owner:** Quant + Research · **Depends on:** P4-02,P3-06 · **Status:** PLANNED

**Target paths / artifacts:** crates/forecast/scenarios; fixtures/P4-06 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Declare target/horizon, mutually exclusive exhaustive group only when appropriate, other branch, conditional triggers, pathway, impact distribution and assumptions. Validate numeric probabilities in [0,1] with decimal tolerance defined in phase schema; unknown stays unknown; update with evidence using registered method and preserve prior versions. Alternative timelines and sensitivity; prevent dependency double-counting.

**Acceptance fixtures / expected behavior:** F14 .6+.3+.1 accepted; .6+.6 rejected; unknown branch blocks numeric aggregate unless justified bounds; scenario with different horizon kept separate; invalidation creates new version not rewrite.

**Failure handling / exclusions:** No false precision or mandatory probability for deep uncertainty.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P4-07 — Strategy lifecycle and external benchmarks

**Owner:** Quant · **Depends on:** P4-03,P4-04 · **Status:** PLANNED

**Target paths / artifacts:** crates/strategy/registry; registries/strategies; fixtures/P4-07 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Strategy spec: universe/membership, signal, rebalance, eligibility, position sizing, costs, risk constraints, benchmark, required data, expiry and experiment protocol. Lifecycle discovered→formalized→research→validated→paper→approved→active_simulation→suspended/retired. External portfolios/13F/fund reports timestamped with lag and partial coverage; compare matched periods, currency, risk, cost and investability. Record negative trials and alpha decay.

**Acceptance fixtures / expected behavior:** Transition research→approved without independent validation denied; current 13F not reconstructed as real-time position; matched benchmark with missing exposure marks incomparable; drift threshold suspends; retired strategy searchable.

**Failure handling / exclusions:** Actual trading not part of lifecycle; no copying restricted proprietary strategies/data.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.
