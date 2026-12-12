# InvestmentOS — Agent Workflow

## Latest owner instruction — design review and acceptance (2026-12-12)

[ADR-REV-002](planning/16-owner-delegated-design-acceptance.md) governs all eight design gates: the owner delegates actual design control and acceptance to the AI organiser. Same-author review is explicitly owner-delegated, not independent. Previous references to mandatory independent external *design* reviewer identity are superseded only in this scope. Keep every technical gate, negative check, frozen evidence, explicit rejection and single-active-layer rule. No gate promotion from this authority alone. Independent implementation/release acceptance and runtime risk/security separation remain intact. No routine human sign-off required for design. Do not wait for an external design reviewer if the delegated review can actually be completed.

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

## ConfigForge-derived planning discipline

Follow [planning operating model](planning/08-configforge-planning-model.md) for every design/implementation card: literal test-first leaf briefs, explicit TO DECIDE blockers, exact target versions and product ownership, generated index/readiness/brief/trace contracts, file ownership and claim/handoff, independent cold review and exact release evidence. Organiser makes design choices and coordinates workers; workers never improvise unresolved semantics. Adapt model/effort to the unit when actual subagents are available. Keep design-only work here; do not start application implementation or change ConfigForge. This supplements, not replaces, the eight global design gates and source/security rules.

## Finish, verify, advance

Use [current design task ledger](planning/09-design-closure-ledger.md) as the live queue. Close finite design subtasks against their own acceptance and immutable evidence, then advance; do not rewrite DONE work without a recorded new technical/legal/security finding or failed check. Skip exact external blockers and continue disjoint open work. Design subtask DONE is not independent gate approval or implementation READY. Keep the ledger current with the checkpoint.

## Layer completion self-review

Before closing each layer's design, conduct one bounded skeptical self-review against requirements, contracts, boundary dependencies, failure modes, source rights, security, resource cost and fixture coverage. Record finding IDs, severity, evidence, affected tasks, fixes and regression outcomes. Correct confirmed defects, then close the checkpoint and advance; do not repeatedly re-review an unchanged layer. A new concrete finding may reopen only affected work. Self-review is not independent approval; the independent gate remains mandatory. Review incomplete layers only for concrete cross-contract defects encountered while progressing.

## Free-first source activation

Follow [SRC-002](research/06-free-first-source-activation.md): reuse existing independent acquisition projects and prefer free lawful sources. Source-specific operation approval is not a global design or offline implementation blocker; document ordinary clearly permitted uses, escalate ambiguous/restricted uses only, disable unknown operations, preserve independent engineering review. No WAF or access-control bypass. No external legal signature required for synthetic adapter work.

## Rust-first acquisition

Follow SRC-003 in [source project roadmap](research/07-source-project-roadmap.md). Prefer Rust for new acquisition libraries/CLIs, reuse suitable native tools, and use mature non-Rust clients as optional references or differential test oracles. A Rust rewrite is acceptable when justified by deployment, correctness, performance, memory, packaging or maintenance evidence; respect software licenses and source rights. No mandatory Python runtime for acquisition, no speculative wholesale rewrite, and no new repository prerequisite for InvestmentOS. Scientific workers remain optional. Do not implement application code until the global design gate.

## Cross-layer responsibility ownership

Use the [responsibility architecture](planning/14-responsibility-architecture.md) as the owner-requested cross-layer index: one accountable product per responsibility and authoritative artifact, explicit handoffs, no duplicate domain/storage/authorization logic. Logical layers are not release phases or separate mandatory projects. Existing exact contracts, canonical card owners/statuses, independent reviews and single-active-layer gates remain binding. Reconcile concrete conflicts only in the affected active-layer review; do not treat this overview as coding authorization.

## Fetch-only source connectors

Follow [SRC-004](research/10-fetch-only-connector-boundaries.md), owner clarification 2026-12-12. New independent acquisition tools only fetch and losslessly decode source data; no mandatory database, cache, archive, persistent checkpoint, scheduler, local query or analytics. SourceOps owns orchestration/registry and checkpoint control; EconData Core owns canonical validation/history/publication; storage owns physical persistence. Reuse existing tools through bounded ports, without rewriting legacy features. This supersedes conflicting future connector scope in SRC-003/ACQ roadmap, not the approved interchange/rights or design gates. Include the clarification in existing P1 review and subsequent connector planning; no new implementation work or gate promotion authorized.

## Data collection orchestration

Follow [COL-001](specifications/28-P1-collection-orchestration.md), owner clarification 2026-12-12, as an additive P1 review input. Keep catalog discovery distinct from active dataset rights; selection and acquisition coordination belong to SourceOps, canonical validation/publication to EconData Core, physical transactions to Storage. Reconcile COL-F01/F02 with existing leaf briefs and package ownership before READY. Use existing P1 request/receipt/authority contracts, not a duplicate persistent scheduler or new wire family. Generic periodic/event scheduling remains conditional under existing P0-05 and P2/P6. The author reference checks are not independent acceptance, native testing or live source approval. Preserve all existing gates and do not repeat unrelated completed design work.

## Data Layer reliability

[DL-001](specifications/14-P1-data-layer-reliability.md) is a mandatory P1-D review input. Data Collection is a subsystem, not the Data Layer itself. Preserve atomic durable publication, coherent pinned snapshot sets, exact PIT and rights, explicit quality/conflicts, deterministic replay, corruption detection, recovery and bounded resource use. Close D1-C1–C4 and SR-P1; require real fault/recovery/quality tests before release, not only reference examples. Do not introduce unnecessary services, replace working tools or claim absolute reliability. The upper layers consume authorized evidence ports, never bypass the Data Layer.

## Storage backend abstraction

Follow [STOR-001](specifications/18-storage-abstraction-and-conformance.md). Keep domain contracts independent of SQL/driver/ORM; use backend-private migrations and capability-specific typed atomic ports, never lowest-common-denominator semantics. SQLite is the initial reference adapter. No silent fallback or unverified backend activation. Preserve DL-001 and existing test evidence. Do not implement a general ORM or alternate engine without a measured/approved trigger and real conformance.

## Single active layer — owner instruction (2026-12-08)

Work on exactly one active design layer at a time. The current layer is P1 / Data Layer (including only its indispensable P0 prerequisites and P1-specific planning/review work). Finish all its mandatory contracts, decisions, fixtures, validation evidence, implementation leaf briefs and bounded self-review/fixes before advancing. Parallel work is allowed only within the active layer or to remove an indispensable blocker of that layer, with disjoint ownership. Do not start P2–P7 or unrelated planning merely because a P1 task is blocked. Keep the active layer explicit in the live ledger; complete its unaffected tasks first, then investigate concrete remaining blockers. If every remaining task requires unavailable external evidence or independent reviewers, record precise unblock conditions and pause; never falsely declare a layer complete or move on. Independent layer acceptance must be recorded separately from author closure. Conditional sources/backends/extensions remain parked, not mandatory. After a layer passes its required design closure and review, advance automatically to the next layer in dependency order. Preserve all global coding-start gates; no application code or production deployment. Avoid duplicate interactive/automated work; use current claims and SHA and leave a single authoritative status per task.

## Rust-first portable targets — owner clarification (2026-12-12)

Follow [ADR-PLAT-001](planning/17-rust-first-platform-portability.md). Design Linux, Windows, macOS, x86/x64 and ARM targets; platform-specific APIs behind typed ports; full 64-bit and portable-light 32-bit capability profiles. Rust preferred, other tools allowed when justified. No mandatory unsupported backend, silent fallback or blanket platform support claim. CI separates compile/link, actual native/labelled emulated execution, backend/OS-security and release qualification. Keep actual target evidence, reference Linux gates and existing global design sequence. Use owner-delegated design review per ADR-REV-002; never fabricate independent approval.
