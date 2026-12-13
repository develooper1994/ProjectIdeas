# Design review and closure ledger

**2026-12-13 update.** [P0-D and P1-D approved for design](20-design-acceptance.md). Earlier status statements below describe their original checkpoints. Application work remains blocked.

**Latest review authority (2026-12-12):** [ADR-REV-002](16-owner-delegated-design-acceptance.md) records owner-delegated design review as an alternative to external independent reviewer identity for P0-D–P7-D only. Every technical item, finding disposition and true reviewer mode still required. The historic review observations below remain unchanged. Independent implementation/release and runtime scientific/security separation are not waived.

Status: 2026-12-08, role-based review by planning author; not independent multi-agent approval. No executable software or acceptance test was run. GitHub documentation checkpoints are real. All implementation cards remain PLANNED or PARKED, not READY.

## Review findings and decisions
| ID | Role | Finding | Resolution or remaining gate |
|---|---|---|---|
| RV01 | Architect | MasterPlan Python/PostgreSQL conflicts with legacy Rust/SQLite | B01–B04 choose Rust/local metadata plus optional isolated workers and scale-out; independent architecture review pending. |
| RV02 | Data | Treating SQLite as global warehouse causes write/scale bottleneck | Storage planes, immutable manifests and adapters; P1-07 measured gate; P7-04 can activate early. |
| RV03 | Data + Compliance | FRED API archiving and AI development/training restrictions conflict with persistent intelligence platform | SRC-001 disables source, original-publisher candidates; per-operation rights gate. |
| RV04 | Data + Quant | Publication day does not establish precise availability; later revisions can leak | Two PIT modes, conservative availability bound and F01; fixture files and exact schema pending. |
| RV05 | AI + Security | LLMs could see malicious source and exercise privileges | Capability broker, default deny, bounded sandbox, independent risk; adversarial tests planned, not executed. |
| RV06 | Quant | Historical backtest can accidentally use present universe, revised fundamentals or future knowledge | Sealed split, membership, purge and forward protocol; F11, P4-01/04. |
| RV07 | Portfolio | Mixed-currency accounting, fee and settlement ambiguity | S05 per-commodity balance, explicit FX legs and synthetic journal; chart/rounding final review pending. |
| RV08 | Economist | Stock levels, liquidity proxies and market flows can be double-counted | Metric taxonomy, stock-flow identity, residual, evidence/association split in S03. |
| RV09 | Product | Separate services too early or forced external integration | Independent packages/ports, one workspace first, optional adapters and fixture mode. |
| RV10 | SRE | Full P6 scheduler too late for early lawful vintage capture | P0-05 parked until P1-02/06, bounded early collector runner; no premature live collection. |
| RV11 | Risk | Forward test can block unrelated engineering | P4 protocol/engine acceptance separated from individual strategy promotion; P5 synthetic gates allowed. |
| RV12 | Governance | RSI can alter its evaluation or authority | Independent evaluator, sealed metrics, capability deny, atomic version switch and rollback; P7-D pending. |
| RV13 | Independent-review lens | Detailed prose is not executable interface/schema or independent acceptance | All core design gates mandatory; no READY labels, no coding until closure. |
| RV14 | Security | SQLite not itself encrypted; backup or staging could violate rights | Approved encryption/key store, no plaintext fallback, per-operation rights before writes; security review pending. |

## Open design evidence (not untracked architecture choices)
| Gate | Required artifacts before closure | Responsible review |
|---|---|---|
| P0-D | Exact Rust/toolchain and dependency locks, SBOM/license matrix, reference environment, final import DAG, module ownership, threat model, source shortlist with current terms, offline CI plan. Run compatibility bake-off without implementing InvestmentOS features. | Architect, Security, SRE, independent reviewer |
| P1-D | Versioned JSON/Arrow schemas, exact SQL migration design, storage port signatures, unit registry, PIT fixture input+expected output, source operation rights and source-specific mappings, backup/cursor contract. | Data, Quant, Security |
| P2-D | Exact job/tool/claim/report/thesis schemas and ports, transition table, budget/fencing fixtures, deterministic numeric convention and precision, router test protocol, capability matrix. | AI, Quant, Research, Security |
| P3-D | Metric/source mapping for each domain pack, event/graph/expectation contracts, completeness/unknown rules, temporal/units fixtures and geography capability records. | Economist, Data, Quant |
| P4-D | Frozen dataset/split schemas, event ordering, cost/fill assumptions, exact statistical package versions, leakage/known-answer fixtures, evaluation thresholds and independent holdout protocol. | Quant, independent scientific reviewer |
| P5-D | Chart of accounts, posting/lot/settlement schemas, rounding table, import format fixtures, policy schema and denial rules, IPS cooldown, privacy and tax assumption policy. | Portfolio, Risk, Security |
| P6-D | OpenAPI/MCP schemas, route/scopes matrix, UI states/wireframes, runbook commands, alert contracts, performance/restore protocol. | Product, SRE, Security |
| P7-D | Sandbox capability matrix, candidate/evaluation/promotion schema, independent reviewer identity, locked eval/rollback protocol and exact fixture files. | Governance, Security, independent reviewer |
| RD-D | Scientific model/license/data/compute protocol and baseline, synthetic accounting identities, independent experiment review. | Economist, Quant; parked |
| EXT-D | Separate legal/security review, actual intended jurisdiction/provider/data terms, paper execution/marketplace consent and acceptance. | Security, legal, Risk; parked |

No application implementation until P0-D through P7-D pass. RD-D/EXT-D are nonblocking, remain parked and cannot be coded without their own gates. If an empirical requirement cannot be validated before implementation, the design gate must specify exact test method, threshold, fallback and stop condition; the later implementation/release gate remains unpassed until evidence exists. Do not manufacture numerical evidence or legal permissions. This avoids impossible demand for proving software before it exists.

## Small-model handoff format (mandatory)
Card ID and parent requirement; owner; approved contract version/hash; exact files allowed to change; locked dependencies; input schema and example; output schema and example; algorithm with ordering, precision, missing/error handling; state transitions; security/rights checks; explicit non-goals; fixture paths and exact expected outputs; command(s) to run; pass/fail thresholds; rollback/recovery; reviewer and evidence references; checkpoint commit. The coder must stop and report if input contradicts contract, not invent a policy. An implementation card may be split into single-file or single-function tasks without weakening acceptance. Only reviewer changes status to READY after verifying all fields.

## Remaining risk and closure
No independent subagents or qualified legal reviewer were invoked in this session. Public research is documentary screening, not installation, benchmark, data-use approval or exhaustive market survey. Exact dependencies, machine-readable schemas and executable fixtures are not yet frozen. These are the current blockers, not omitted work. The proposed architecture can be reviewed without another broad brainstorming round. New decisions require a measured or legal reason and an ADR; do not reopen settled preferences by default.

## P0/P1 checkpoint update (2026-12-08)

See [checkpoint and verification evidence](06-P0-P1-design-checkpoint.md). DEP-002 documents fixed SQLite WAL corruption risk and linked-engine acceptance; H01–H10 refine wire and storage semantics; BLS profile defines candidate macro source; 30 schema definitions and synthetic vectors are checked in. Limited author-run reference checks passed; full validator, native dependency/SQL compatibility, complete contracts and independent review remain blocking. No status promoted.

## Source-rights gate clarification (SRC-002)

[Source activation policy](../research/06-free-first-source-activation.md) supersedes any blanket external source-rights approval prerequisite. Review the rights mechanism and candidate source contracts at the core design gate; actual source-specific activation/redistribution/training permission is conditional and required only for the corresponding operation. Offline synthetic implementation does not need external provider permission. Independent engineering cold review remains mandatory.

## Mandatory Data Layer reliability review (DL-001)

[DL-001](../specifications/14-P1-data-layer-reliability.md) refines P1-D acceptance. Complete D1-C1–C4, then bounded SR-P1 with concrete fixes/regression evidence before independent cold review. Require exact integrity, atomic publication/replay, snapshot-set, coverage/quality, source-rights, backup/restore and degradation specifications; actual implementation tests remain separate release gates. The 17 reference checks do not establish production durability.
