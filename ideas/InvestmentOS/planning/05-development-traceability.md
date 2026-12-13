# Development traceability

Status: design coverage mapping, not verified implementation. MasterPlan R01–R15 and T01–T20 retain their meaning; legacy Traceability.md is preserved. Card detail and specification link in DevelopmentPlan.md. No requirement is marked implemented.

| Requirement | Primary cards | Validation | State |
|---|---|---|---|
| R01 Source discovery, legal collection and fallback | P0-03,P0-05,P1-02,P1-06,P1-08 | T01–T04,T16; SRC-001, [B11 stages 0–1 and archive coverage](07-release-and-product-roadmap.md) | Planned |
| R02 Temporal entities, actions and graph | P1-01,P1-03,P3-03 | T01,T02,T04,T12 | Planned |
| R03 Evidence and research exchange | P2-04,P2-05 | T04,T05,T09,T19 | Planned |
| R04 Agent orchestration and routing | P1-05,P2-01,P2-03,P6-01 | T07–T09,T12 | Planned |
| R05 Domain intelligence | P2-06,P3-01–P3-06 | T04,T05,T10,T19 | Planned |
| R06 Forecasting and causal/historical analysis | P4-01,P4-02,P4-04–P4-06 | T02,T10–T12 | Planned |
| R07 Strategy lifecycle and benchmarks | P4-03,P4-04,P4-07 | T11,T12,T15 | Planned |
| R08 Synthesis, thesis and contradictions | P2-07,P3-06,P5-03 | T04,T05,T10,T19 | Planned |
| R09 Accounting, IPS, risk, portfolio decisions | P5-01–P5-06 | T06,T07,T19,T20 | Planned |
| R10 Meta intelligence and RSI | P7-01–P7-03 | T08,T09,T15,T19 | Planned |
| R11 Optional interfaces and user choice | P1-04,P6-02,P6-04 | T05,T17,T20 | Planned |
| R12 Security, rights, resilience, cost | P0-02,P0-04,P1-05,P1-07,P6-01,P6-03 | T07–T09,T13–T18,T20 | Planned |
| R13 Economic Digital Twin | RD-D,RD-01,RD-02 | T02,T10,T12; accounting identity and independent benchmark | Parked |
| R14 Execution/distribution | EXT-D,EXT-01,EXT-02 | T07,T08,T16,T20 | Parked |
| R15 Reuse/replaceability | P0-01,P6-04,P7-04,EXT-03 | Contract, offline and migration parity | Planned / parked extension |

## Legacy Core mapping
CORE-F1 P1-01; F2 P1-01/03; F3 P5-03; F4 P5-02; F5 P5-04/06; F6 P2-07/P6-01; F7 P4-02; F8 P1-04/P6-02; F9 P2-02/P5-05; F10 P0-03/P0-05/P1-06 (original publishers only, SRC-001 supersedes FRED assumption). CORE-N1 P2-02/04; N2 P0-02/P2-03; N3 P2-07/P6-01; N4 P1-05/P6-03; N5 P0-02/P0-04/P5-01/P6-02; N6 P0-01/P0-04; N7 P1-07/P6-03; N8 P2-02/P4-04. Legacy detailed acceptance tests remain required unless superseded by explicit B01–B12/SRC-001. New scope shall never silently replace an existing requirement. Per-department metric/test coverage and machine-readable mapping require P3-D.

## Test ownership
T01 P1-01/06; T02 P1-03/P4-01; T03 P1-02/08; T04 P1-06/P2-04/P3-03; T05 P2-05; T06 P5-01/06; T07 P0-02/P1-05/P5-02/06; T08 P0-02/P2-03/P7-01; T09 P2-01/03/P6-01; T10 P4-02/06; T11 P4-01/03/04; T12 P2-02/P4-03; T13 P2-01/P6-01; T14 P0-04/P6-03; T15 P7-02; T16 P0-03/P1-05/P6-04; T17 P6-02; T18 P1-07/P6-03; T19 P5-06/P7-03; T20 P5-06/P6-02/EXT-D. All expected, none executed. Each must have exact fixture, expected output, command and independent result before release.

## Remaining closure
This mapping is group-level and reviewed by the planning author only. P0-D and each phase design gate must freeze requirement-level test IDs and exact machine-readable contracts, enumerate legacy subrequirements (including every specialist department, source family and UX state), and independently verify no omitted scope. Do not interpret mapped as implemented, ready, or externally validated.


## P0/P1 leaf trace checkpoint — 2026-12-10

[Canonical register](card-register.json) expands 28 P0/P1 leaf cards. Parent requirement/test mapping remains authoritative; each child inherits its parent's coverage and has its own observable acceptance in [leaf briefs](11-P0-P1-leaf-briefs.md). [Pinned manifest](p0-p1-brief-manifest.json) freezes exact allowed files, commands and candidate input refs; [planning tool contract](12-planning-tool-contract.md) specifies trace/readiness/release checks. Group mapping parity and expanded graph verified against 90 IDs. No native implementation/test coverage or independent review claimed. Do not double count inherited groups as new tests. Other phase detailed coverage remains open.
