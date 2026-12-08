# InvestmentOS — Agent Workflow

## Durable checkpoints

- Inspect the current branch, working tree, relevant specifications and existing task records before making changes. Preserve other contributors' work.
- Commit and push each coherent, reviewed increment promptly; do not wait for the entire project or milestone to finish. For long tasks, save meaningful intermediate checkpoints on the assigned branch, clearly labeled `WIP` when incomplete.
- Run relevant tests and documentation checks before committing. Record checks performed, failures and any remaining validation. Never claim untested work is verified.
- Use descriptive English commit messages. Never force-push or rewrite shared history. Respect branch protection and review requirements. If a push fails, retain the local commit and report the blocker; do not claim it was published.
- Never commit credentials, API keys, private financial/account data, restricted datasets, or unrelated local files. Check diffs and applicable licenses before publishing.

## Agent coordination

- Assign an explicit task owner, scope, dependencies, acceptance criteria and verification method. Use separate branches/worktrees when concurrent edits could conflict; integrate only after review.
- Keep the current task, completed work, remaining work, blockers, and latest checkpoint reference recoverable in versioned task records.
- Parked tasks must retain their rationale, implementation plan, acceptance criteria, dependencies and reactivation condition. Do not expand scope merely to keep agents busy.
- Preserve existing design documents. `MasterPlan.md` is a proposed baseline until reconciled with the existing specifications and their traceability records. Record conflicts and resolution decisions explicitly; avoid parallel authoritative versions.
- Favor modularity, reuse, optional integrations, measured improvements and the smallest useful validated increment. Do not require manual user intervention for routine engineering decisions within authorized scope.

## Versioned release and product planning

- Each implementation card and subcard must have a specific target InvestmentOS release, owning product and product release, explicit prerequisites, acceptance and rollback, exact contract/fixture references and reviewer evidence. Keep [card-register.json](planning/card-register.json), phase cards and [release roadmap](planning/07-release-and-product-roadmap.md) synchronized. Validate all IDs, edges, cycles, version ordering and requirement/test/product coverage.
- Plan every reusable component for standalone value, stable ports, independent build/tests and version compatibility; extract only with demonstrable benefit and license/rights approval. Do not mandate separate services/repos or external integrations.
- Resolve design ambiguity before application coding. Design gates and independent reviews are not waived; optional items have explicit release targets and activation conditions. Record meeting/review decisions and dissent only if actually performed. No fabricated experts or acceptance.
