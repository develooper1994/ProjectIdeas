# Collection v1 · Design handoff

[Tasarım rehberi](../TASARIM.md) · [Sonraki →](28a-P1-collection-diagrams.md)

2026-12-13 · SourceOps 0.1.0 · P1-06a–d · Data owner. Bounded offline acquisition design, author review. This is a reading and acceptance guide to existing contracts. It adds no API or product. It does not authorize implementation, live sources or a scheduler.

## What a caller receives

For managed intake, return an authorized durable receipt or a typed failure. A successful HTTP response, a capture, a complete period and a decision-grade value are four different facts. A standalone connector can emit a permitted source-local stream without having a database. Managed evidence requires authorized normalized retention. If storage is prohibited, report the persistent evidence gap before fetching. No automatic alternative provider or paid path.

| Step | Owner and authoritative input | Boundary and failure |
|---|---|---|
| Bind | SourceOps [13](13-P1-provider-request-contract.md), [15](15-P1-source-registry-and-export.md), [28](28-P1-collection-orchestration.md) | Resolve one approved active dataset and exact selectors. Discovery and an API's public accessibility never grant rights. No arbitrary endpoint, key or path. |
| Authorize | Risk & Policy, existing P1-05 and budget guards | Validate scope, purpose, profile, current terms and each operation. Reconcile prior request before spending. Reserve shared quota per attempt. Recheck after waits, before commit and on output. |
| Dispatch | P1-06a/b, [transport evidence](../research/29-collection-transport.md) | One approved address per attempt, one request, no automatic redirect or retry. Charge actual attempts and preserve uncertainty if settlement fails. |
| Decode | [BLS](../research/04-bls-source-profile.md), [SEC](../research/05-sec-edgar-profile.md) | Preserve exact values, period, identity and evidence. Do not accept unexpected keys, manufacture missing rows or infer release time. |
| Import | P1-06c, [15](15-P1-source-registry-and-export.md) | Verify entitled immutable bytes, binding, framing, hashes, count and schema. Reject collector-assigned canonical identity, grade and intake timestamps. Only the approved profile can establish completeness. |
| Publish | EconData P1-02a/b/c, [22](22-P1-publication-and-coverage.md) | Validate identity, units, period, revision and proof. Commit pointer, receipt, coverage and outbox atomically. Uncertain acknowledgement means reconcile before retry. Never advance through a hole. |
| Assess and read | EconData P1-06d and P1-03, [25](25-P1-quality-and-source-repair.md) | Compute quality only on an authorized published snapshot. Unknown required freshness precludes V1. Unresolved public availability excludes the revision from strict reconstruction. Revocation prevents output, including replay. |

## Exact first transport profile

* HTTPS only, port 443, valid host certificate and platform trust, TLS 1.2 or newer. Never disable verification. Resolve only after authorization. Reject nonpublic, private, local, special-use or mixed answers. Bind the selected reviewed address to the original DNS name for TLS and HTTP. Revalidate on each attempt. Do not follow redirects, inherit proxy credentials, pool across attempts, log keys or emit referrers. Use identity encoding. Reject unexpected encodings. The test-only reserved IP is never eligible for live dispatch.
* Use H08's 30-second total budget including waits. Bound connection establishment by the smaller of five seconds and remaining time. Count streamed bytes even if Content-Length is absent. Reject an oversized declared body before reading. Stop at first byte beyond 16 MiB. A truncated document never becomes a published subset. Keep cancellation, clock, authority and budget under the caller's control. For 429/503 or transient timeouts, three attempts total, 1s then 2s backoff plus bounded recorded jitter. Honor a later Retry-After. Defer if a trustworthy delay cannot fit. Never blindly retry malformed data, 401 or 403.
* BLS POST only to api.bls.gov/publicAPI/v1/timeseries/data/ for CUUR0000SA0, inclusive 1–10 years serialized as strings. One in flight, six per rolling minute and ten per rolling day. A single month grant cannot be widened to a year. Annual M13 is excluded. Check both Results shapes, duplicates and warning messages before mapping.
* SEC GET only to data.sec.gov for the two profile paths, one registered nonzero ten-digit CIK, configured identifying User-Agent. One in flight and shared limits of two per rolling second and 100 per rolling day across both endpoints. Match submissions by exact accession. Separate unit, period kind, dates and accession. A new accession preserves evidence. Only documented supersession promotes a replacement. For synthetic filing metadata use sec_edgar_v1/submissions with fake transport, never fixture_v1/filing_metadata. Disable history, frames, attachments and companyconcept in v1.
* Other source profiles remain conditional under their existing contracts. The early archive schedule remains parked. No source has been activated by this handoff.

## Review findings and replay

COL-R1 resolved the circular quality prerequisite in 15 and 29. COL-R2 reconciled SEC-01–12 and PER-01/02 against P1-06b. COL-R3 pinned the actual quality oracle and the new cross-boundary cases. COL-R4 distinguished synthetic filing route from the unsupported generic fixture family. The inputs are synthetic. Re-run from InvestmentOS with Python 3.11+.

```sh
python -B -m unittest discover -s fixtures/design/checks -p 'cpi_*.py'
python -B -m unittest discover -s fixtures/design/checks -p 'sec_*.py'
python -B fixtures/design/checks/collection_boundary.py
python -B specifications/checks/quality_reference.py
```

The [bridge model](../fixtures/design/checks/collection_boundary.py) checks all 11 byte mutations/controls and a single pinned allowlist. Its replay trace starts with a simulated 429, waits until 2100 ms, receives a complete response and loses the acknowledgement. Reconciliation returns the original receipt without a third dispatch. Revoked replay fails. No claimed capture time changes the public result. [SEC vectors](../fixtures/design/checks/sec_facts.py) use already decoded rows for one synthetic issuer and concept. The Rust tests construct requests, with no external connection.

**Release boundary.** Require native end-to-end tests for bounded parsing and DNS/TLS policy, contention across collectors, registry changes, crash/reopen, output fencing, retention and provider-specific parity before activating each real binding. The joint transport lock was resolved only. The [application handoff](../planning/18-data-project-handoff.md) and design review rules still apply.

## Native decoding review · D-COL-06

[Offline evidence and failure reproductions](../research/30-collection-decode.md) supplement the transport-only pilot. For SEC retain numeric source tokens without a binary float intermediate. Check duplicate keys at each level before building maps, including escaped key spellings. Reject conflicting accessions and unequal required arrays before joining. For BLS accept both registered Results shapes and validate string values before conversion. Reject resealed authority fields even when byte counts and hashes match. Use the updated test-only decode manifest for the combined seven-test run. The earlier manifest remains the negative-control baseline. Keep both separate from an application dependency lock.
