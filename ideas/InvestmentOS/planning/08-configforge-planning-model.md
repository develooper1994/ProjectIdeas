# Planning operating model — adapted from ConfigForge

Status: proposed normative process for InvestmentOS design work, 2026-12-08. Owner explicitly requested ConfigForge as the planning reference. No ConfigForge files, claims, branches or CI settings are changed. No InvestmentOS application code is authorized.

## Source review

Read the ConfigForge dev branch on 2026-12-08. The following blob SHAs identify the observed contents; links point to the living reference, which may evolve.

| Reference | Observed blob | Principle adopted |
|---|---|---|
| [Plan.md](https://github.com/develooper1994/configforge/blob/dev/docs/Plan.md) | ef8f3979b5213dfa72d65147012bfb100566d28d | literal cards, readiness check, test-first, acceptance, handoff |
| [Layout.md](https://github.com/develooper1994/configforge/blob/dev/docs/plan/Layout.md) | c8373b82f1028ae6c7b2898e77917b2a21213797 | foundations first, module and version layout |
| [Decisions.md](https://github.com/develooper1994/configforge/blob/dev/docs/Decisions.md) | bf3259ff7a4c4586ecc944679fd0c956fef35882 | early expensive decisions, alternatives and rejected reasoning |
| [Roadmap.md](https://github.com/develooper1994/configforge/blob/dev/docs/Roadmap.md) | f1431efe4c3e7221808b936b8a51c67bb0f769e6 | why/value, status, parallel file groups, release progress |
| [CLAUDE.md](https://github.com/develooper1994/configforge/blob/dev/CLAUDE.md) | eab751fd4cadea7cba5a3cfe1ce5714d2878121a | organiser/worker hierarchy, adaptive effort, independent cold read |
| [AGENTS.md](https://github.com/develooper1994/configforge/blob/dev/AGENTS.md) | d7b5096649444eff1d1b7a3272309f7616552753 | scoped deputy, truthful reporting, recoverable work |
| [CLAIMS.md](https://github.com/develooper1994/configforge/blob/dev/CLAIMS.md) | df2d680e1c33d3c8ee779fa20473dad1a3342d43 | exclusive claims and dated handoff |
| [C-change.md](https://github.com/develooper1994/configforge/blob/dev/docs/plan/C-change.md) | e4d47262b44fe3fe994c3ec8c5b939966b8c5e36 | concrete card C-1a: exact semantics, rejected cases, files and commands |
| [Compliance.md](https://github.com/develooper1994/configforge/blob/dev/docs/Compliance.md) | 7171091ecff22e2372075ba2384e5212629b31ae | no claim beyond actual evidence |

## Document responsibilities and single source of truth
Keep the existing DevelopmentPlan, phase files, specifications and card-register.json. Do not create competing manual indexes. MasterPlan and Vision explain why; baseline and decision records state what is fixed and why; technical specs/contracts state behavior; card-register.json is the canonical index of IDs, parents, edges, product owner, target release and status; per-card Markdown is the canonical execution brief. Release/product roadmap is a rendered view, not an alternative dependency graph. Generate views from canonical records once tooling is implemented. For now perform read-back parity checks and record evidence. Design-only commits stay in ProjectIdeas; future code workspace may use dev/work branches and protected release promotion, without changing any repository settings now.

## Card schema (mandatory for every executable leaf)
- **id / parent / product / goal / why**: stable unique ID, owning package and requirement, one observable outcome.
- **needs / size / version / product_version / status**: explicit dependency IDs, small/medium/large, integration release, independent product release, planned/blocked/parked/ready/in_progress/verified/released/retired. Parents aggregate leaf evidence; child must not depend on parent completion. Derived waiting status is not manually written.
- **decided**: exact API signatures/types/schema version, algorithm, ordering, units/precision, defaults and limits, error codes, alternatives rejected and decision references. Every TO DECIDE is an explicit blocker linked to a design task; no unresolved alternative disguised as an implementation instruction.
- **files**: exact allowed paths in future repo, contracts, fixture paths, shared files touched last; cite symbol and immutable spec version/hash. New files cannot have imaginary existing line numbers.
- **steps**: numbered test-first sequence with executable commands, expected initial failing assertion for new behavior, narrow implementation, targeted tests, regression suite, documentation update. Initial red test is a requirement for future code, not something to fabricate during design.
- **accept / stop if**: named test IDs, exact expected results and exit codes; boundary/security/rights/recovery checks; a contradicted contract, missing permission or unexplained mismatch stops the leaf; three unsuccessful attempts on same failure return to organiser for redesign without discarding evidence.
- **docs / organiser answers / notes / evidence**: exact decision, changelog, roadmap and trace updates, dated clarification, failure notes, commit/test/run IDs, environment and reviewer.
- **activation**: required for parked cards; explicit release or conditional track, dependencies and reason. Parked mandatory release scope blocks that release; optional work does not. Scope must not silently shrink.

## Planning gates to specify as Stage 0 tools
Design the equivalent of ConfigForge index.py, ready.py, brief.py and gate.trace before implementation. Do not write application/tool code in this planning repo. Future tool contracts: index validates unique IDs, known edges, acyclicity, parent-child and product/version precedence; outputs deterministic Markdown/JSON. ready rejects missing fields, unresolved TO DECIDE, unreviewed contract, unresolved reference, incomplete fixtures/expected results, absent dependency versions and unclosed global gate; reports all reasons. brief emits only a passed leaf, pinned spec refs, permitted paths, test commands and stop conditions. trace connects every requirement to decisions/cards/actual test evidence; missing entries visible and fail relevant release gates. Release validator checks target version mandatory cards verified, exact commit CI, rights/security, migration/restore and package compatibility; no release claim from a plan. Design tasks must carry their own acceptance; they are not exempt from tracking.

## Organiser and independent workers
Organiser plans, assigns owners, splits work and reconciles cross-module interfaces; does not offload unresolved design to small models. Assign actual available agents explicitly by task and effort: mechanical/lookup low, decided card medium, complex decision/security/quant high; escalate on failure, lower only on measured success. Worker claims card + allowed paths and immutable baseline, reports exact results, stops on real design ambiguity. Independent cold review by someone other than author for readiness; a role-based single-model review is not independent evidence. Cross-discipline review meeting on conflicting contracts records participants actually present, question/options/rejected reasoning/decision, impacted products/cards and remaining blockers. Never fabricate agents or meetings. On unavailable agents continue unaffected design; retain independent gate.

## Parallel work, checkpoints and release
Parallel only if write sets disjoint or explicitly coordinated; shared contracts/indexes reconciled by organiser. Design claims and handoff record card, owner, baseline SHA, status, paths, next step and evidence. Acquire via current-head checked write, never overwrite others' claim. Commit/push coherent increments, no force. Preserve unfinished work and notes; no false done. Future implementation: local focused acceptance for each leaf, batch integrated suite for compatible leaves, full release CI on exact immutable candidate, protected main promotion only after all mandatory release gates. No CI weakening, repeated redundant runs, or design-phase release tags. Preserve user choice and low-cost offline default.

## InvestmentOS-specific additions (do not copy C project constraints blindly)
PIT, source permissions and revision lineage, decimal/commodity accounting, independent risk, scientific preregistration/holdout and forward validation, privacy, adaptive model budgets, storage migration and restore parity, per-product contracts/versioning. ConfigForge's C89, CMake, compiler matrix, MISRA and release version numbers are not InvestmentOS requirements. Optional ConfigForge integration must prove equivalent effective-config/provenance semantics; no hard dependency. Design readiness is separate from scientific performance and implementation acceptance: specify falsifiable experiments and fallback before coding, execute prospective tests later before promoting methods.

## Closure and next action
Refine all existing 62 parent cards and current subcards into executable leaves using this format; add a versioned decision index, file ownership/waves, deterministic readiness/index/brief/trace tool specifications and acceptance fixtures, then independently review. Update the existing card register and roadmaps, not a duplicate authority. Keep eight core design gates and separate RD/EXT activation gates. No READY or implementation until exact contracts, evidence and cold review pass. This adaptation is a process design and source review, not proof of implemented planning tools.
