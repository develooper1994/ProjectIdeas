# NP07 · Native notice and maintenance review

2026-12-12 · Data/Security · D0-A · Review of 7370bbc. Scope is the two Linux x86_64 candidate storage pilots. See [source comparison](25-candidate-audit.md) and [release archive](https://codeload.github.com/duckdb/duckdb/tar.gz/refs/tags/v2.0.1). This record permits bounded offline evidence collection only. It grants no release, legal or application acceptance.

## Finding N1 · filenames alone omit required context

The 26 upstream notice files cover 25 groups but omit two inputs. concurrentqueue points to a separate zlib-style notice in lightweightsemaphore.h lines 54–71, present in the matched bundled header. ska_sort names Boost 1.0 without the full terms. The boost.org URL returned HTTP 403 during review. Use the [pinned Boost 1.88 text](https://raw.githubusercontent.com/boostorg/boost/boost-1.88.0/LICENSE_1_0.txt). The [offline assembler](evidence/np07-candidate/notices.py) checks both archives/text digests and the previous notice map, retains complete source wording and refuses to overwrite a destination.

From InvestmentOS, use Python 3.11+ and a fresh output name.

```sh
python research/evidence/np07-candidate/notices.py upstream.tar.gz LICENSE_1_0.txt review.txt
```

Observed 28 sections, 108935 bytes, SHA-256 a4b0c7f1f9f2f54b64a53caf8d31903f68a10f9d44ce3ddb796b753d9050cc46. An altered notice failed digest verification. The packet is an input to distribution review and does not include the engine wrapper, SQLite, standalone zstd-sys or the rest of the Cargo graph.

| Supplied groups | Disposition for a future package |
|---|---|
| brotli, fast_float, fmt, fsst, httplib, hyperloglog, jaro_winkler, miniz, pcg, skiplist, vergesort, yyjson | Preserve complete permission, attribution and disclaimer text, including fmt's additional wording. |
| concurrentqueue, lz4, re2, snappy, zstd | Carry full redistribution conditions and disclaimers into accompanying materials. Preserve non-endorsement clauses where present and the separate semaphore notice. Snappy supplied only headers and C++ sources in this archive. Reassess any added test corpus separately. |
| fastpforlib, parquet, tdigest, thrift | Keep Apache terms, applicable attributions, tdigest/NOTICES and nested thrift/thrift/LICENSE. Preserve appended third-party terms. Identify modified files before packaging. |
| mbedtls | Propose the offered Apache-2.0 option for covered files. Check per-file exceptions and record the eventual selection. Retain upstream dual-license text. |
| pdqsort, ska_sort | Retain source notices, mark changes where required and include the complete Boost 1.0 terms. |
| utf8proc | Preserve both software and Unicode data terms. No trademark or endorsement rights inferred. |

Release remains blocked pending the actual linked component list, file-level exceptions, selected licensing alternatives, final notices and native advisory review. A change to any supplied archive invalidates this mapping.

## Finding N2 · chrono maintenance

A separate agent checked transitive edges and scope. The organiser reviewed the [advisory and manifest evidence](25-candidate-audit.md) and repeated cargo-audit against the same RustSec snapshot. Both JSON outputs matched byte for byte. No new database freshness claim. RUSTSEC-2026-0543 is informational, unmaintained, with no patched version. Both graphs require chrono 0.4.46 through Arrow and Parquet. Merely changing an application dependency cannot eliminate it.

**Decision for this experiment.** Data/Security may finish the ongoing synthetic NP08 verification using exactly the two recorded storage locks and the [recorded feature graph](evidence/np07-candidate/inventory.json). Retain the warning and no ignore list. Limit input to fixed synthetic files, prohibit live sources, deny socket creation in build and execution children and discard outputs from any run violating these bounds. This decision ends at completion of the current experiment or 2027-01-11, whichever occurs first. Reassess immediately on new material advisories, isolation failure, platform, feature or input changes, or a compatible maintained alternative. No unmaintained dependency exception is granted for integrated builds or releases. Before choosing a production lock, refresh the database, re-evaluate upstream replacement and rerun temporal, decimal and physical replay tests on changed graphs.
