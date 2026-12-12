# NP08 · Linux offline pilot verification

2026-12-12 · D0-A · Data/SRE author evidence at 7370bbc and [NP07 review](26-native-notice-review.md). Four clean-start Cargo builds, four harness runs and four executable checks returned zero. The physical and contract probes retain their original limited scope. Review remains open. This is not an implementation or release decision.

## Inputs and controls

Linux x86_64, Rust and Cargo 1.100.1, Debian g++ 14.2.0, GNU ld 2.44, two build jobs. Used a fresh target shared in the table order. Later builds reuse dependencies built during this experiment. Dedicated Cargo home with pre-fetched registry cache. Verified exact source, manifest, lock and package SHA-256 against the [four-lock inventory](evidence/np07-candidate/inventory.json) before compiling. During the build, [cache comparison](evidence/np08/cache.py) matched 204 archives and 9,815 expanded files byte for byte, excluding Cargo's own .cargo-ok marker. Registry data were already provisioned. No claim of testing a clean online bootstrap.

All Cargo build/test commands and pilot binaries ran under the [child filter](evidence/np07-candidate/run_isolated.py) with EPERM probes for IPv4, IPv6 and Unix sockets, no new socket, connect or io_uring_setup and closed extra descriptors. Cargo ran with --locked --offline and CARGO_NET_OFFLINE=true. A network namespace was unavailable. This filter is an execution restriction, not a full sandbox.

| Pilot | Build seconds | Build peak KiB | Cargo test seconds | Executable seconds | Observed result |
|---|---:|---:|---:|---:|---|
| Physical NP04 | 910.571 | 1978744 | 1.231 | 0.611 | 31 fields × 3 rows, Arrow and DuckDB 2.0.1, two files, corrupt footer rejected |
| Logical NP04 | 26.022 | 765460 | 0.312 | 0.043 | same canonical digest, nested data, microseconds and negative cases |
| SQLite NP03 | 8.540 | 335688 | 0.166 | 0.402 | 256 commits, 32 rollbacks absent, pre/post-commit death, backup 258 rows |
| Contracts NP05 | 22.628 | 668212 | 0.226 | 0.142 | 71 distinct expected/actual pairs, strict JSON, decimal, time, UUID and PIT checks |

[Execution records](evidence/np08/results.json) include all exits, SHA-256, stdout and resource measurements. Linux RUSAGE_CHILDREN maximum RSS is a maximum individual child measurement, not the sum of concurrent processes. Each Cargo harness discovered zero tests. Actual assertions reside in main. The [runner](evidence/np08/exercise.py) requires the four executable exits and their named results and verifies distinct schema cases. Missing and duplicated markers were rejected in negative checks. NP05-extra and other platforms are separate prior evidence.

## Reproduction

Extract only .pilot from Git commit 1971a60368e37999dcfcd50be5b8a9ee3b83744c outside the checkout. Use an isolated Cargo home with the captured packages, one crates.io cache and the exact toolchain on PATH. From InvestmentOS, with ARCHIVE pointing to the extraction root and PILOT to a nonexistent disposable destination, run the following.

```sh
python research/evidence/np07-candidate/verify.py "$ARCHIVE" "$PILOT"
bash research/evidence/np08/build.sh "$PILOT"
```

The [driver](evidence/np08/build.sh) consolidates the separately executed commands for subsequent runs. Syntax checked, not run again as a single script. Reconstructed pilot files matched the actual build inputs recursively. [Input staging](evidence/np08/inputs.py) verified 11 SQL blobs and seven migration hashes and regenerated [all fixture hashes](evidence/np08/inputs.json) exactly. The inputs include the existing descriptor reference and an independent UUIDv5 value. Use a new staging directory on retry to avoid database reuse.

## Reproducibility finding

[Ten Parquet artifacts](evidence/np08/parquet.json), including intentionally invalid cases, matched the earlier candidate run by SHA-256. The logical executable matched too. The physical executable changed from 88dc52db… to 41c36f1a… under a different target root. The compiled executable contains absolute DuckDB C++ source paths. This observation alone does not prove those paths explain every byte difference. Do not claim path-independent binaries.

## Controlled physical repeat · after 4a6b0a7

[Measurements](evidence/np08/repeat.json) confirm a clean rebuild at the earlier candidate target location reproduced the full [original physical binary digest](25-candidate-audit.md). The source, lock, Cargo home, toolchain, two-job profile, socket filter and offline flags were retained. Only NP04 physical was rebuilt, using the same build command with the earlier empty target path. Build exit 0, 898.278 seconds, maximum child RSS 1978824 KiB. Execution in a new output directory exited 0 in 0.703 seconds at 70768 KiB. Arrow and DuckDB 2.0.1 round trips and corrupt footer rejection passed. All three physical Parquet hashes matched the relocated build.

Both binaries contain 21 references to their respective absolute DuckDB source roots. Their sizes differ by 128 bytes. Record a fixed absolute source and target layout as part of the Linux pilot reproduction profile. The result establishes same-layout reproducibility for this physical pilot, not bit-identical builds under arbitrary paths. Never treat matching Parquet output as a binary signature. Test compiler path remapping separately before requiring relocatable artifacts. Keep NP08 review open for the full integrated profile and remaining pilot scope. The bounded chrono experiment ended with this repeat. No continuing exception.
