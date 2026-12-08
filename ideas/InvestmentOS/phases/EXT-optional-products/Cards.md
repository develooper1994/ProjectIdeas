# EXT — Optional extensions

Status: PLANNED — specifications only; implementation prohibited until global and phase design gates close. Read [baseline](../../planning/00-baseline.md), [contract book](../../planning/03-contract-book.md), [MasterPlan](../../MasterPlan.md), [AGENTS](../../AGENTS.md), [technical specification](../../specifications/08-extension-boundaries.md).

Goal: Execution and distribution remain isolated and opt-in. No default trading or marketplace.

Traceability: R14; T07,T08,T16,T20; MasterPlan §16.2–16.3.

## Card index

| Card | Owner | Dependencies | Title |
|---|---|---|---|
| EXT-D | Security + Legal + Risk | P0-D,P5-D | Separate legal and security gates |
| EXT-01 | Risk + SRE | EXT-D,P5-06,P6-03 | Paper execution adapter and reconciliation |
| EXT-02 | Security + Product | EXT-D,P6-04 | Data & Signal Marketplace pilot |
| EXT-03 | Architect | P6-04,EXT-D | Standalone product release evaluation |

## EXT-D — Separate legal and security gates

**Owner:** Security + Legal + Risk · **Depends on:** P0-D,P5-D · **Status:** PARKED

**Target paths / artifacts:** research/legal/; contracts/extension; threat and approval records (future implementation repository unless design artifact).

**Implementation sequence / contract:** Determine jurisdictions, licensing, tax/data protection, broker/platform terms and user authorization; distinguish personal decision support, distribution and regulated advice/execution. Require official sources and qualified review where needed. Freeze capabilities and test protocol; no assumption disclaimer alone sufficient.

**Acceptance fixtures / expected behavior:** Written approval conditions and data-rights matrix, no critical legal/security finding, separate opt-in; unknown means disabled.

**Failure handling / exclusions:** PARKED until explicit product demand and legal/security approval.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## EXT-01 — Paper execution adapter and reconciliation

**Owner:** Risk + SRE · **Depends on:** EXT-D,P5-06,P6-03 · **Status:** PARKED

**Target paths / artifacts:** crates/execution; fixtures/EXT-01 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Separate execution interface, paper broker first; authorization, signed/hashed approved proposal snapshot, idempotent client order ID, submit/ack/partial/fill/cancel/reject/unknown state, position reconciliation, circuit breaker, stale data and session failure stop; never blindly retry unknown order status. Use official authorized API only, live disabled. Human or approved policy controls explicit limits; no bypass of MFA or platform controls.

**Acceptance fixtures / expected behavior:** Duplicate submit same client ID no duplicate order; lost ack -> query and reconcile before retry; partial fill and cancel consistent; expired session or uncertain position halt; kill switch denies new order; default no live network.

**Failure handling / exclusions:** PARKED live implementation; paper test only after gate; no real-money approval inferred from project.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## EXT-02 — Data & Signal Marketplace pilot

**Owner:** Security + Product · **Depends on:** EXT-D,P6-04 · **Status:** PARKED

**Target paths / artifacts:** crates/distribution; fixtures/EXT-02 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Separate catalog of lawful data/derived artifacts, provenance, terms/entitlement, user consent, retention, pricing and revocation; authorization before export; lineage check every source and derivative, no assumption derived data automatically allowed; expose limitations and no guaranteed returns. Validate demand and unit economics before build.

**Acceptance fixtures / expected behavior:** Unknown or revoked rights deny export; restricted source not leaked in derived report; deletion/entitlement change invalidates cache; private data never listed; no payment/launch without approval.

**Failure handling / exclusions:** PARKED until demand and independent rights/legal review; no automated third-party investment advice.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## EXT-03 — Standalone product release evaluation

**Owner:** Architect · **Depends on:** P6-04,EXT-D · **Status:** PARKED

**Target paths / artifacts:** docs/products; research/commercialization (future implementation repository unless design artifact).

**Implementation sequence / contract:** For each product from boundaries register: public API, fixture demo, packaging, security, version and compatibility, support/maintenance cost, target user and optional monetization; compare existing alternatives and reuse rather than duplication. Independent release only if product useful without InvestmentOS.

**Acceptance fixtures / expected behavior:** Offline demo and contract tests; lawful dependency/data rights; cost/demand evidence or defer; no dependency cycles.

**Failure handling / exclusions:** PARKED commercialization; code and API boundaries can be reusable without public release.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.
