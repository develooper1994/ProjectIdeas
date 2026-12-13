# D0-A · Integrated graph license and native inventory

2026-12-13 · Data/Security author evidence · D-COL-09 follow-up. Input: the [combined collection and storage lock](evidence/collection-decode/joint-Cargo.lock) from D-COL-06, SHA-256 ded51310fcb3a81393507fceb9a12df216ea8b0a48b367ce2607e41d87561a20, 315 records: five local probes and 310 registry packages. This is the one candidate graph that joins storage, transport and decoding. No build, deployment or gate approval. Addresses the license, native TLS provenance and prebuilt-object parts of [D-COL-08 COL-R11](31-collection-acceptance.md); the chrono disposition and native advisory review remain open there.

## Method

Downloaded the 310 `.crate` archives from static.crates.io into a disposable directory. [inventory.py](evidence/d0a-integrated/inventory.py) verifies every archive against the lock checksum, then reads only `Cargo.toml` and file names inside each archive with `python3 -I`. Output: [inventory.json](evidence/d0a-integrated/inventory.json), SHA-256 dee461cac2e5e290b277deba657576093191e3c5c0fa86fb9edd2461a4c3e77b. All 310 checksums matched. Activation was checked separately with `cargo tree --locked -e all --target all` on the D-COL-06 transport/decode manifest (cargo 1.97.0).

```sh
python3 -I research/evidence/d0a-integrated/inventory.py research/evidence/collection-decode/joint-Cargo.lock /path/to/crates
```

## Observations

| Topic | Result |
|---|---|
| Declared Rust licenses | Every package declares a license expression; none is missing. All expressions are permissive or offer a permissive option: dual MIT and Apache-2.0 in four spellings (182), MIT (51), Unicode-3.0 (18), Apache-2.0 (17), BSD-3-Clause, BSD-2-Clause, ISC, Zlib, BSL-1.0, 0BSD, MIT-0, CC0-1.0, Unlicense options and one CDLA-Permissive-2.0 data package. Two packages offer LGPL-2.1-or-later only as a third alternative; select MIT or Apache-2.0. |
| Native code | Seven packages carry substantial native sources or link a native library: aws-lc-sys 0.48.0 (1,889 C/assembly files), ring 0.17.14 (135), zstd-sys 2.2.0+zstd.1.6.0 (102), libduckdb-sys 1.20001.0 (bundled DuckDB, reviewed in [NP07](26-native-notice-review.md)), libsqlite3-sys 0.40.0 (bundled SQLite), plus aws-lc-rs and wasm-bindgen-shared `links` keys without own sources. |
| Activated vs lock-only | The transport chain activates aws-lc-rs and aws-lc-sys through reqwest feature `__rustls-aws-lc-rs`. ring and quinn-proto appear in the lock as optional entries but are not activated on any target. Do not count them as linked components, and do not treat their absence from a build as a change. |
| Prebuilt binaries | aws-lc-sys ships 26 prebuilt Windows x86_64 NASM `.obj` files under `builder/prebuilt-nasm/`. The activated feature set includes `prebuilt-nasm`. On Linux these objects are not used. A Windows build would link object code that was not compiled from the reviewed sources. |
| Maintenance | chrono 0.4.46 RUSTSEC-2026-0543 (unmaintained, informational) remains transitive through arrow-arith, arrow-array, arrow-cast and parquet 60.2.0, unchanged from [NP07 N2](26-native-notice-review.md). |

## Findings and design decisions

| ID | Severity | Finding | Decision |
|---|---|---|---|
| D0A-L1 | Medium | The notice packet covers DuckDB only. AWS-LC, ring, zstd and SQLite native notices and the Unicode-3.0 and CDLA-Permissive-2.0 attribution terms are not yet assembled. | Release packaging must assemble one notice packet from the activated graph, using the same digest-checked method as `notices.py`. Not a design blocker; blocks distribution. |
| D0A-L2 | Medium · supply chain | Windows x86_64 would link prebuilt NASM objects from aws-lc-sys. | Windows release builds enable aws-lc-sys `disable-prebuilt-nasm` and require a pinned NASM in the build environment, so all linked crypto code is built from reviewed sources. Linux and macOS are unaffected. Record the NASM version in the Windows target evidence. |
| D0A-L3 | Low | ring and quinn-proto are lock-only. | Inventories and SBOMs must be generated from the activated graph (`cargo metadata` resolve or compiler artifacts), not by listing lockfile entries. |
| D0A-M1 | Open decision | chrono is unmaintained and cannot be removed without replacing arrow/parquet. NP07 granted no exception for integrated builds. | Remains with the D0-A review under ADR-REV-002. Options: a bounded, revocable maintenance exception scoped to transitive arrow/parquet use with no direct application dependency and temporal semantics owned by InvestmentOS types; or wait for an upstream arrow-rs replacement. Not decided here. |

Remaining D0-A items after this record: native advisory review of aws-lc-sys and zstd-sys sources, D0A-M1, and target-specific evidence for 32-bit portable-light profiles that use this transport.
