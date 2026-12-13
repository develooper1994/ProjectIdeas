# Collection v1 review · 2026-12-13

**APPROVE** the bounded offline BLS, SEC, collector import and quality pilot evidence in the [collection handoff](../specifications/30-P1-collection-handoff.md) after correction. **REJECT** promotion to unconditional technical acceptance under P1-D. The prerequisite P0-D is open. No new design gate, product authorization or live grant.

The author and reviewer were the same Codex organiser, in separate passes under [ADR-REV-002](../planning/16-owner-delegated-design-acceptance.md), mode `owner_delegated`. The owner requested review and acceptance if clear while retaining design-only work. No independent approval is claimed.

## Frozen inputs and findings

Rejected baseline ea7801ff98c8d885dd79f3f92018eba0c0013703. Reviewed correction [c9f753664ec75d5b504a4ef0422867ca0c05fe9b](https://github.com/develooper1994/ProjectIdeas/commit/c9f753664ec75d5b504a4ef0422867ca0c05fe9b). The commit diff fixes the before and after blob IDs. Card register blob 7978583741208cd9f0bbe497f60d8bdfac0ae98d and [brief manifest](../planning/p0-p1-brief-manifest.json) blob e924ec061a7f12a73720a68eca75bfbc0766a1e0 pin the reviewed plan and inputs.

| Finding | Impact and evidence | Disposition |
|---|---|---|
| COL-R9 high | Textual false for permit and partial produced a G1 receipt for an incomplete CPI year. Floating year 2025.0 could reuse the integer receipt. Truthy controls also affected import, SEC dispatch and assessment. | Fixed in reference models. Require typed controls before granting access or matching policy. Reject malformed selectors. Verify denial without a dispatch on preflight failure. |
| COL-R10 high | Deleting accn, end, val or unit raised KeyError and stopped the SEC batch. | Fixed. Count malformed facts in quarantine and preserve valid neighbors in both orders. Quarantine alone grants no coverage. |
| COL-R11 blocking for P1-D | [Joint audit](evidence/collection-decode/joint-audit.json) retains RUSTSEC-2026-0543 for chrono. The [integrated experiment](28-combined-resolution.md) omitted transport. The [later five-pilot resolution](30-collection-decode.md) has no equivalent integrated run. | Data owner retains D0-A. Resolve maintenance disposition and native TLS component provenance, licenses and advisories. Verify the reviewed integrated offline profile under NP08 before P0 review. No ongoing exception. |

## Verification

From a clean Git archive of the correction, ran the [four handoff commands](../specifications/30-P1-collection-handoff.md) as combined unittest discovery with pattern `*.py` and the quality script. 39 tests and 70/70 quality vectors in both orders passed. Also checked all permutations of groups up to three candidates (149 evaluations). Nine non-boolean values including textual true and false, numbers, null and containers could neither grant access nor authorize partial capture. Each of the four SEC fields above was replaced with null, list, object, integer and boolean beside a good row. All 20 runs reported one quarantine. All 86 distinct manifest pins matched and every dependency and child preceded its parent in the 90-card order.

Compared both test sources, manifest and lock byte-for-byte against [D-COL-06](30-collection-decode.md) and repeated its socket-disabled offline Cargo command with cached artifacts. Four decode and three transport tests passed. Isolated lock blob f1b9c96f668b58a88ab155cf15eff3b2cf7bfa08. Combined lock blob 2222779699d52c7222c8e9d8409dc00657424e8e was inspected only. No provider calls, credentials, real records, new dependency build or activation. Real release checks stay in the handoff.
