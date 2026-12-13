# Collection design closure list · 2026-12-13

Data · D-COL-09. One list of what still separates the data collection design from "complete with no known problems". The [live ledger](09-design-closure-ledger.md) and [register](card-register.json) stay authoritative; this list adds no card, gate or status. Review baseline: `work` at 435bc1e (including the D-COL-08 owner-delegated review) plus PR #1.

## Closed in this pass

| Item | Evidence |
|---|---|
| COL-R14 SEC size cap: activation criterion and no quota burn after PARTIAL | [SEC profile](../research/05-sec-edgar-profile.md), [sec_operational.py](../fixtures/design/checks/sec_operational.py) |
| COL-R15 SEC acceptance zone not trusted until verified | Same |
| COL-R16 wire schema check prerequisite | [review](../research/33-collection-readiness-review.md) |
| D0A-L1–L3 integrated license, prebuilt object and lock-only decisions | [inventory](../research/32-d0a-integrated-inventory.md) |

Regression on this branch after merging `work`: 47/47 collection checks, 70/70 quality vectors, all SQL and spec scripts exit 0, every manifest pin resolves.

## Still open

| ID | Kind | Owner | Unblock condition |
|---|---|---|---|
| COL-R12 | Scope decision | Owner | Choose: defer stage-1 US multi-asset collection to a named release and amend Core exit criteria, or add a bounded P1 market-price scope with exact free lawful bindings and an option-chain archive decision. |
| D0A-M1 (part of D-COL-08 COL-R11) | Design decision | D0-A reviewer under ADR-REV-002 | Decide the chrono disposition: bounded transitive exception or wait for an upstream arrow-rs replacement. |
| D0A-N1 | Evidence | Data/Security | Native advisory and provenance review of activated aws-lc-sys and zstd-sys sources, same method as the DuckDB NP07 review. |
| D0A-T1 | Evidence | Data/SRE | Build and run evidence for 32-bit portable-light targets that include the transport graph (aws-lc-sys needs a C toolchain and CMake there). |
| SEC-A1 | Pre-activation evidence | Data | Confirm the 17:30 ET rollover rule in the EDGAR Filer Manual; measure companyfacts sizes and run the acceptance-zone check on real samples. Needs network access to sec.gov, which this environment refuses. Blocks only sec_edgar_v1 activation. |
| RIGHTS-1 | Pre-activation evidence | Data | Refresh BLS and SEC terms documentation. Blocks only live activation, not offline design. |
| D-REV-P0, D-REV-P1 | Review | Organiser under ADR-REV-002 | After D0A-M1, D0A-N1 and D0A-T1, freeze one commit and record the delegated reviews over collection and storage together. |

Implementation stays blocked by the global design gates until D-REV-P0 and D-REV-P1 pass. Live collection stays a separate decision per dataset and operation.
