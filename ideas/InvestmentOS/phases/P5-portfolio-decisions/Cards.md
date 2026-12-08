# P5 — Portfolio, risk and decision system

Status: PLANNED — specifications only; implementation prohibited until global and phase design gates close. Read [baseline](../../planning/00-baseline.md), [contract book](../../planning/03-contract-book.md), [MasterPlan](../../MasterPlan.md), [AGENTS](../../AGENTS.md), [technical specification](../../specifications/05-portfolio-risk-and-policy.md).

Goal: Auditable multi-currency accounting, deterministic policy and evidence-linked decisions.

Traceability: R08,R09; T06,T07,T12,T19,T20; Core §3–6, Quant §8–10.

## Card index

| Card | Owner | Dependencies | Title |
|---|---|---|---|
| P5-D | Portfolio + Risk + Security | P0-D,P1-D,P2-D,P4-D | Design gate |
| P5-01 | Portfolio | P5-D,P1-01,P0-04 | Private double-entry ledger and reconciliation |
| P5-02 | Risk | P5-01,P1-05,P2-02 | Independent exposure and hard risk gates |
| P5-03 | Portfolio + Research | P5-02,P4-04,P3-06 | Decision synthesis and alternatives |
| P5-04 | Portfolio + Risk | P5-02,P1-05 | Dynamic IPS and behavioral journal |
| P5-05 | Portfolio + Quant | P5-01,P2-02 | Performance, numeraire, tax and costs |
| P5-06 | Independent verifier | P5-03,P5-04,P5-05 | Decision lineage and end-to-end acceptance |

## P5-D — Design gate

**Owner:** Portfolio + Risk + Security · **Depends on:** P0-D,P1-D,P2-D,P4-D · **Status:** PLANNED

**Target paths / artifacts:** contracts/v1/{journal,lot,portfolio,ips,proposal,decision,exposure}.schema.json specifications; accounting policy register (future implementation repository unless design artifact).

**Implementation sequence / contract:** Freeze chart of accounts, currency/quantity precision, rounding, lot selection, settlement and trade-date policy, transaction types, corporate action rules, tax residency assumptions, FX valuation, reconciled state and hard/soft limits. Define independent risk authority, IPS transitions/cooldown and shadow books. Exact import fixtures and security separation.

**Acceptance fixtures / expected behavior:** Golden balances per currency and instrument, cash/lot/action examples, unknown tax semantics and proposal denial matrix independently reviewed.

**Failure handling / exclusions:** BLOCKED until accounting/risk reviewer; no legal/tax rates invented.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P5-01 — Private double-entry ledger and reconciliation

**Owner:** Portfolio · **Depends on:** P5-D,P1-01,P0-04 · **Status:** PLANNED

**Target paths / artifacts:** crates/portfolio/ledger; migrations/private; fixtures/P5-01 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Append journal transactions with book ID, postings, instrument/amount/unit, trade/settlement time, external ID, lineage, previous sequence/hash; balance each commodity via cash/position/trading counteraccounts and explicit FX legs; atomic unique import key; cost basis lot policy frozen by IPS; fees/dividends/splits/FX/reversals; reconcile imported statement totals and unmatched records, quarantine discrepancy. Separate real, shadow_user, shadow_system and paper books; private storage encrypted and scoped.

**Acceptance fixtures / expected behavior:** F05 deposit/buy/fee exact cash799, cost200 and balanced journal; duplicate broker row no double entry; reversal compensates not deletes; F04 split quantity20 price50 preserves market value; missing FX/lot conflict -> unreconciled; shadow activity cannot affect real book.

**Failure handling / exclusions:** No broker credentials needed for fixture; no mutable journal update; hash chain tamper-evident not absolute tamper proof.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P5-02 — Independent exposure and hard risk gates

**Owner:** Risk · **Depends on:** P5-01,P1-05,P2-02 · **Status:** PLANNED

**Target paths / artifacts:** crates/policy/risk; crates/portfolio/exposure; fixtures/P5-02 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Compute positions and cash from reconciled projection, marks and FX with cutoff; exposures by issuer/sector/country/factor, ETF look-through with holdings age and unknown share; concentration, liquidity, leverage, stress and drawdown. Validate instrument allowlist, max weight, cash reserve, leverage, no-trade restrictions and stale/unreconciled inputs using deterministic rule snapshot; risk verdict ALLOW/DENY/ABSTAIN with rule IDs, input refs and reasons; fail closed for critical unknown.

**Acceptance fixtures / expected behavior:** F13 .30>.25 deny; stale price abstain; missing holdings creates explicit unknown exposure; user/agent cannot bypass via another API; same policy+state+proposal same result; stress -20% price on 1000 exposure ->-200 before FX/cost.

**Failure handling / exclusions:** No agent edits hard ceilings; no live orders; do not silently treat unknown beta as zero.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P5-03 — Decision synthesis and alternatives

**Owner:** Portfolio + Research · **Depends on:** P5-02,P4-04,P3-06 · **Status:** PLANNED

**Target paths / artifacts:** crates/portfolio/decision; fixtures/P5-03 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Convert comparable forecasts and thesis to bounded candidate target allocations under user IPS; include current/no-change, cash/wait, alternatives, incremental cost, time windows, risk, confidence/limitations and invalidation. Deterministic optimizer optional, simple constrained baseline mandatory; validate all candidates through independent gate, attach policy and state hashes, expiry; record scope and rejected options. No actionable proposal if material evidence or critical price missing.

**Acceptance fixtures / expected behavior:** Two candidates incl no-change; violating weight denied; expired proposal stale; same scenario and inputs reproducible; changing IPS invalidates old proposal; alternative without data marked unsupported.

**Failure handling / exclusions:** Research output not order; no automatic execution; no guaranteed returns.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P5-04 — Dynamic IPS and behavioral journal

**Owner:** Portfolio + Risk · **Depends on:** P5-02,P1-05 · **Status:** PLANNED

**Target paths / artifacts:** crates/policy/ips; crates/portfolio/decision; fixtures/P5-04 (future implementation repository unless design artifact).

**Implementation sequence / contract:** IPS versioned objective, horizon, liquidity need, numeraire/deflator, risk/asset restrictions, benchmark, tax assumptions, rebalance rules, cooldown and override limits. Changes require authorized user, reason and effective date; cooldown only for soft preferences; hard limit cannot be overridden. Record acceptance/rejection/override and shadow books with same available information, separate hypothetical execution assumptions; compare decision quality vs result.

**Acceptance fixtures / expected behavior:** Unapproved IPS update denied; prior version reproducible; hard risk deny despite override; within cooldown soft change queued or explicit permitted emergency rule; real and shadow ledgers independent; profitable violation still process failure.

**Failure handling / exclusions:** No personalized tax determination without verified jurisdiction data; no model changes IPS.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P5-05 — Performance, numeraire, tax and costs

**Owner:** Portfolio + Quant · **Depends on:** P5-01,P2-02 · **Status:** PLANNED

**Target paths / artifacts:** crates/portfolio/performance; fixtures/P5-05 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Calculate TWR, MWR only with root/convergence flags, realized/unrealized P&L, FX/deflator returns, attribution and benchmark after costs; use versioned official tax-rule evidence or explicit unknown, no assumed rates; separate gross/net and nominal/real, position timing and external flows. Detect stale/non-reconciled state.

**Acceptance fixtures / expected behavior:** F12 numeraire -.20, real ~.090909; external contribution not investment gain; fee and dividend accounted once; unknown tax yields pre-tax result only; rounding reconciliation documented.

**Failure handling / exclusions:** No tax filing or jurisdiction-specific advice generated without separate review.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P5-06 — Decision lineage and end-to-end acceptance

**Owner:** Independent verifier · **Depends on:** P5-03,P5-04,P5-05 · **Status:** PLANNED

**Target paths / artifacts:** tests/portfolio_e2e; fixtures/P5-06 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Walk from synthetic source, claim, forecast, policy and portfolio snapshot to proposal, risk verdict, user decision, hypothetical outcome and postmortem. Verify immutable refs, corrections, rights revocation and reproducibility; inject price/ledger/risk errors; audit access/export authorization.

**Acceptance fixtures / expected behavior:** T06,T07,T19,T20: all expected balances, denials and lineage; no real order path in default configuration; seeded override bypass rejected; outcome cannot mutate decision-time evidence.

**Failure handling / exclusions:** Independent execution required; no claim of real portfolio management.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.
