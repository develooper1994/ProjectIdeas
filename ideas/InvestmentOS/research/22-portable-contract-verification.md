# ADR-PLAT-001 — Nine-target portable Rust contract verification

Date: 2026-12-12. Actual compiler and contract execution evidence, not full backend, operating-system security or product certification.

Original [matrix 48994267863](https://github.com/develooper1994/ProjectIdeas/actions/runs/48994267863), workflow commit 597e9cb138bad71c946e1a0ed382a92fe2a2deaf, Git blob 32676685b3e9501f6c992e7f67a617c3bd99447f. Exact probe source commit 4894270255ef00ae8cc9531ce11d6aa0a9d58263, source blob bb0aec0265235d4f347d9d19511f9f6cc6c0e4c9; review commit 87c4bc1cc9a8f1a0566bd19a7416f24c1797f95f. All builds use Rust 1.100.1 and the exact retained [NP05 lock](evidence/np05-Cargo.lock), SHA-256 324ea3f9e6f550919ccf45d5dc1253569c9074843cac050a2fbe0083aaf7e8d1, verified pre/post build, same six exact fixture/schema inputs and no changed test expectations.

ARMv7 first job 150695658979 failed before compilation: target-only cargo fetch omitted a host dependency cpufeatures 0.3.2, offline build exit 101. Changed only cache population to cargo fetch --locked for complete host/target graph. Bounded [ARMv7 retry 48995099516](https://github.com/develooper1994/ProjectIdeas/actions/runs/48995099516), commit bfcd5c31f1c1460cf1068fcd7d8a59477c34fcb7, succeeded. No other target rerun. Original workflow remains failed as historically observed.

| Target | Execution mode | Job | Build seconds | Binary SHA-256 |
|---|---|---:|---:|---|
| aarch64-apple-darwin | native | 150695659043 | 41.03 | `34ba8efb4956292312ba78a3067aa8ad5ba28e04342fb03627c4beb025aa2a65` |
| aarch64-pc-windows-msvc | native | 150695658890 | 53.08 | `8975de8a5b2810e5b9dfe975b4d9dbc5bfdaee306bff3c0e16b307867efbbf23` |
| aarch64-unknown-linux-gnu | native | 150695658731 | 25.49 | `ad9c9d76f1317b8fb10475426a9edf4648f18b3bb3c9180884f946acb751c383` |
| armv7-unknown-linux-gnueabihf | qemu-user | 150698297920 | 23.57 | `b53afca7501cf678e762fba22a01e9f18e1d8a1c6c2dc39bc68c292a07940b27` |
| i686-pc-windows-msvc | wow64 | 150695659111 | 30.73 | `7b4c0f68c232ef5fcf73a9ff90b5f7676bb8bb49a41204f50a77e2aa5863ce69` |
| i686-unknown-linux-gnu | 32bit-on-x64 | 150695659228 | 21.36 | `8f4a7e1c2895cd45a62deb197ab364948e7634af780dced2bf317e3fadd80539` |
| x86_64-apple-darwin | native | 150695658981 | 230.49 | `6edb63083c2d5f52a465fd2459af66812296f606a8ae593da29d2c4cf7c77c7b` |
| x86_64-pc-windows-msvc | native | 150695658938 | 41.53 | `cd0e07962b27ca2273f6fa8d39f77afee13b008b41696d26c128cb6e7e11625a` |
| x86_64-unknown-linux-gnu | native | 150695658946 | 19.0 | `589d6bccc5101ce355e51fe92396f452711377bd83d9a293bf3c09819cf08edd` |

Actual 9/9 compiled and ran; all nine logs contain NP05_SCHEMA_CASES_PASS 71 and NP05_PARTIAL_PASS (639 structural fixture executions total, 71 distinct cases), plus canonicalization/strict JSON, decimal/time/UUID and three PIT row content hashes in each original probe. Six native 64-bit hosts; Linux i686 32-bit process on x64; ARMv7 QEMU user; Windows i686 WOW64. All exact binary SHA-256 values captured from logs; binaries not retained, build duration not a performance benchmark. No native physical 32-bit device test. No full SQLite/Arrow/Parquet/DuckDB on foreign targets yet, no OS-specific encryption/credential/IPC checks outside Linux x64, no package/installation/upgrade or release qualification. Network-isolated Linux reference evidence separate; matrix executable has local-only schema resolver, no network namespace enforcement across all hosts. Do not claim full NP05 or D0-A closure based on this. Target support remains provisional under [ADR-PLAT-001](../planning/17-rust-first-platform-portability.md).
