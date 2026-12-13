# Collection design closure list · 2026-12-13

[Tasarım rehberi](../TASARIM.md)

Data · D-COL-09. One list of what still separates the data collection design from "complete with no known problems". The [live ledger](09-design-closure-ledger.md) and [register](card-register.json) stay authoritative; this list adds no card, gate or status. Review baseline: `work` at b146ebe (including the D-COL-08 review and the [joint native review](../research/32-joint-native-review.md)) plus PR #1.

## Closed in this pass

| Item | Evidence |
|---|---|
| COL-R14 SEC size cap: activation criterion and no quota burn after PARTIAL | [SEC profile](../research/05-sec-edgar-profile.md), [sec_operational.py](../fixtures/design/checks/sec_operational.py) |
| COL-R15 SEC acceptance zone not trusted until verified | Same |
| COL-R16 wire schema check prerequisite | Superseded by `work` N4: the check now runs without optional validators |
| Linux native provenance and licenses (D-COL-08 COL-R11 part) | [joint native review](../research/32-joint-native-review.md): AWS-LC sources matched upstream byte for byte; embedded DuckDB zstd 1.5.6 barred for product reads (N3) |
| D0A-L2 Windows prebuilt NASM objects | [supplement](../research/34-windows-native-supplement.md) |

Regression on this branch after merging `work`: 47/47 collection checks, 70/70 quality vectors, wire check 130 structural and 20 semantic without optional validators, all SQL and spec scripts exit 0, every manifest pin resolves.

## Disposition after branch integration

| ID | Kind | Owner | Unblock condition |
|---|---|---|---|
| COL-R12 | Design mapped | Data | [B11 target](07-release-and-product-roadmap.md) preserves Core exit tests and maps live coverage to conditional SourceOps 0.2.0, P0-05. Operational stages remain open. |
| D0A-M1 | Design decision | Data/Security | Accept only the transitive pin under the bounded reference disposition in review 32. Reject direct chrono and unreviewed application use. No product exception. |
| D0A-W1, D0A-T1 | Unsupported native profiles | Data/SRE | Windows, macOS, ARM and 32-bit native transport require actual target builds, reviewed native inputs including Windows NASM, and execution before support. Per [ADR-PLAT-001](17-rust-first-platform-portability.md), these block the affected targets. The design-time native reference is Linux x64. |
| SEC-A1 | Pre-activation evidence | Data | Confirm the 17:30 ET rollover rule in the EDGAR Filer Manual; measure companyfacts sizes and run the acceptance-zone check on real samples. Needs network access to sec.gov, which this environment refuses. Blocks only sec_edgar_v1 activation. |
| RIGHTS-1 | Pre-activation evidence | Data | Refresh BLS and SEC terms documentation. Blocks only live activation, not offline design. |
| D-REV-P0, D-REV-P1 | Organiser review | Codex | See [current ledger](09-design-closure-ledger.md) and ADR-REV-002. |

Implementation stays blocked until all eight design gates and applicable readiness checks pass. Live collection stays a separate decision per dataset and operation.
