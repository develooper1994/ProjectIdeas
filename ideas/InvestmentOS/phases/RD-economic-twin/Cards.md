# R&D — Economic Digital Twin

Status: PLANNED — specifications only; implementation prohibited until global and phase design gates close. Read [baseline](../../planning/00-baseline.md), [contract book](../../planning/03-contract-book.md), [MasterPlan](../../MasterPlan.md), [AGENTS](../../AGENTS.md), [technical specification](../../specifications/08-extension-boundaries.md).

Goal: Independent scientific workstream, never blocks InvestmentOS core.

Traceability: R13; T02,T10,T12; MasterPlan §16.1,E10; Vision §15.

## Card index

| Card | Owner | Dependencies | Title |
|---|---|---|---|
| RD-D | Economist + Quant | P0-D,P1-D | Research design gate |
| RD-01 | Economist | RD-D,P1-03 | Stock-flow consistent pilot |
| RD-02 | Quant + Economist | RD-01,P4-02 | Ensemble and validation |

## RD-D — Research design gate

**Owner:** Economist + Quant · **Depends on:** P0-D,P1-D · **Status:** PARKED

**Target paths / artifacts:** research/digital-twin/; model and experiment specs (future implementation repository unless design artifact).

**Implementation sequence / contract:** Review ABM/SFC/CGE/DSGE and open implementations; record license, data requirements, assumptions, accounting identities, parameter sensitivity, baseline, compute cap and stop criteria; freeze one small submodel and synthetic fixtures before coding.

**Acceptance fixtures / expected behavior:** One reproducible experiment protocol and clear baseline/negative fallback; independent scientific review.

**Failure handling / exclusions:** PARKED until data contracts and allocated research budget; no global precision claim.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## RD-01 — Stock-flow consistent pilot

**Owner:** Economist · **Depends on:** RD-D,P1-03 · **Status:** PARKED

**Target paths / artifacts:** workers/research/twin; fixtures/RD-01 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Small closed economy with households, firms, bank and government; explicit balance sheets, period transactions, stock/flow identities and policy shocks; calibrated parameters with ranges; ensure conservation and no duplicate channel. Compare simple accounting baseline and known synthetic trajectories.

**Acceptance fixtures / expected behavior:** All accounting identities hold within declared precision; parameter shock yields reproducible trajectories; violations reject run; no observed data means synthetic only.

**Failure handling / exclusions:** No global simulation and no LLM per agent; compute cap enforced.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## RD-02 — Ensemble and validation

**Owner:** Quant + Economist · **Depends on:** RD-01,P4-02 · **Status:** PARKED

**Target paths / artifacts:** workers/research/twin; registries/experiments; fixtures/RD-02 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Add selected network/sector submodel only if data and rights approved; compare hindcast and prospective forecasts to simple benchmark, sensitivity and uncertainty; preserve model versions and limitations; scenario outputs separate from real-world observations.

**Acceptance fixtures / expected behavior:** PIT hindcast, held-out and prospective scoring protocol; weak model remains research-only; no dependency from core.

**Failure handling / exclusions:** No claim to predict exact global economy; game adaptation separate out-of-scope.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.
