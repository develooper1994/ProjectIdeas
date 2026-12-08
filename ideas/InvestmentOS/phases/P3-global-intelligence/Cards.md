# P3 — World intelligence

Status: PLANNED — specifications only; implementation prohibited until global and phase design gates close. Read [baseline](../../planning/00-baseline.md), [contract book](../../planning/03-contract-book.md), [MasterPlan](../../MasterPlan.md), [AGENTS](../../AGENTS.md), [technical specification](../../specifications/03-market-and-world-intelligence.md).

Goal: Cross-domain events, economic flows, behavioral/expectation evidence, source-aware graph and research expansion.

Traceability: R02,R05,R08; T04,T05,T10,T19.

## Card index

| Card | Owner | Dependencies | Title |
|---|---|---|---|
| P3-D | Economist + Data + Quant | P0-D,P2-D | Design gate |
| P3-01 | Economist | P3-D,P2-05 | Event calendar and surprise |
| P3-02 | Economist + Quant | P3-01,P2-02 | Liquidity and cross-asset transmission |
| P3-03 | Data + Research | P3-D,P2-04 | Temporal World Graph |
| P3-04 | Economist + Quant | P3-01,P2-06 | Expectations, valuation and market behavior |
| P3-05 | Research | P3-03,P3-04 | Domain expansion and alternative/social signals |
| P3-06 | Research + AI | P3-03,P3-05 | Coverage, opportunity discovery and synthesis |

## P3-D — Design gate

**Owner:** Economist + Data + Quant · **Depends on:** P0-D,P2-D · **Status:** PLANNED

**Target paths / artifacts:** domain metric registry; event/graph/expectation contracts; per-department checklists (future implementation repository unless design artifact).

**Implementation sequence / contract:** Freeze source availability assumptions, calendar/timezone, stock vs flow definitions, graph relation taxonomy, horizon and event study protocol; exact typed signal schema and unknown/conflict semantics. Specify per-country coverage and minimum lawful source fixtures.

**Acceptance fixtures / expected behavior:** Reviewed schema/metric units and exact examples, no duplicate flow, no future event leak; source rights approved for live scope.

**Failure handling / exclusions:** BLOCKED until independent review.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P3-01 — Event calendar and surprise

**Owner:** Economist · **Depends on:** P3-D,P2-05 · **Status:** PLANNED

**Target paths / artifacts:** crates/market-intel/calendar; fixtures/P3-01 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Event stable id, scheduled time+zone/precision, status and revisions, expectation snapshot before release, actual release and unit, surprise actual−expectation where same units. Preserve cancellation/reschedule and revisions; link impacted theses and trigger review on change.

**Acceptance fixtures / expected behavior:** Event moved from day1 to day2 marks old schedule superseded; expectation after actual not used; difference 3.2−3.0=.2 percentage points; duplicate event one trigger.

**Failure handling / exclusions:** No invented release times, no inferred consensus from price alone.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P3-02 — Liquidity and cross-asset transmission

**Owner:** Economist + Quant · **Depends on:** P3-01,P2-02 · **Status:** PLANNED

**Target paths / artifacts:** crates/market-intel/liquidity; fixtures/P3-02 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Registry classifies balance-sheet stocks, net flows, market liquidity proxies, funding spreads, flow origin/destination and time. Model central bank/reserves/Treasury/repo/bank credit/fund flows separately; currency normalization explicit; annotate hypothesized transmission, lag, confounders and uncertainty; event-study descriptive baseline.

**Acceptance fixtures / expected behavior:** Stock 100→120 delta20, not 120 inflow; copied flow counted once; reserve growth not equated with equity demand; missing counterparty unknown; FX mismatch rejects aggregation.

**Failure handling / exclusions:** No guaranteed causal or hidden dealer position claim.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P3-03 — Temporal World Graph

**Owner:** Data + Research · **Depends on:** P3-D,P2-04 · **Status:** PLANNED

**Target paths / artifacts:** crates/research/graph; datasets/entity_edges; fixtures/P3-03 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Edges subject/predicate/object, valid/knowledge intervals, evidence refs, assertion type and source cluster; immutable revisions. Query pinned PIT snapshot; bounded BFS by depth, edge count and scope; cycle detection; preserve contradicting edges; explain paths and unknown links.

**Acceptance fixtures / expected behavior:** A→B→C path only with eligible edges; future relation excluded; conflicting B→C both present; cycle terminates; graph cannot convert hypothesis to fact.

**Failure handling / exclusions:** No dedicated graph DB until benchmark; no causal strength without evidence.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P3-04 — Expectations, valuation and market behavior

**Owner:** Economist + Quant · **Depends on:** P3-01,P2-06 · **Status:** PLANNED

**Target paths / artifacts:** crates/market-intel/expectations; fixtures/P3-04 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Separate consensus timestamp, actual, market-implied range and independent forecast; reverse DCF assumptions and sensitivity; event windows and cross-asset return benchmark; technical features descriptive with lookback; risk-neutral distribution explicitly distinct from real-world probability; actor statements vs actions tied to source/time.

**Acceptance fixtures / expected behavior:** Same actual with higher expectation yields negative surprise; scenario sensitivity changes implied growth; stale estimate flagged; headline without independent origin not counted twice; chart indicator uses only prior data.

**Failure handling / exclusions:** No exact dealer gamma/position without source; no technical strategy promotion.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P3-05 — Domain expansion and alternative/social signals

**Owner:** Research · **Depends on:** P3-03,P3-04 · **Status:** PLANNED

**Target paths / artifacts:** registries/departments; crates/research/packs; fixtures/P3-05 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Define packs for all MasterPlan §7 departments, including geopolitics, supply chain, commodities, FX/crypto, credit, policy, labor/demography, science, climate, OSINT. Each pack records source catalog, units, economic mechanism, scope/freshness, independent evidence, benchmark and gap. Alternative/social starts descriptive V0; sample/bot bias and rights; geographic adapter plugins for developed/emerging/frontier after US.

**Acceptance fixtures / expected behavior:** Each pack fixture produces report or explicit unsupported status; no geographic ticker collision; new country via adapter and calendar without core schema change where compatible; synthetic sentiment copied posts one cluster.

**Failure handling / exclusions:** No unsupported live global coverage claim; no personal profiling or unauthorized collection.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P3-06 — Coverage, opportunity discovery and synthesis

**Owner:** Research + AI · **Depends on:** P3-03,P3-05 · **Status:** PLANNED

**Target paths / artifacts:** crates/research/synthesis; fixtures/P3-06 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Define domain/horizon coverage matrix, missing critical inputs, counter-hypothesis, dependencies; queue gap work by materiality × expected decision impact / bounded resource cost, only if budget; combine comparable target/horizon forecasts using validated performance and correlation; preserve disagreements and separate horizons; unknown -> abstain.

**Acceptance fixtures / expected behavior:** Short-term bearish and annual bullish coexist; duplicate evidence not votes; budget exhaustion returns gaps; new evidence invalidates dependent artifacts via outbox; scenario cannot bypass evidence gate.

**Failure handling / exclusions:** No majority vote, no arbitrary precision weights before prospective validation.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.
