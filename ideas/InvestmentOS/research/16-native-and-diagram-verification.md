# Native NP03 and collection diagram verification — actual results

Date: 2026-12-12. Author-side evidence, not independent acceptance, production dependency approval, or coding authorization.

## Immutable execution inputs

- [GitHub Actions run 48974363766](https://github.com/develooper1994/ProjectIdeas/actions/runs/48974363766), isolated branch; both jobs completed successfully.
- Workflow commit `72c1ef949393c3b18dca7c4d56635509e013f4ca`, blob `d2c815921a6eb2b9426f8f91ae1801be985e390c`; review commit `86e3d7392dbc5bfd7211b1827cd7bab94c98f6aa`.
- Previous run 48948522379 failed at migration assembly wrapper assertion, not linked SQLite compatibility. Corrected pilot blob `56067956a586ccbe5f5da1073be88cbd9b8873d3`; exact existing migration manifest blob `7005b4b1a17ee673f6bcee48c609fd0b3e24964d`. The unique transaction wrapper follows an initial SQL comment; remove only that exact wrapper and final COMMIT as specified by the reference. No migration changes.
- Local author independently reconstructed 11 source Git hashes and 7 assembled SHA-256 hashes; 18/18 matched. Runner repeated exact assembly successfully.

## NP03 — native SQLite partial pass

[Job 150632241619](https://github.com/develooper1994/ProjectIdeas/actions/runs/48974363766/job/150632241619) completed SUCCESS; actual log `NATIVE_SQLITE_ASSERTIONS_PASS` and `NP03_PARTIAL_PASS`. Rust 1.100.1 (20ddd0171), Cargo 1.100.1, rusqlite 0.43.0 (bundled, backup, default features false), libsqlite3-sys 0.40.0, linked SQLite 3.54.1 (minimum 3.53.4 satisfied). SQLite source ID: `2026-10-16 14:45:20 555e07ef33f69a0957d24d8e555b702464a131d6f1607f4c3c1e4551e8e6ca76`.

Actual native assertions: WAL, FULL synchronous and FK settings; all seven migration prefixes and 55 user tables, seven migration records, exact 6-to-7 upgrade/rollback with preserved source row, native reader snapshot isolation during writer commit, passive/truncate checkpoint execution, native online backup, foreign key and integrity checks; exact schema fingerprint parity **7/7**. Build with resolved lock, then offline locked execution. [Recovered pilot Cargo.lock](evidence/np03-Cargo.lock), SHA-256 `6598dc95d246a911796242f8c5f263cf1c0f10e82e30b514f87a66da5a0f72d5`; reconstructed from complete runner log and independently rehashed against reported digest (known-answer SHA-256 check passed). This is the disposable probe lock only, not approved product lock or SBOM.

Remaining: full NP03 fault/concurrency stress and all applicable NP01/02/04–08, license/advisory/SBOM, Arrow/Parquet/DuckDB and canonicalization/security checks, independent review. D0-A remains blocked; no P0-D/P1-D promotion.

## COL-001 — diagram author verification

[Job 150632241770](https://github.com/develooper1994/ProjectIdeas/actions/runs/48974363766/job/150632241770) completed SUCCESS; actual log `MERMAID_RENDER_PASS 7/7`. Exact diagram source Git blob `f4ce3fa3c231ecd4c4663441225cd780244c5535` at review commit above. Rendered each block separately using official Mermaid CLI image pinned by digest `sha256:30a3ca1a8af8632e9aee021e6a39738ff876239c5307f03734e89c5364ff5f38`, image ID `sha256:b01d20945c7f3f90655f54a239593d433cbeb77e0f54b3d1785a5b3d77ad01d3`. Offline rendering, each SVG parsed as XML and verified SVG root/viewBox. Local copy independently matched all seven runner source SHA-256 values. This proves renderability and exact input identity; not human visual inspection of SVG layouts or independent architectural review. Generated SVGs were disposable; the editable Mermaid source remains authoritative.

| Diagram | Source SHA-256 | Rendered SVG SHA-256 | SVG bytes |
|---|---|---|---:|
| 1 | `5b344970c353a77e9e13925be39558e0c47378be2a3352ab84c3eb12c5a1b067` | `dd23f0d0f139b797f69ae21aa926b47ac86b21933c6a16f3ae70be6796240955` | 228601 |
| 2 | `41217473adcfabf321abb5d100063f13d6718d1d0aa29c6c542606e7d92f2299` | `4772226ed77164c3a9e97300da6bd6988ea73e75dd2c76226b60efebb35b59ff` | 213843 |
| 3 | `b9125d25acce38045588071ae51a1f3a0fac9a99a5c87ea6accc0e757c1fe7b2` | `180490509a1812b6acac4bd16a7e312a43983a08e3478689565c8e5b018a2484` | 216253 |
| 4 | `2642311c0e3dacaab9c22ddef60ea18d6a648e4729f37d9575f46706ce6be1b7` | `abd2e9850f381479f1971a17e8915aa18483ac090b15ed17e702dc1ce3520e68` | 240089 |
| 5 | `b4079e3e0eda1e7f2a0edf43d7b8ad7b0eb3a0faf6a79fd63042764ddbde26e4` | `66b3a4223a546bc76d6e845662a09a4382816f1b23418ab3f5a67ad296a834f5` | 202002 |
| 6 | `5b47f91c3b7062bf5deec8131595eb55b950489ea494ca835b18beb6df85df59` | `076380b22837cbaef3b7e92ba5554b5ae4df921fb0bae4a36808f70ee08412c5` | 212277 |
| 7 | `d1137dca893c1a43e8cbfd8d9df50b506fb14eb01dadcc79a4b125ec6735efb0` | `444b1cdd611825a5513da352beafb074a0d059d5ca70bc2b2311fcb49ba688de` | 217716 |

Author semantic corrections: reservation denial branch, current authorization and fence check, distinction between revocation and stale worker/cancellation, eligible repair-only path, coverage proof committed with receipt/outbox, metadata-only trigger separate from ingestion, feedback does not independently authorize new fetch. Parent COL-001, pinned schemas, briefs and register remain unchanged. Do not repeat this verification without a new source change or concrete defect. P1 review includes COL-F01/F02 ownership reconciliation.
