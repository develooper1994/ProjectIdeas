# Dependency and native-engine research — 2026-12-08

Status: documented selection for compatibility pilot; not a resolved Cargo.lock or security certification.

## Binding design decision DEP-001
Reference host Ubuntu 24.04 LTS x86_64, 4 cores, 8 GiB RAM, local SSD, glibc; Rust 1.100.1, edition 2024, workspace resolver 3. Rust release announced 2026-11-27: https://blog.rust-lang.org/2026/11/27/Rust-1.100.1/. Candidate minimum versions are not a permanent security allowlist. Pin direct and transitive versions, feature flags, native engine versions and build checksums after compatibility/advisory screening. Do not resolve dependencies independently in implementation cards.

| Component | Proposed pilot version / settings | Source / validation |
|---|---|---|
| Rust | =1.100.1, rustfmt/clippy | official release above; cargo metadata and clean build |
| rusqlite | =0.43.0, bundled, backup; version and feature closure must be verified | https://docs.rs/crate/rusqlite/0.43.0 ; inspect actual libsqlite3-sys, linked SQLite and license |
| DuckDB | =1.4.5 (1.4 LTS branch), bundled; disable autoload/autoinstall external extensions; Arrow major 56 candidate, exact compatible patch verified by resolver | https://docs.rs/crate/duckdb/1.4.5 ; check native C API/version, features, memory and offline Parquet scan |
| rust_decimal | =1.43.0 candidate, serde string representation, checked arithmetic | https://docs.rs/crate/rust_decimal/1.43.0 ; prove decimal precision and overflow handling |
| axum | =0.8.9 candidate, Edge-only | https://docs.rs/crate/axum/0.8.9 ; security and TLS/auth review |
| JSON Schema | Draft 2020-12, local resolution only; format assertion explicitly enabled, no remote reference fetch | https://json-schema.org/draft/2020-12 ; choose exact validator crate in compatibility pilot |

Remaining direct dependencies (serde, serde_json, uuid, time, sha2, tokio, reqwest, Arrow/Parquet, schema validator, test framework, canonical JSON library, zstd) must be pinned in dependency lock evidence. No arbitrary latest version selection by coding agent. Dependency pilot may use isolated throwaway minimal examples only, not application code. For every direct and transitive package record resolved version, checksum, license expression, RustSec/advisory status and enabled features; native sources and toolchain similarly tracked. Reject unreviewed copyleft/conflicting obligations or unresolved critical vulnerability; exceptions require explicit review. Do not label this pilot a successful build.

## Critical finding DEP-002: SQLite WAL reset
Primary SQLite documentation https://www.sqlite.org/wal.html#the_wal_reset_bug documents a rare corruption race in WAL mode when multiple connections write/checkpoint concurrently. The fix is in 3.51.3 and later, with 3.44.6 and 3.50.7 backports. https://sqlite.org/releaselog/3_53_4.html confirms 3.53.4 includes the fix. Require linked SQLite >=3.53.4 for initial pilot (a conservative project minimum, not the first fixed version), explicit runtime SELECT sqlite_version(), sqlite_source_id(); reject below minimum even if wrapper version is correct. Review current advisories and patch release before release. Never rely on distro SQLite solely by package name. If bundled candidate fails minimum, block and pick an audited compatible version, not an unpatched engine.

Set per-connection foreign_keys=ON, busy_timeout=5000ms; writable connection synchronous=FULL and WAL; one writer actor, serialized writer/checkpoint, reader snapshot duration bounded. SQLite WAL transactions are not atomic across ATTACHed database files. Private ledger and metadata/outbox have separate transactions; no cross-database atomicity assumption, use durable idempotent outbox/reconciliation. No NFS. Verify engine version at boot, backup/restore, concurrent writer/checkpoint stress and integrity_check. If private encryption unavailable, do not create plaintext private database.

## Pilot acceptance
1. Resolve in disposable workspace; capture Cargo.lock and cargo metadata --locked --format-version 1, cargo tree --locked -e features, rustc -Vv and native versions; run cargo audit and license/SBOM tooling with database date recorded.
2. Build and run tiny dependency smoke tests (SQLite version and WAL/backup, decimal string round-trip, Arrow/Parquet write/read through DuckDB, offline schema validation, HTTP loopback). No production code.
3. After cache provisioning run cargo test --locked --offline; no extension download. Capture peak RAM/build time and test outputs. Require <=8 GiB reference host or document packaging/build-host exception.
4. Independent reviewer approves dependency lock, source checksums, licenses and safety settings. Current state BLOCKED: no compatibility build, exact transitive lock, advisory audit or independent review has occurred.
