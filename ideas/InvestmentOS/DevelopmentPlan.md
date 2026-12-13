# Development plan — navigation and dependency register

[Tasarım rehberi](TASARIM.md)

Status: PROPOSED design, 2026-12-08. No application code authorized until core design gates. Read [engineering baseline](planning/00-baseline.md), [storage](planning/01-storage.md), [products](planning/02-products.md), [contract book](planning/03-contract-book.md), [source rights](research/02-source-rights.md) and [review/closure ledger](planning/04-review-and-closure.md). [MasterPlan](MasterPlan.md) is the vision/architecture baseline with documented overrides; [AGENTS](AGENTS.md) mandates checkpoints.

## Latest design evidence

See [P0/P1 design checkpoint](planning/06-P0-P1-design-checkpoint.md), [implementation handoff](specifications/09-P0-P1-implementation-handoff.md), [metadata and ports](specifications/10-P1-metadata-and-ports.md), [P0 schema](contracts/v1/p0.schema.json), [P1 schema](contracts/v1/p1.schema.json), [P0 fixture](fixtures/design/p0-capability.json) and [P1 fixture](fixtures/design/p1-pit.json). These refine existing cards; 0 READY. No core design gate closed.

## Release and product ownership

[Release and product roadmap](planning/07-release-and-product-roadmap.md) and [card register](planning/card-register.json) assign every parent card and existing subcard a target integrated/product version, product owner and prerequisites. 62 parent cards + 28 subcards; all remain design-only. The register is authoritative for release assignments and expanded graph checks.

## Phase index

| Phase | Cards | Technical design | Gate |
|---|---:|---|---|
| [P0-foundation](phases/P0-foundation/Cards.md) | 6 | [Specification](specifications/00-engineering-and-security.md) | P0-D |
| [P1-evidence-data](phases/P1-evidence-data/Cards.md) | 9 | [Specification](specifications/01-data-and-storage.md) | P1-D |
| [P2-research-runtime](phases/P2-research-runtime/Cards.md) | 8 | [Specification](specifications/02-runtime-and-research.md) | P2-D |
| [P3-global-intelligence](phases/P3-global-intelligence/Cards.md) | 7 | [Specification](specifications/03-market-and-world-intelligence.md) | P3-D |
| [P4-quant-lab](phases/P4-quant-lab/Cards.md) | 8 | [Specification](specifications/04-forecast-and-quant.md) | P4-D |
| [P5-portfolio-decisions](phases/P5-portfolio-decisions/Cards.md) | 7 | [Specification](specifications/05-portfolio-risk-and-policy.md) | P5-D |
| [P6-continuous-ops](phases/P6-continuous-ops/Cards.md) | 5 | [Specification](specifications/06-operations-and-evolution.md) | P6-D |
| [P7-controlled-evolution](phases/P7-controlled-evolution/Cards.md) | 5 | [Specification](specifications/06-operations-and-evolution.md) | P7-D |
| [RD-economic-twin](phases/RD-economic-twin/Cards.md) | 3 | [Specification](specifications/08-extension-boundaries.md) | RD-D |
| [EXT-optional-products](phases/EXT-optional-products/Cards.md) | 4 | [Specification](specifications/08-extension-boundaries.md) | EXT-D |

62 unique cards; 10 design gates; 9 parked; 53 planned; 0 READY. Automated read-back graph check: duplicate IDs 0, unknown dependency IDs 0, cycles 0, missing phase specification links 0. This is a documentation check, not runtime validation.

## Dependency register
| Card | Owner | Prerequisites | Status |
|---|---|---|---|
| [P0-D — Design gate, no code](phases/P0-foundation/Cards.md) | Architect + independent reviewer | None | [VERIFIED](planning/20-design-acceptance.md) |
| [P0-01 — Workspace and CI](phases/P0-foundation/Cards.md) | Architect | P0-D | PLANNED |
| [P0-02 — Threat model and capability broker contract](phases/P0-foundation/Cards.md) | Security | P0-D, P0-01 | PLANNED |
| [P0-03 — Source registry and acquisition research](phases/P0-foundation/Cards.md) | Data | P0-D, P0-01 | PLANNED |
| [P0-04 — Local deployment, backup and fault harness](phases/P0-foundation/Cards.md) | SRE | P0-D, P0-01 | PLANNED |
| [P0-05 — Early lawful archive schedule](phases/P0-foundation/Cards.md) | Data + SRE | P0-03, P0-04, P1-02, P1-06 | PARKED |
| [P1-D — Design gate](phases/P1-evidence-data/Cards.md) | Data + Architect + Security | P0-D | [VERIFIED](planning/20-design-acceptance.md) |
| [P1-01 — Instrument registry and bitemporal observations](phases/P1-evidence-data/Cards.md) | Data | P1-D, P0-03 | PLANNED |
| [P1-02 — Raw CAS and canonical ingest](phases/P1-evidence-data/Cards.md) | Data | P1-01, P0-04, P1-05 | PLANNED |
| [P1-03 — Point-in-time query and manifest reader](phases/P1-evidence-data/Cards.md) | Data | P1-02 | PLANNED |
| [P1-04 — Offline CLI evidence report](phases/P1-evidence-data/Cards.md) | Product | P1-03, P1-06 | PLANNED |
| [P1-05 — Policy and configuration snapshots](phases/P1-evidence-data/Cards.md) | Risk + Security | P0-02, P1-D, P1-01 | PLANNED |
| [P1-06 — Initial source adapters and quality](phases/P1-evidence-data/Cards.md) | Data | P1-02, P1-03 | PLANNED |
| [P1-07 — Storage growth benchmark and compaction](phases/P1-evidence-data/Cards.md) | SRE + Data | P1-03, P1-06 | PLANNED |
| [P1-08 — SourceOps self-repair pilot](phases/P1-evidence-data/Cards.md) | Data + SRE | P1-06, P1-07 | PLANNED |
| [P2-D — Design gate](phases/P2-research-runtime/Cards.md) | AI + Research + Quant + Security | P0-D, P1-D | PLANNED |
| [P2-01 — Durable bounded workflow runtime](phases/P2-research-runtime/Cards.md) | AI | P2-D, P1-05 | PLANNED |
| [P2-02 — Financial Math and numeraire engine](phases/P2-research-runtime/Cards.md) | Quant | P2-D, P1-03 | PLANNED |
| [P2-03 — Tool registry and adaptive router](phases/P2-research-runtime/Cards.md) | AI + Security | P2-01, P0-02 | PLANNED |
| [P2-04 — Research Exchange and evidence lifecycle](phases/P2-research-runtime/Cards.md) | Research | P2-02, P2-03 | PLANNED |
| [P2-05 — Research vertical slice acceptance](phases/P2-research-runtime/Cards.md) | Independent verifier | P2-04 | PLANNED |
| [P2-06 — Initial reusable research packs](phases/P2-research-runtime/Cards.md) | Economist + Quant | P2-04 | PLANNED |
| [P2-07 — Thesis-as-code and trigger evaluator](phases/P2-research-runtime/Cards.md) | Research + Risk | P2-04, P1-05 | PLANNED |
| [P3-D — Design gate](phases/P3-global-intelligence/Cards.md) | Economist + Data + Quant | P0-D, P2-D | PLANNED |
| [P3-01 — Event calendar and surprise](phases/P3-global-intelligence/Cards.md) | Economist | P3-D, P2-05 | PLANNED |
| [P3-02 — Liquidity and cross-asset transmission](phases/P3-global-intelligence/Cards.md) | Economist + Quant | P3-01, P2-02 | PLANNED |
| [P3-03 — Temporal World Graph](phases/P3-global-intelligence/Cards.md) | Data + Research | P3-D, P2-04 | PLANNED |
| [P3-04 — Expectations, valuation and market behavior](phases/P3-global-intelligence/Cards.md) | Economist + Quant | P3-01, P2-06 | PLANNED |
| [P3-05 — Domain expansion and alternative/social signals](phases/P3-global-intelligence/Cards.md) | Research | P3-03, P3-04 | PLANNED |
| [P3-06 — Coverage, opportunity discovery and synthesis](phases/P3-global-intelligence/Cards.md) | Research + AI | P3-03, P3-05 | PLANNED |
| [P4-D — Design gate](phases/P4-quant-lab/Cards.md) | Quant + independent verifier | P0-D, P1-D, P2-D | PLANNED |
| [P4-01 — PIT dataset and split builder](phases/P4-quant-lab/Cards.md) | Quant + Data | P4-D, P1-03 | PLANNED |
| [P4-02 — Forecast, resolution and calibration](phases/P4-quant-lab/Cards.md) | Quant | P4-01, P2-02 | PLANNED |
| [P4-03 — Event-driven backtest reference engine](phases/P4-quant-lab/Cards.md) | Quant | P4-01, P2-02 | PLANNED |
| [P4-04 — Sealed validation and paper protocol](phases/P4-quant-lab/Cards.md) | Independent verifier | P4-02, P4-03 | PLANNED |
| [P4-05 — Causal and historical research toolkit](phases/P4-quant-lab/Cards.md) | Quant + Economist | P4-01, P3-06 | PLANNED |
| [P4-06 — Scenario engine and uncertainty](phases/P4-quant-lab/Cards.md) | Quant + Research | P4-02, P3-06 | PLANNED |
| [P4-07 — Strategy lifecycle and external benchmarks](phases/P4-quant-lab/Cards.md) | Quant | P4-03, P4-04 | PLANNED |
| [P5-D — Design gate](phases/P5-portfolio-decisions/Cards.md) | Portfolio + Risk + Security | P0-D, P1-D, P2-D, P4-D | PLANNED |
| [P5-01 — Private double-entry ledger and reconciliation](phases/P5-portfolio-decisions/Cards.md) | Portfolio | P5-D, P1-01, P0-04 | PLANNED |
| [P5-02 — Independent exposure and hard risk gates](phases/P5-portfolio-decisions/Cards.md) | Risk | P5-01, P1-05, P2-02 | PLANNED |
| [P5-03 — Decision synthesis and alternatives](phases/P5-portfolio-decisions/Cards.md) | Portfolio + Research | P5-02, P4-04, P3-06 | PLANNED |
| [P5-04 — Dynamic IPS and behavioral journal](phases/P5-portfolio-decisions/Cards.md) | Portfolio + Risk | P5-02, P1-05 | PLANNED |
| [P5-05 — Performance, numeraire, tax and costs](phases/P5-portfolio-decisions/Cards.md) | Portfolio + Quant | P5-01, P2-02 | PLANNED |
| [P5-06 — Decision lineage and end-to-end acceptance](phases/P5-portfolio-decisions/Cards.md) | Independent verifier | P5-03, P5-04, P5-05 | PLANNED |
| [P6-D — Design gate](phases/P6-continuous-ops/Cards.md) | SRE + Product + Security | P0-D, P1-D, P2-D, P5-D | PLANNED |
| [P6-01 — Scheduler, event outbox and alert engine](phases/P6-continuous-ops/Cards.md) | SRE | P6-D, P5-06, P2-01 | PLANNED |
| [P6-02 — Edge API, CLI, MCP and PWA](phases/P6-continuous-ops/Cards.md) | Product | P6-D, P6-01 | PLANNED |
| [P6-03 — Operations, restore and observability](phases/P6-continuous-ops/Cards.md) | SRE + Security | P6-01, P6-02 | PLANNED |
| [P6-04 — Exports, interoperability and product packaging](phases/P6-continuous-ops/Cards.md) | Product + Data | P6-02, P6-03 | PLANNED |
| [P7-D — Design gate](phases/P7-controlled-evolution/Cards.md) | AI + Security + independent verifier | P0-D, P2-D, P4-D | PLANNED |
| [P7-01 — Candidate sandbox and artifact registry](phases/P7-controlled-evolution/Cards.md) | AI + Security | P7-D, P4-04, P6-01 | PLANNED |
| [P7-02 — Champion/challenger, promotion and rollback](phases/P7-controlled-evolution/Cards.md) | Independent verifier | P7-01 | PLANNED |
| [P7-03 — Meta intelligence and postmortem](phases/P7-controlled-evolution/Cards.md) | Research + Quant | P7-02, P5-06 | PLANNED |
| [P7-04 — Scale-out activation and dependency replacement tests](phases/P7-controlled-evolution/Cards.md) | Architect + SRE | P1-07, P0-04, P1-05 | PARKED |
| [RD-D — Research design gate](phases/RD-economic-twin/Cards.md) | Economist + Quant | P0-D, P1-D | PARKED |
| [RD-01 — Stock-flow consistent pilot](phases/RD-economic-twin/Cards.md) | Economist | RD-D, P1-03 | PARKED |
| [RD-02 — Ensemble and validation](phases/RD-economic-twin/Cards.md) | Quant + Economist | RD-01, P4-02 | PARKED |
| [EXT-D — Separate legal and security gates](phases/EXT-optional-products/Cards.md) | Security + Legal + Risk | P0-D, P5-D | PARKED |
| [EXT-01 — Paper execution adapter and reconciliation](phases/EXT-optional-products/Cards.md) | Risk + SRE | EXT-D, P5-06, P6-03 | PARKED |
| [EXT-02 — Data & Signal Marketplace pilot](phases/EXT-optional-products/Cards.md) | Security + Product | EXT-D, P6-04 | PARKED |
| [EXT-03 — Standalone product release evaluation](phases/EXT-optional-products/Cards.md) | Architect | P6-04, EXT-D | PARKED |

## Execution rules
1. Design-only first: P0-D → P1-D → P2-D → P3-D/P4-D → P5-D → P6-D/P7-D. All eight core design gates must be frozen and independently reviewed before application code starts. RD-D/EXT-D are separate nonblocking gates.
2. Implement READY cards in DAG order. Parked work not a phase blocker. P0-05 activates after P1-02/P1-06 and source approval; P7-04 may activate early on measured scale need. Individual strategy prospective validation gates promotion, not unrelated synthetic development.
3. Freeze exact interface, dependency locks, file paths, algorithm, fixtures and exact expected outputs, test command, rights/security, rollback and reviewer evidence before READY. Ambiguity creates design work; coding agent must not invent architecture.
4. Commit and push each coherent checkpoint. Preserve task status, test results and unresolved blockers. No force push or private data. Re-run graph and traceability after changes.
5. MVP is P1 + minimum P2 evidence-first vertical slice; the rest of the vision stays in backlog, not discarded.

## Topological order (one valid order, not a schedule)
P0-D → P0-01 → P0-02 → P0-03 → P0-04 → P1-D → P1-01 → P1-05 → P1-02 → P1-03 → P1-06 → P0-05 → P1-04 → P1-07 → P1-08 → P2-D → P2-01 → P2-02 → P2-03 → P2-04 → P2-05 → P2-06 → P2-07 → P3-D → P3-01 → P3-02 → P3-03 → P3-04 → P3-05 → P3-06 → P4-D → P4-01 → P4-02 → P4-03 → P4-04 → P4-05 → P4-06 → P4-07 → P5-D → P5-01 → P5-02 → P5-03 → P5-04 → P5-05 → P5-06 → P6-D → P6-01 → P6-02 → P6-03 → P6-04 → P7-D → P7-01 → P7-02 → P7-03 → P7-04 → RD-D → RD-01 → RD-02 → EXT-D → EXT-01 → EXT-02 → EXT-03


## P0/P1 leaf planning checkpoint — 2026-12-10

[28 exact candidate briefs](planning/11-P0-P1-leaf-briefs.md), [machine-readable file scopes and pinned inputs](planning/p0-p1-brief-manifest.json), [planning tool contract](planning/12-planning-tool-contract.md) and [live closure ledger](planning/09-design-closure-ledger.md). Current register contains 90 IDs, 28 subcards, zero READY. The parent-only phase table/topological illustration above is not the expanded execution order; the register recomputes the graph with child completion edges. P0-D/P1-D remain blocked; author review is not independent approval.
