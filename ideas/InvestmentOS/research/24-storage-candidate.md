# NP07 remediation candidate for P1 storage

2026-12-12 · D0-A · Data/SRE · author investigation against bab3b65. The [audit rejection](evidence/np07-audit-inventory.json) stands. This selects an experiment for the [physical](17-native-arrow-parquet-verification.md) and [logical](20-native-parquet-logical-verification.md) probes only.

Use one Arrow family at 60.2.0 for both probes. Pin DuckDB and its sys crate to 1.20001.0 for the physical probe only. The [DuckDB manifest](https://docs.rs/crate/duckdb/1.20001.0/source/Cargo.toml) accepts Arrow 60 and pins that sys version. [Parquet](https://docs.rs/crate/parquet/60.2.0/source/Cargo.toml) uses Arrow Data 60.2.0 and drops the direct thrift dependency. [libduckdb-sys](https://docs.rs/crate/libduckdb-sys/1.20001.0/source/Cargo.toml) drops the direct zip build dependency. Its archive includes duckdb.tar.gz. Test the bundled cc path with downloads disabled. Reject network access during build or execution. Inventory nested native sources separately.

Alternative screened in the crates.io index — Parquet 57.3.3 still requires thrift ^0.23 and DuckDB 1.10506.1 requires Arrow 58. Mixing these creates two Arrow families across the physical reader boundary. Prefer the common version above. If it fails, keep the backend blocked and review isolation through the existing storage port. Never silently switch readers.

## Observed package evidence

For each row read https://index.crates.io/{first two letters}/{next two letters}/{name}, select exact non-yanked version, compare SHA-256 of https://static.crates.io/crates/{name}/{name}-{version}.crate with cksum and inspect normalized Cargo.toml. All eight matched. Columns give name, version, SHA-256, declared license, minimum Rust, selected direct normal/build edges and bundled feature expansion. License declarations alone do not clear distribution.

```text
duckdb 1.20001.0 eb19e64a2117302336d7e1cc85156b04e7cc2e6fbd974df918cf3b90d35e9f05 MIT 1.88 [('arrow', '60'), ('libduckdb-sys', '=1.20001.0')] ['libduckdb-sys/bundled']
libduckdb-sys 1.20001.0 d1c27e11ec482b43f1e55c782835ec441b3f188a065bfa0d8962b1ba678711ed MIT 1.88 [] ['cc', 'dep:sha2']
parquet 60.2.0 6701f0dd63f5ee23a0f1f2865ff76825c301759d6ab649e3e5686cc32d066957 Apache-2.0 1.88 [('arrow-data', '60.2.0')] None
arrow 60.2.0 c5ae4998cf4c111d52898382fbe81f37213b1a420677f480c55925eddfd46217 Apache-2.0 1.88 [('arrow-data', '60.2.0')] None
arrow-data 60.2.0 d0a7becabdb9bf3fa058b55845c52e0f792bedc88fd0e28d6580c9730a902b60 Apache-2.0 1.88 [] None
arrow-array 60.2.0 a7a75080e8066219ed2d1e3b8fd2eb0b1a4b35d03b6fa87fb1035e93bd8dac95 Apache-2.0 AND MIT 1.88 [('arrow-data', '60.2.0')] None
arrow-buffer 60.2.0 6c6bf2edf52662586214410c6030204215453eb86b8715037e8951326e173b19 Apache-2.0 1.88 [] None
arrow-schema 60.2.0 3e7574c4175cc731e0d26a8384bc25d455c5e220250988a772c1af843592444b Apache-2.0 1.88 [] None
```

## Reject or accept the experiment

1. Generate separate new pilot locks. Diff activated features and reverse edges, including build and target dependencies. Reject residual vulnerable versions anywhere in the locks. Reassess chrono and paste warnings and any new findings. Save fresh audit database revision, full reports, license inventory and SBOM.
2. Repeat locked offline builds with the same descriptor and semantic expectations. Compare Arrow field metadata, decimals, time bounds, nulls, ordering, logical hashes and DuckDB readback. Distinguish changed physical bytes from changed logical results. Record peak memory and elapsed time. Preserve the original locks and evidence on failure.
3. Require integrated dependency review and NP08 offline reproduction before D0-A closure. Cargo is unavailable in this checkout's environment. Resolution, compilation, native execution and fresh audit remain unverified.
