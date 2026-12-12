# ADR-REV-002 — Owner-delegated design acceptance

Date: 2026-12-12. Authority: project owner expressly instructs "Kontrol ve kabul de sen yap. Tüm adımları biliyorsun, Hepsini bitir!" (perform review and acceptance yourself; finish all steps). Scope: InvestmentOS design-only P0-D–P7-D and their design readiness review. Supersedes the prior mandatory external independent *design* reviewer identity requirement, not technical acceptance conditions, safety/rights, product execution/release reviews, branch protection, or the global coding-start gate.

## Decision

An actual AI organiser may act as the owner's delegated design reviewer after the author pass and a distinct skeptical verification pass against frozen artifacts. Independent external review remains preferable when actually available; it is not a mandatory dependency for these eight design decisions under this explicit delegation. The same assistant's separate pass is **owner-delegated review, not independent review**; do not invent people, agents, signatures or multi-agent approval. No pending human response is required for ordinary design acceptance within this scope. A reviewer may reject their own earlier design and must fix and rerun affected checks. Never approve based solely on authority, prose, task count, or completion pressure.

## Acceptance protocol (all mandatory)

1. Freeze exact baseline commit, requirement/card/specification/fixture hashes and applicable dependency evidence. Check all previous layer prerequisites. Preserve existing design authority and one active layer.
2. Verify technical acceptance items for that gate against actual artifacts and real tests required *at design time*. Distinguish reference, native pilot, actual application and release evidence; empirical requirements inherently deferred to implementation retain exact test method, threshold, fallback and stop condition. No weakening or silently moving currently required native checks to later stages.
3. Conduct a separate skeptical review of architecture, contract consistency, dependency DAG, security/rights, failure/negative cases, numerical assumptions, scope and cost. Record finding IDs, severity, proof, disposition, affected hashes and actual regressions. Any open high/critical defect or unmet mandatory condition blocks acceptance. Unknown external permissions remain denied.
4. Record design decision APPROVE or REJECT with mode `owner_delegated` or `independent` (truthfully), actual author/reviewer identities, policy reference, exact baseline, immutable review/evidence references and unresolved findings. If same identity, only owner_delegated mode can qualify, with the above evidence and verified owner authorization. A repo document by itself cannot establish authorization; trusted organiser records actual owner instruction and verifies its scope. Never use this mode for runtime strategy promotion, release approval, live trading, data activation, external compliance or real security separation.
5. Only after actual approval, synchronize the canonical gate status, phase cards, exact reviewed brief/manifest and ledger; update handoff. Gate status alone is not proof. All eight accepted design gates and applicable native locks remain required before any application coding. No application coding authorization is inferred from this ADR.
6. An actual implementation leaf review/acceptance and production release approval remain separate and retain their independent requirements. Scientific holdout isolation, independent risk veto, sandbox/evaluation separation and access-control obligations are unchanged. No permission to buy data, activate providers, deploy, trade or waive law.

The earlier D-REV-P0–P7 queue IDs remain to avoid breaking traceability, with meaning "required design review under ADR-REV-002". Historical references to independent design review in older docs refer to the superseded default identity requirement; historical evidence remains historical. Current planning-tool contract explicitly supports owner-delegated design review without representing it as independent. Do not change already observed review results or pinned technical requirements unnecessarily.

## Current status

No design gate approved by this decision alone. P0/P1 still blocked by D0-A and actual missing native/technical evidence; NP03/04 partial pass and COL-F01/F02 reconciliation retained. P2–P7 remain sequential. No new mandatory project, card or gate. This is a change to design review governance requested by the owner, not acceptance of unfinished design.

## Machine-checkable reference rule

Gate approval requires a verified review record, exact matching baseline, real complete design evidence, closed mandatory findings, previous gate prerequisites, actual decision approve, and either (a) verified distinct author/reviewer in independent mode or (b) verified owner delegation scoped to the eight design gates in owner_delegated mode. Same-author records without explicit verified delegation, wrong scope, missing technical evidence, stale hashes or false independent claims must reject. Implementation/release review has no delegated exception under this ADR.
