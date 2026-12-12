# NP04 native logical Parquet integrity — actual pass

Date: 2026-12-12. Design pilot evidence, not production acceptance.

[Run 48992819030](https://github.com/develooper1994/ProjectIdeas/actions/runs/48992819030), job 150691051010 SUCCESS. Workflow commit ddcbe986c980216f152f1e6b7257394436ea2c59, probe commit ae7ad4ae6331ace7d63a341dad46807cd9fac409, exact review commit 375e9a9867303578d41009474b20c2ab3fde926b. Input descriptor fa7da6974f7f2c79054a2f0901c7a72efbf67d57 and PIT fixture f102ad095be48249cdd6a4bbcda5b0204e88c886. Native Arrow/Parquet 56.2.1, canonicalizer 0.4.1, time 0.3.55 and SHA-256 0.11.3. Offline locked build and network-isolated runtime; build wall 27.88s, max RSS 660568 KiB. One compiler unused import warning (non-functional). [Recovered lock](evidence/np04-logical-Cargo.lock) exact log text and Git readback match; runner-reported SHA-256 6bf1e9c7a95be98330020db44f0570c2eecd5879e2a96e09eceacf703721dc51; independent rehash not yet performed.

```text
NP04_DESCRIPTOR_REFERENCE 56ab1a6b93ab58bd90d9c4d60e043d0902d66f8d7e49321743761c525c21dd2c
NP04_LOGICAL_FIXTURE_PASS rows=3 fields=31 digest=c6f44839d94a751ff28b2cb2ae714722b1ebd91646724f8281f68d56e5543330
NP04_PHYSICAL_DIGESTS 9797d876806122db10691447bcb90a138c77912cbe73b6dd4b1495429562205a a8c069152e1103d36fe656935cea5132b3f080d537278b1446b6e16d323b5eb6
NP04_NESTED_LIST_AND_MICROS_PASS
NP04_ROW_HASH_AND_DUPLICATE_REJECTION_PASS
NP04_DESCRIPTOR_EMPTY_CORRUPTION_REJECTION_PASS
NP04_LOGICAL_NATIVE_PASS
```

All actual fixture observations round-trip exactly through native Arrow and Parquet. Logical digest matches independent reference for reversed/uncompressed and ZSTD bytes. Supplemental ordered nested lists, decimal precision and UTC microseconds preserved. Invalid content hash, divergent or persisted duplicate revision, reordered schema, zero-row file and corrupted footer rejected. Earlier [physical DuckDB proof](17-native-arrow-parquet-verification.md) complements this probe. No production external merge-sort, large datasets, authority or runtime tests. Remaining design review issue: Parquet writer PARQUET_2_0 vs format specification 2.6 terminology; verify supported logical type/codec feature contract rather than infer format version from enum. NP04 native logical and physical subchecks pass; final integrated review still required. No gate promoted.