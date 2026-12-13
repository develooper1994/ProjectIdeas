# D0-A · Joint pilot resolution review

2026-12-13 · Single synthetic experiment, Linux x86_64. The previous NP08 allowance ended. After a separate agent assessment and organiser review, permit one offline joint probe of these four unchanged synthetic programs to check feature interactions. Limit to [lock](evidence/integrated/Cargo.lock) SHA-256 c63885b2061bca445076ffaed9221ad0c2543a40cadae57a4bb9711ce68c4473, [resolution](evidence/integrated/comparison.json), verified [inputs](evidence/np08/inputs.json), Rust 1.100.1 and [child socket denial](evidence/np07-candidate/run_isolated.py). End at completion or 2027-01-11, whichever comes first. Stop on input change, new unreviewed advisory or isolation failure. No live sources, deployment, distribution, lasting exception or gate approval.

Rationale: no new package versions or checksums. RustSec HEAD 9af89d8dc6de67777f9d58b78106c8add835ea2b matched the local database. [Audit](evidence/integrated/audit.json) reported zero vulnerabilities, no ignores, one unchanged chrono 0.4.46 maintenance warning with identical features. Remaining risk includes combining ahash random sources and num-traits math features. Compare canonical results and reject changes regardless of iteration order.

## Observed result · Debian 13 x86_64

**Pass for shared resolution and four pilot executions.** This is one workspace containing four programs. It does not demonstrate a single end-to-end acquisition program. The [four program sources](25-candidate-audit.md) were unchanged. The shared lock has 208 entries, comprising four local packages and 204 registry artifacts. The Linux metadata view contains 179 nodes. No package checksum changed. Only nested workspace declarations and profile placement changed, with debug disabled in the shared dev profile.

[Observed results](evidence/integrated/results.json) record a 2474.711-second build, maximum individual child RSS 1978604 KiB and four successful executions. The shared target directory reused some previously built artifacts. This is a feature interaction check, separate from [clean pilot verification](27-clean-offline.md). No claim of a clean combined build. The experiment has ended and the limited disposition has expired.

| Check | Result |
|---|---|
| SQLite | 256 commits, 32 rollbacks absent, process death and backup checks passed. Timing and checkpoint counters may vary. |
| Physical and logical storage | Both stdout transcripts matched the individual runs. All ten Parquet hashes matched, including intentionally invalid files. |
| Contracts | 71 unique schema cases matched. Strict JSON, decimal, UUID, time and observation hashes passed. |
| Feature interpretation | Metadata suggested combined compile-time and runtime random sources for ahash. Actual compiler output showed runtime-rng and serde without compile-time-rng. num-traits had i128, libm and std. Arrow enabled ffi and prettyprint. Two serde_json units were present. The build dependency lacked float_roundtrip. Do not infer binary features solely from metadata. |

## Evidence method

1. Use the reconstructed four-pilot root from [NP08](27-clean-offline.md). [prepare.py](evidence/integrated/prepare.py) takes that root and a fresh destination. Verify the shared Cargo.lock against the pinned digest. The recorded run used cargo generate-lockfile --offline, cargo metadata --format-version 1 --locked --offline --filter-platform x86_64-unknown-linux-gnu and cargo tree --workspace --locked --offline -e features. [compare.py](evidence/integrated/compare.py) accepts the metadata JSON path and checks identities and feature changes against baseline inventories.
2. The recorded audit used cargo-audit 0.23.0 with no fetch and the Git-verified database above. No exception from the [previous review](26-native-notice-review.md) was inherited. Actual host and target units were checked against compiler artifact messages.
3. After the scoped review, the child filter ran cargo build --locked --offline --workspace --message-format=json -j2 with CARGO_NET_OFFLINE=true. Its stdout including the measurement line was saved as build.jsonl in the disposable destination. [inputs.py](evidence/np08/inputs.py) created the run directory there. [execute.py](evidence/integrated/execute.py) takes that destination, verifies the lock and inputs, invokes each binary through the child filter and checks output against NP08. A future rerun needs current advisory and feature review.

## Decision

Use this lock only as joint pilot evidence. The four programs lack an HTTP transport, production credential handling and an operational scheduler. They cannot validate the P0/P1 application dependency set. Review the exact mandatory transport dependencies and isolate any later Edge dependencies before accepting an implementation lock. Keep native component provenance and advisory review open. Require an offline fake-transport acceptance trace across the actual product interfaces before claiming operational collection. Live activation remains separate.
