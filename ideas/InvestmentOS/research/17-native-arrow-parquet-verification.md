# NP02 / NP04 native physical compatibility — observed partial pass

Date: 2026-12-12. Author-side actual test evidence, not independent approval, production dependency approval, or coding authorization.

[Run 48988495007](https://github.com/develooper1994/ProjectIdeas/actions/runs/48988495007), [job 150677392877](https://github.com/develooper1994/ProjectIdeas/actions/runs/48988495007/job/150677392877), SUCCESS. Workflow commit `14082c683afa90902645a20cebc517d1a31ad6e9`, source commit `4750494768b7960e8d358d29e01b7fffed998a0c`. Isolated pilot source blobs: Cargo.toml `27782c50aaa6957264f2b7ecfef24201b01ddbeb`, main.rs `1a5e4c30e6f180771998ce681b19f759848be4c3`. Frozen descriptor `fa7da6974f7f2c79054a2f0901c7a72efbf67d57`. No application crate or source activation.

## Actual results

Rust 1.100.1, Cargo 1.100.1, Arrow/arrow-array/arrow-schema/arrow-buffer/Parquet exact 56.2.1, duckdb/libduckdb-sys exact 1.4.5; linked DuckDB v1.4.5. Lock resolved and fetched, then cargo build --locked --offline exit 0. Network-isolated executable (unshare --net). Elapsed build 7:26.61; GNU time maximum resident set size 1,401,128 KiB (not total concurrent-process memory or production benchmark). Actual log:

- `NP02_ARROW_FAMILY_PASS`
- `ARROW_ROUNDTRIP_PASS rows=3 fields=31`
- `LINKED_DUCKDB v1.4.5`
- `DUCKDB_ROUNDTRIP_PASS rows=3 fields=31 files=2`
- `CORRUPT_FOOTER_REJECT_PASS`
- `NP04_PHYSICAL_PARTIAL_PASS`
- `NP04_BYTE_DIGEST_DIFFERENCE_PASS`

Three synthetic rows cover 31 fields including nested struct/list and null cases, UTC microseconds, exact integer and decimal strings, Unicode; Arrow and DuckDB checks on ZSTD and reversed uncompressed files passed. Corrupted footer rejected. Actual output digests:

- `3ede5cf77de3a6adaa86196168be912dc19b2b650344dca5a7fd8b6d80020557  np04-zstd.parquet`
- `a62793b903ea26720dfadad228de28b7ab446fa70633fbc3c882d518365ebf55  np04-uncompressed.parquet`
- `4f39a52aa149a75a2fc80421e3864d285d98925dfcce25421686e56e0733ed76  np04-corrupt.parquet`

Resolved metadata/feature tree digests (files not retained in this pass):
- `1aa9ed05e08a3e6ae7d2a63a7c97921af641950236ece2b6fc9fb20f5b1b697f  feature-tree.txt`
- `8479509d028585b89e8b513e474523af751855c04c56b54e294c601ca0cf06bc  metadata.json`

[Exact recovered probe lock](evidence/np04-Cargo.lock): SHA-256 `d93820c646f04711cc2887cb8d159c355f66883e21a59a51c43458e40bb0b375`, reconstructed from runner output and independently verified against reported hash (SHA known-answer abc test passed). No production lock or SBOM approval. Probe lock commit `3981a5d5cc993e8bdefd3de17abfb2a3298897c1`.

## Remaining NP02/NP04 acceptance

This proves native physical roundtrip and compatible selected Arrow family, not full NP02/NP04 closure. Need actual canonical row content/hash and sorted logical digest equality using native RFC8785 canonicalization and exact Observation contract, exact descriptor validation including incompatible layout rejection, Parquet format/version interpretation review (writer PARQUET_2_0 does not alone prove all format 2.6 requirements), persisted artifact integrity/manifest comparison, feature/metadata bytes and integrated dependency/license/advisory review. Synthetic strings do not assert semantic Observation validity. Continue NP05 and reuse current physical probe evidence, no repeat without a concrete need. NP01/06/07/08, remaining NP03 stress and independent reviewer still open. D0-A, P0-D and P1-D remain blocked; no P2 or application implementation.