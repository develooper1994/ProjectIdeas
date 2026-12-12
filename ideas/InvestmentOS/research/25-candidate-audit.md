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
