# ADR-PLAT-001 — Rust-first portable architecture

Date: 2026-12-12. Owner requests Rust wherever practical, other tools where necessary, and compile/run support across Linux, Windows, macOS, x86/x64, ARM and other viable platforms. Extends B01/B02/B04/B10 of [baseline](00-baseline.md), original blob 37543a073965543ad2b477b9f994bc57c1377d84, and COL-001. Linux x64 remains the initial reference workload, not the only supported design target. No application coding or new product/gate.

## Target profiles and matrix

| Platform | Rust target | Intended profile | Test route |
|---|---|---|---|
| Linux x64 | x86_64-unknown-linux-gnu | full | ubuntu-24.04 native |
| Linux ARM64 | aarch64-unknown-linux-gnu | full | ubuntu-24.04-arm native |
| Windows x64 | x86_64-pc-windows-msvc | full | windows-2025 native |
| Windows ARM64 | aarch64-pc-windows-msvc | full | windows-11-arm native |
| macOS Intel | x86_64-apple-darwin | full | macos-15-intel native |
| macOS Apple Silicon | aarch64-apple-darwin | full | macos-15 native |
| Linux x86 | i686-unknown-linux-gnu | portable-light | multilib, 32-bit process on x64; native device before certification |
| Linux ARMv7 hard-float | armv7-unknown-linux-gnueabihf | portable-light | cross GCC + QEMU user, native device before certification |
| Windows x86 | i686-pc-windows-msvc | portable-light | WOW64 process; native device before certification |
| Linux musl variants, RISC-V64, others | exact target to qualify | extension candidate | separate evidence |

These are design targets, not certified binaries. Not all OS/architecture combinations exist in current supported OS releases. Exact minimum ISA, OS, libc, kernel, SDK, linker and distribution ABI per target require evidence. No implied support for obsolete ARM sysroots, embedded Linux without required OS facilities, Android/iOS, or universal static linking. Rust platform tiers do not certify dependencies. Approved Apple SDKs only on permitted hosts.

- Full: Rust core and acquisition, SQLite + Arrow/Parquet and approved DuckDB backend; other products per release gates.
- Portable-light: common contracts, canonical JSON, checked numeric/time primitives, CLI, fetch-only connectors, bounded local SQLite/evidence where individually qualified. DuckDB, Python, GUI, GPU and service manager not mandatory. DuckDB does not officially support 32-bit; alternate bounded Rust analytics must pass existing storage/math port conformance, or an explicitly configured remote analytical worker may serve typed requests within rights. Unsupported capability returns explicit error; no silent fallback, approximation or missing records.
- Build features explicitly separate optional backends and workers. Capability manifest records target triple, profile, features, backend and schema versions, minimum environment and actual build/run evidence. Configuration cannot enable absent features. No change to frozen v1 wire/config schema without exact reviewed change control.
- Use fixed-width portable data types, checked usize conversions, explicit byte order, decimal precision and canonical hashes. Never persist pointer-width types. Domain crates must not import OS-specific APIs directly. Platform ports are narrow, injected adapters with shared semantic tests.
- Rust-first, not language purity: audited native SQLite/DuckDB C/C++ behind narrow FFI; Python scientific workers and TypeScript UI optional; shell, PowerShell, CMake and platform tools permitted for provisioning/build/testing. No mandatory Python base runtime. Document any non-Rust dependency with license, ABI, resource needs, failure boundary and maintenance justification. Reuse mature tools.

## Platform boundaries

| Port | Linux reference | Windows candidate | macOS candidate |
|---|---|---|---|
| Paths | XDG, owner-only | LocalAppData/known folders + ACL | Application Support/Caches/Logs + owner-only |
| Local IPC | UDS + kernel peer UID | named pipes + explicit DACL + actual client token/SID | UDS + verified peer credentials (getpeereid) |
| Credentials | systemd credentials or reviewed OS keyring | DPAPI/Credential Manager | Keychain |
| Private store/backups | verified encrypted volume (LUKS2) | verified encrypted volume (BitLocker or reviewed equivalent) + ACL | verified encrypted APFS volume or FileVault-backed volume |
| Lifecycle | systemd optional, foreground CLI | Windows Service or foreground CLI | launchd or foreground CLI |
| Durable filesystem | fsync/rename/directory sync, local locks | FlushFileBuffers/replace and share/locking semantics | file/directory durability, APFS semantics |

Candidate adapters require actual platform-specific validation. Credential encryption alone does not establish encrypted database/backup storage. No plaintext fallback. Deny private creation when key, encryption, peer identity or mount/volume proof unavailable; public-only mode remains permitted. OS-local identity is actual kernel identity, not request payload. Same-user/root/administrator threat boundary remains explicit. Preserve no-network boot and deny-by-default egress. Do not assume POSIX durability or Unix permissions on Windows.

## Build and execution verification

```mermaid
flowchart TD
  A["Common Rust contracts and domain crates"] --> B["Explicit capability profile"]
  B --> C["Full 64-bit"]
  B --> D["Portable-light 32-bit"]
  C --> E["SQLite + Arrow/Parquet + qualified DuckDB"]
  D --> F["SQLite / bounded Rust ports"]
  E --> G["Target platform adapters"]
  F --> G
  G --> H["Compile + link"]
  H --> I["Native or labelled emulated execution"]
  I --> J["Contract, backend, security and recovery evidence"]
  J --> K["Target-specific release qualification"]
```

Single orchestrated CI matrix, not a claim that one host runs all foreign binaries. Native standard runners preferred, cross toolchain only where necessary. Fail-fast false so one platform does not mask others. Record exact Rust/toolchain, lock, target/host, linker, native dependency features, binary digest, build and run exit codes, execution mode and logs. Three distinct milestones: (1) isolated compiler/portable primitive probe, (2) native dependency/backend and OS-security compatibility, (3) actual product test and package/installation/upgrade qualification. Passing (1) is not passing (2) or (3). Keep per-target support status explicit, not blanket green. Missing SDK/runner or feature mismatch is a blocker for that target, never a skipped pass. Native release validation mandatory for emulated targets. CI credentials read-only, no deployment, paid runner, provider access or user secrets in pilot.

## Stage integration

P0: portable contracts, toolchain/target/profile design, platform ports and candidate dependency probes. P1: storage, acquisition and data integrity conformance across selected profile/backend combinations. P2–P5: portable domain/workflow tests, optional worker interfaces. P6: IPC, credential and encrypted-store verification per platform, packaging/install/service lifecycle/upgrade and rollback, release build matrix. P7: operation, capacity, recovery and extension governance. Actual production tests at corresponding release gates; current design-time mandatory native reference checks remain in D0-A. A target not qualified cannot be advertised supported. No requirement to run full DuckDB on unsupported 32-bit. No extra product, gate or separate implementation repository.

Sources checked 2026-12-12: [Rust target support](https://doc.rust-lang.org/rustc/platform-support.html), [DuckDB unsupported platforms](https://duckdb.org/docs/current/dev/building/unofficial_and_unsupported_platforms), [GitHub standard runner labels](https://docs.github.com/en/actions/reference/runners/github-hosted-runners). Candidate runner labels are subject to availability. Current initial probe uses previous Rust 1.100.1 pilot, not a final approved product toolchain. 
