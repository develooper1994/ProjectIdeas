# First evidence path · Can I reproduce January’s CPI after a correction?

[← Önceki](28-P1-collection-orchestration.md) · [Tasarım rehberi](../TASARIM.md) · [Sonraki →](13-P1-provider-request-contract.md)

P1 Evidence Core 0.1.0 · Data owner · synthetic acceptance scenario for the [existing leaf briefs](../planning/11-P0-P1-leaf-briefs.md). No new wire types, provider activation or change to coding gates. This joins [collection](28-P1-collection-orchestration.md), [publication](22-P1-publication-and-coverage.md) and [snapshot reads](23-P1-physical-layout-and-snapshots.md) across multiple requests.

## One bounded request, three different clocks

Use the [BLS profile](../research/04-bls-source-profile.md) with fake transport, CUUR0000SA0, NSA index points, January through December 2025. The caller authorizes this full closed year. The provider takes inclusive years, while the canonical window is [2025-01-01, 2026-01-01). A February hole does not authorize a wider fetch. If only February is allowed and no permitted local copy exists, report a gap before transport. A new full-year reconciliation requires its own explicit full-year scope and budget. Never invent a month endpoint or use a pagination cursor.

The economic month identifies the fact. Local acceptance determines when this installation knew it. Public availability requires separate evidence for that exact revision. All public bounds are unknown here. A valid local result can therefore coexist with a public reconstruction gap.

## Handoffs and failure boundaries

| Step | Responsible component | Observable acceptance |
|---|---|---|
| Resolve | SourceOps P1-06c and policy | Match one binding, source generation, terms and purpose. Deny before transport if normalized storage is unavailable. Raw retention is checked separately. |
| Decode | SourceOps P1-06a | Only registered series and M01–M12. M13 is an annual statistic. Preserve lossless decimals, period and footnotes. No database write by connector. |
| Verify | EconData P1-02a/b | Verify permitted staging and hashes, independently compare expected months, flag missing February. Receipt diagnostics omit payloads. |
| Publish | EconData P1-02b/c | Recheck current rights, epoch and fence. Atomically commit pointer, proof, receipt and event. Lost acknowledgement triggers authorized lookup by original key. |
| Assess | EconData P1-06d | Grade the authorized published snapshot. Missing required freshness evidence precludes V1. Assessment never changes the receipt. |
| Read | P1-03b/a/c and offline P1-04 | Pin one snapshot set and apply cutoff inside that pin. Recheck rights at output. Include period, unit, provenance, gaps and knowledge mode in evidence. |

## Known answers

One stream and epoch, one whole-year proof policy, no independent monthly proofs. The synthetic binding explicitly permits partial publication. Default atomic mode must reject A without publishing. A, B and C are distinct authorized acquisitions. Ordinal times t1–t3 represent strictly ordered local acceptances.

| Event | Durable view | First unproven boundary | What the caller sees |
|---|---|---|---|
| A at t1, February missing, acknowledgement lost | G1, 11 months | Jan 2025 | Unknown until reconciliation. December exists but cannot establish continuity. |
| Replay A | G1 unchanged | Jan 2025 | Original partial receipt, February gap, no extra attempt or event. |
| B at t2, complete year | G2, 12 months | Jan 2026 | February added. Eleven unchanged observations keep their revisions. |
| C at t3, January changes from 100 to 104 | G3, 12 months, 13 revisions | Jan 2026 | Same keys and valid proof. Only January changes. Preserve G2. |
| Replay A after C | G3 remains current | Jan 2026 | A still reports its historical G1 checkpoint. No regression of current coverage. |

For January, LOCAL_KNOWN at t3 on G2 yields 100. On G3 at t2 it also yields 100. Only G3 at t3 yields 104 among those reads. PUBLIC_RECONSTRUCTED on G3 at t3 yields no value. A revoked reader receives neither value nor historical receipt. A change invalidating proof requires an epoch reset under contract 22.

## Verification and release boundary

Run from the InvestmentOS directory.

```sh
python fixtures/design/checks/cpi_journey.py -v
python fixtures/design/checks/p1_publication_reference.py
python specifications/sql/group_publication_reference.py
```

The [journey oracle](../fixtures/design/checks/cpi_journey.py) starts with decoded month maps and models authorized calls, immutable histories and reads. The separate SQLite checks exercise transactions and rollback. These are complementary design checks. The future Rust test must drive the same transcript through fake HTTP, strict wire validation, real staging, crash/reopen after commit and authorized CLI readback. Verify exactly three fetches, three events and thirteen retained revisions. On failure keep live activation disabled and preserve prior authorized pins. Live use also requires current operation approval, quota enforcement and controlled source parity.

## Collection review · 2026-12-12

Separate agent reproduction on bb14d90 and author corrections. These are design fixture findings, not production incident reports or gate approval.

| Finding | Severity | Contract and regression |
|---|---|---|
| CPI-01 | High | P1-06a. A fresh 2024 request incorrectly populated the 2025 stream. Reject mismatched year, February-only authority and missing quota before dispatch. Recheck rights after dispatch and retain the charged attempt on denial. |
| CPI-02 | High | P1-02b. NaN advanced the watermark and N/A escaped as an exception. Validate ASCII decimal form, [H02](09-P0-P1-implementation-handoff.md) precision and scale before publication. Reject invalid final row without leaking earlier rows. The 64-character input bound is local to this fixture. |
| CPI-03 | High | P1-02c. Changing partial publication policy returned an old receipt. Bind that policy and year in this fixed-scope model. A permitted replay uses no new fetch quota. Use distinct keys for unrelated failures. |
| CPI-04 | Medium | P1-06a/d. Include the decoded preliminary marker in revision comparison. Removing P changes the revision even at the same value. Insignificant decimal zeros alone do not. |

The model still assumes decoded unique month keys and one fixed source, policy context and epoch. Full request hashing, duplicate wire keys, raw footnotes, real quota settlement and provider transport remain separate integration checks.

## Cross-provider collection checks · SourceOps 0.1.0

The [attempt timeline](../fixtures/design/checks/cpi_attempts.py) tests the BLS profile and H08 with a synthetic monotonic clock. Reserve before each attempt, charge even a failed attempt and recheck authority after waiting. Under the fixture policy the earliest retry is the later of the shared quota opening and response completion plus max(backoff, Retry-After) plus recorded jitter. Deadline equality leaves no time to dispatch. A successful HTTP response only enters decoding. One serial worker with settled usage cannot establish cross-process atomicity.

The [SEC boundary checks](../fixtures/design/checks/sec_boundaries.py) exercise SEC-09 through SEC-12 from the [pinned historical fixture](../fixtures/design/sec-edgar-design.json). The original unexecuted list describes that earlier checkpoint. This supplement models preflight, array shape, decoded byte counts and deadline decisions, without performing HTTP. Apply two distinctions when implementing P1-06b.

* SEC-11 PARTIAL describes incomplete acquisition. Stop reading at the cap breach. Never publish a truncated JSON object or issue a partial receipt with zero accepted rows. Return a gap and no coverage proof. A separately approved extension would need its own new request.
* [Provider contract 13](13-P1-provider-request-contract.md) limits v1 to registered submissions and companyfacts. The [profile](../research/05-sec-edgar-profile.md) mentions optional history files. These and companyconcept remain outside v1 even if the provider advertises them. Follow the P1-06b file ownership in the leaf brief over the older profile path.

Run both scripts with Python from the InvestmentOS directory. Production acceptance still needs actual bounded transport, format parsing, parallel quota contention, durable recovery and revocation tests.

A second review at b928654 found three invalid fixture states. A negative index silently selected the latest snapshot, a caller-owned list could mutate published footnotes and negative chunk sizes could mask excess bytes. Regression checks require a known positive integer pin, immutable string markers and nonnegative integer lengths. No pin fallback is permitted.

## Raw BLS envelope through pinned read · D-COL-04

The earlier month map cannot represent duplicate dates or JSON members. The [wire fixture](../fixtures/design/checks/cpi_wire.py) decodes synthetic UTF-8 bytes at the dispatch point of the existing journey after current authorization and receipt lookup. This makes a lost-ack replay testable with an intentionally unreadable second payload. The receipt must be returned without invoking the decoder or charging another attempt.

For this one-series, one-year fixture accept exactly one group in either documented Results shape. Check the requested series and year before mapping dates. Reject duplicate JSON members and repeated periods, including equal duplicates, before a dictionary can silently choose a winner. Ignore the annual M13 value. Require an empty message list for this success path. Treat unclassified messages as unresolved diagnostics, with no coverage or publication. The fixture's invalid outcome describes a failed check, not a new receipt status. No raw response or footnote text belongs in diagnostics.

Preserve code and text changes in the synthetic revision identity, ignoring empty placeholder objects and JSON member order. Unknown codes never confer preliminary or final status. The fixture exercises identity only. Live interpretation, rights-controlled retention, bounded streaming, parser depth limits, actual HTTP and durable publication remain implementation acceptance items under P1-06a and P1-02b/c.

Run from InvestmentOS with Python 3.

```sh
python -B -m unittest discover -s fixtures/design/checks -p 'cpi_*.py'
python -B fixtures/design/checks/sec_boundaries.py
```
