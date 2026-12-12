# D0-A · Candidate lock audit and logical compatibility

2026-12-12 · Data/SRE author evidence · Local Linux x86_64, Rust 1.100.1, Cargo 1.100.1, dev debug 0, two build jobs. Follows [candidate selection](24-storage-candidate.md). The old NP07 rejection remains valid for the old locks. Results below apply only to new pilot inputs. No production authorization.

## Reproducible inputs

Use the isolated .pilot tree at commit 1971a60368e37999dcfcd50be5b8a9ee3b83744c. Extract it outside the project. From InvestmentOS run the following with the extraction root as argument.

```sh
python research/evidence/np07-candidate/verify.py /path/to/archive
```

The [checker](evidence/np07-candidate/verify.py) reconstructs exact input bytes in memory, verifies all four source, manifest and lock hashes and checks inventory closure. It does not rerun builds or audits. Preserve original np03-stress and np05 locks. Use the saved [physical](evidence/np07-candidate/np04-Cargo.lock) and [logical](evidence/np07-candidate/np04-logical-Cargo.lock) locks with the precise version and source substitutions in the checker. The first logical build failed with E0599. Parquet 60 removed set_max_row_group_size. Both probes now use set_max_row_group_row_count(Some(65536)) to preserve row units. A byte limit would change semantics.

## Advisory and dependency evidence

[Inventory and raw audit reports](evidence/np07-candidate/inventory.json) include SHA-256, activated Cargo features, target dependency edges, declared license expressions and explicit lock-only entries. Generated with cargo metadata --format-version 1 --locked --offline --filter-platform x86_64-unknown-linux-gnu. Counts include local probes, repeated packages across locks and host build dependencies.

| Probe | Lock records | Resolved nodes | Audit exit | Warnings |
|---|---:|---:|---:|---|
| np03-stress | 12 | 12 | 0 | none |
| np04 | 135 | 111 | 0 | chrono 0.4.46 |
| np04-logical | 116 | 91 | 0 | chrono 0.4.46 |
| np05 | 121 | 100 | 0 | none |

Verified the [cargo-audit 0.23.0 release](https://github.com/rustsec/rustsec/releases/tag/cargo-audit/v0.23.0) Linux GNU archive against its GitHub SHA-256. Used cargo-audit audit -n -d DB --json -f LOCK on [RustSec 9af89d8](https://github.com/RustSec/advisory-db/commit/9af89d8dc6de67777f9d58b78106c8add835ea2b), 2026-12-11, 1641 advisories. DB commit was captured separately via Git because offline JSON commit fields are null. Initial checks lacked cached index entries for unchanged pilots. Fetched both locked graphs and repeated all four with empty stderr required. No ignored advisories or reported vulnerabilities. The same advisory snapshot enables comparison with the rejection.

[RUSTSEC-2026-0543](https://rustsec.org/advisories/RUSTSEC-2026-0543.html) remains unresolved. Chrono is transitive through arrow-arith, arrow-array, arrow-cast and parquet. Removing direct application usage alone cannot remove it. Track upstream replacement and assess a bounded exception under security review before approval. No exception granted. Neither zip nor thrift appears as a Rust package in the candidate storage locks. Bundled DuckDB still contains native third_party/thrift. The bundled duckdb.tar.gz SHA-256 is ac16c8bac0a0ac4d6bda450a4d0eb98dc80698ae61a2c62e3e0d643e27882b6e. Native component provenance, licensing and SBOM need separate review.

## Logical run

After cargo fetch --locked, cargo build --locked --offline passed with the corrected source. Initial invocation lacked descriptor-expected.txt. Restored that input from the [original descriptor reference](20-native-parquet-logical-verification.md), alongside contracts/v1/observation-physical-layout.json and fixtures/design/p1-pit.json. The [successful output](evidence/np07-candidate/logical.txt) preserves the original digest across 31 fields and three rows. Both physical hashes changed. Never repoint an old manifest to rewritten bytes. Keep old objects pinned and publish a new generation after validation. This test did not use OS network isolation or measure resource peaks. NP08 remains open.

## Scoped SBOM and native source identity

The [generator](evidence/np07-candidate/sbom.py) writes four CycloneDX 1.6 JSON documents. Pass a local copy of the [pinned schema](https://raw.githubusercontent.com/CycloneDX/specification/1.6/schema/bom-1.6.schema.json). Python jsonschema 4.26.0 Draft 7 with format checks validated all four. Each graph is reachable from its pilot root. Counts exclude the root and lock-only packages.

| Cargo graph | Registry components |
|---|---:|
| [SQLite](evidence/np07-candidate/np03-stress.cdx.json) | 11 |
| [Physical storage](evidence/np07-candidate/np04.cdx.json) | 110 |
| [Logical storage](evidence/np07-candidate/np04-logical.cdx.json) | 90 |
| [Contracts](evidence/np07-candidate/np05.cdx.json) | 99 |

The [native scanner](evidence/np07-candidate/native_sources.py) takes the crates.io package cache directory containing .crate files and verifies outer archive checksums before reading members in memory. [Tree hashes](evidence/np07-candidate/native-trees.json) cover SQLite 3.54.1, Zstd 1.6.0, the DuckDB source archive and its 25 bundled third-party directories. Each group hashes sorted compact ASCII JSON mapping member names to file SHA-256 digests. SQLite sqlite3.c SHA-256 is 0c657666d819f261cc4007526ad57e1669de9949df7a8ea847aa284a2bf0ee52. Native inputs identify supplied source files, not the exact linked subset.

The four graphs cover Linux Cargo resolution, including build dependencies. They do not establish binary composition on other targets. Cargo license expressions are publisher declarations with legacy slash alternatives rendered as OR. Distribution review must verify actual notices, dual-license choices and cumulative obligations, including Unicode data. Do not infer an upstream version, vulnerability clearance or a license for embedded third-party code from its wrapper. Keep approval pending verified upstream mappings and disposition.

## Physical execution and isolated readback · subsequent checkpoint

The physical pilot compiled with cargo build --locked --offline -j2 in 14m39s. Linked DuckDB reported v2.0.1. [Physical output](evidence/np07-candidate/physical.txt) confirms three rows and 31 fields in Arrow and DuckDB across two files plus corrupt-footer rejection. Preserve the pilot's PARTIAL designation. This does not qualify all logical types, filesystems, platforms or faults.

The environment denied unshare -n. For an additional execution check, the [Linux test launcher](evidence/np07-candidate/run_isolated.py) installs a child-only libseccomp filter denying socket, connect and io_uring_setup, verifies EPERM for IPv4, IPv6 and Unix socket creation before exec and closes extra descriptors. Run with Python and the executable path from a disposable directory containing each probe's inputs. This is a constrained executable check, not an isolated clean build. The final lines in both output files record child exit, elapsed seconds and Linux maximum RSS in KiB. The [logical rerun](evidence/np07-candidate/logical.txt) matched the original successful candidate stdout. SHA-256 of executables from the shared target directory follows.

| Pilot | SHA-256 | Exit | Elapsed | Maximum RSS |
|---|---|---:|---:|---:|
| Physical | 88dc52db8b760a07898c4aee1dcb9984b97a382481b0e82b9bcd73d7e026d4e7 | 0 | 0.582 s | 72304 KiB |
| Logical | d3b909e28154dd8209afd84ce895809c0c045e8b7f20b84265d3d05ed049c49e | 0 | 0.051 s | 15060 KiB |

NP08 requires a separate clean offline build with controlled cache, all required pilot assertions and build measurements. Do not infer that gate from Cargo offline mode, a warm target cache or the process metrics above.

## Third-party file correspondence and maintenance review · 2026-12-12

D0-A, Data/Security author review following f5b8cff. The bundled pragma_version.cpp source ID 8d78114e90 matches the prefix of [DuckDB v2.0.1 commit 8d78114e90a53823803660bf821f6073ac87da8c](https://github.com/duckdb/duckdb/commit/8d78114e90a53823803660bf821f6073ac87da8c). Download the [upstream release archive](https://codeload.github.com/duckdb/duckdb/tar.gz/refs/tags/v2.0.1) separately. From InvestmentOS run the [comparison](evidence/np07-candidate/compare_duckdb.py) with Python 3.11+ and the verified libduckdb-sys 1.20001.0 source archive.

```sh
python research/evidence/np07-candidate/compare_duckdb.py /path/to/duckdb.tar.gz /path/to/upstream.tar.gz > comparison.json
diff -u research/evidence/np07-candidate/duckdb-upstream.json comparison.json
```

Both archive checksums are pinned. The [observed map](evidence/np07-candidate/duckdb-upstream.json) matches all 380 supplied third_party regular files in 25 groups by relative path and SHA-256. None changed or missing. Synthetic equal, changed, missing and unrelated-notice cases were checked separately. Comparison is directional. It excludes files present only upstream, core engine sources and generated build outputs. It cannot identify the exact linked subset or each library's own upstream release.

The matching upstream groups contain 25 LICENSE files and one tdigest/NOTICES file. Their paths and hashes are evidence for a later notice bundle. Do not rely on the Rust wrapper's MIT license to satisfy those notices. Include the nested thrift/thrift/LICENSE path, review Mbed TLS licensing alternatives, Unicode data terms and component-specific notices. Recheck the map if the archive or features change. No distribution clearance follows from the comparison.

**Maintenance decision.** Keep the candidate for isolated verification only. [RUSTSEC-2026-0543](https://github.com/RustSec/advisory-db/blob/9af89d8dc6de67777f9d58b78106c8add835ea2b/crates/chrono/RUSTSEC-2026-0543.md) lists no patched version. Both [arrow-array](https://docs.rs/crate/arrow-array/60.2.0/source/Cargo.toml) and [parquet](https://docs.rs/crate/parquet/60.2.0/source/Cargo.toml) require chrono 0.4.40-compatible versions with clock and no default features. Switching the application's own time library or disabling default features cannot clear the warning. Preserve the audit signal. Re-evaluate on a compatible upstream dependency change or a documented security disposition with owner, expiry and withdrawal criteria. No advisory ignore, fork or exception was applied.
