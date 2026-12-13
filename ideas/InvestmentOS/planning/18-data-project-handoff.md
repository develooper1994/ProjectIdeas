# Data project handoff decision · 2026-12-12

**2026-12-13 update.** [P0-D and P1-D approved for design](20-design-acceptance.md). Earlier status statements below describe their original checkpoints. Application work remains blocked.

**Decision — hold implementation.** Use this tree for design review. Freeze a new revision after acceptance before using it to commission development. This review covers P0/P1 on top of 4bbf7da675adba329caa2eb8a225ec1cd3d0db8b. The [live ledger](09-design-closure-ledger.md) and [register](card-register.json) remain authoritative. No new project, release, exception or gate was created.

## What transfers today

| Evidence | Decision supported | Remaining uncertainty |
|---|---|---|
| [Acquisition architecture](../specifications/28-P1-collection-orchestration.md) and [synthetic CPI journey](../specifications/29-P1-cpi-journey.md) | Use bounded requests, operation-specific rights, shared quotas and receipt-based recovery. Keep provider decoding separate from publication. | Real provider behavior, simultaneous collectors, durable crash recovery and live rights remain unverified together. |
| [Offline experiments](../research/27-clean-offline.md) | SQLite metadata and immutable analytical files are plausible for the first local workspace. Ten Parquet artifacts matched across runs. | Four isolated pilots do not establish one supported application lock, a deployed backend or production throughput. Cargo harnesses discovered zero tests. Actual pilot assertions ran in executables. |
| [Native review](../research/26-native-notice-review.md) | Preserve the verified notice inputs and audit findings. | The limited chrono disposition ended. A supported integrated dependency decision and native advisory and license review remain open. |
| [Leaf briefs](11-P0-P1-leaf-briefs.md) and [manifest](p0-p1-brief-manifest.json) | 28 mandatory leaves describe ownership and test-first work. The conditional archive schedule remains parked. | All 28 are PLANNED. No leaf has a populated native lock, expected native output or independent review reference. Pilot reports cannot substitute for those records. |

Review finding H1: the collection journey and its regression scripts were absent from the pinned handoff. Added 12 references across P1-02b/c, P1-03a and P1-06a/b. Checked 72 distinct pinned input paths and their exact Git blob IDs, the 90-card dependency order including parent completion edges, and 20 CPI plus 3 SEC synthetic tests. These scripts are design references. Do not copy Python into runtime crates or use the tests as authority to activate a provider.

## Conditions for a development handoff

1. **Data and Security** must settle D0-A against one integrated dependency graph, including target features, linked components, maintenance disposition, license obligations, current advisories and offline evidence. Explicitly document unsupported platform profiles.
2. **Organiser** must freeze the reviewed commit and record D-REV-P0 followed by D-REV-P1 under [ADR-REV-002](16-owner-delegated-design-acceptance.md). Review collection and storage together, including every high-severity finding and its regression. Passing pilots alone cannot close a gate.
3. **Planning owner** must apply [readiness rules](12-planning-tool-contract.md) to the exact baseline. InvestmentOS currently requires all eight core design gates. Verify the first eligible card's approved lock, expected outputs, scope, review and prerequisites before assigning it. Later leaves become eligible individually. A new repository cannot change this policy. An earlier standalone launch would require a separate explicit scope and acceptance decision.
4. **Handoff owner** must supply one immutable commit link with the reviewed register, brief manifest, specifications, fixtures, checksums and review records. Verify the receiving checkout can resolve every reference without the author's temporary directories. Do not commission against a moving branch or mix main with work.

## First deliverable after authorization

Use one Rust workspace initially. SourceOps owns acquisition and operational health. EconData owns canonical identity, validation, quality and publication. Storage owns the atomic transaction. Keep the CLI on the authorized read port. Preserve separate package boundaries so a later repository split can be justified by an actual consumer and stable contracts.

Follow the [register](card-register.json) for prerequisites. Begin with P0-01a and its foundation dependencies as applicable. Demonstrate the first collection result through P1-01, P1-05, P1-02, P1-03, P1-06 and P1-04. A synthetic full-year request loses its acknowledgement, replays without a second fetch, repairs February and then corrects January. The old pin must return 100, the new pin 104, unknown public availability a gap, and revoked access no data. Require actual restart, three charged mock attempts, three durable publications and 13 retained revisions. Then finish P1-07 recovery and measured workload and P1-08 controlled repair before claiming layer completion.

Live collection is a separate decision per dataset and operation. Require validated terms, current entitlement, bounded quota, controlled parity checks and a disable path. The first offline milestone needs no subscriptions, live credentials or scheduled crawler.

## Follow-up · 2026-12-13

[Joint resolution](../research/28-combined-resolution.md) passed for four pilot programs sharing one lock. The experiment closes the question of whether those exact pilots can coexist on the tested Linux profile. It does not supply the application transport stack, a reviewed application lock, or P0/P1 acceptance. The hold remains in effect.

## Collection update · 2026-12-13

The [collection v1 handoff](../specifications/30-P1-collection-handoff.md) now fixes transport policy, acceptance scope and the post-publication quality boundary. [HTTP construction tests](../research/29-collection-transport.md) passed and a five-member pilot lock resolved. This does not supply a production transport or waive application readiness. Use the updated 80-input manifest for design review.
