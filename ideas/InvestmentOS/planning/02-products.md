# Product decomposition and reuse

Each product has a stable input/output contract, independent fixture runner/CLI, documentation, license review and versioned release; no requirement that all become commercial products or separate services. One workspace first. Working names, not trademarks.

| Product | Primary owner / phase | Standalone input → output | Forbidden coupling |
|---|---|---|---|
| EconData Core | Data / P0–P1 | Provider data + rights → PIT observations, raw snapshots and provenance | No portfolio, LLM, web dependency |
| SourceOps | Data/SRE / P1,P7 | Source descriptors and fixtures → drift, health, candidate adapter | No unverified promotion |
| Temporal World Graph | Data / P3 | Entity/event/claim records → bounded temporal graph | No fact/causality conflation |
| Financial Math | Quant / P2 | Typed prices, flows, statements → deterministic metrics | No implicit FX or missing-as-zero |
| Research Exchange | Research / P2 | Evidence, hypotheses and tasks → reports and lineage | No decision privileges |
| Agent Runtime | AI / P2,P7 | Tasks, capabilities, budgets → typed outputs/checkpoints | No finance dependency; AI Holding compatible |
| Market Intelligence | Economist / P3 | Events, statements, flows, market data → signals and thesis triggers | No execution |
| Forecast Lab | Quant / P4 | Frozen dataset and protocol → forecasts, resolution, scores | No access to sealed holdout during development |
| Strategy Lab | Quant / P4 | Strategy spec and PIT snapshot → simulation/results | No real orders |
| Portfolio Ledger | Portfolio / P5 | Journal/imports/actions → positions, cash and reconciliation | No model calls |
| Risk & Policy | Risk / P1,P5 | Policy snapshot + exposure + proposal → allow/deny/abstain | No self-modifying limits |
| Decision Journal | Portfolio / P5 | Proposals, alternatives, decisions, outcomes → audit/postmortem | No history overwrite |
| Insight Edge | Product / P1,P6 | Typed query → CLI, API, MCP, PWA | No DB direct access |
| Research Governance | AI/Security / P7 | Candidate tools/models → tests, shadow, promotion/rollback | No self-granted privileges |
| Economic Simulator | Economist / R&D | Calibrated model + shocks → scenario distributions | Optional; never mandatory forecast engine |
| Distribution & Execution | Security/Risk / EXT | Authorized signals/order requests → exports/adapters | Disabled by default; rights and execution independent |

## Integration rules
Dependency direction: contracts ← storage/math/runtime libraries ← domain products ← application orchestrator ← Edge. No cycle; no product directly reads another product's private database. IPC for isolated workers is versioned structured messages, Arrow for bulk data; no arbitrary eval. Each product has minimal fixture configuration, test target and export/import roundtrip. Compatibility uses explicit major schema versions; unknown major is rejected. Separate repository only if independent consumer, deployment or maintenance benefit outweighs coordination cost.

External dependencies: ConfigForge (optional configuration adapter), OEIN (optional shared data contracts), AI Holding (optional orchestration adapter), Dynamic GUI (optional presentation). Provide default implementations so none blocks InvestmentOS. Economic Simulator and Marketplace are standalone extensions. No user forced into AI, paid data or a specific broker. Monetization only after licensing, security and legal review; derived signals not automatically redistribution-safe.

## Storage abstraction extraction candidate

[STOR-001](../specifications/18-storage-abstraction-and-conformance.md): storage-contracts, storage-conformance and storage-sqlite are proposed reusable package boundaries inside EconData Core. Extraction/alternative backend implementation conditional on second consumer, measured need, stable contracts and real conformance; not an additional mandatory product or service.

## Fetch-only acquisition boundary (SRC-004, 2026-12-12)

The owner requires small independently usable source connectors with no mandatory database or persistent cache. Follow [SRC-004](../research/10-fetch-only-connector-boundaries.md) for the exact ownership and minimal fetch port: connectors acquire and losslessly decode provider data; SourceOps owns registry, acquisition coordination and receipt-derived progress; Risk & Policy owns authorization and budget policy; the generic Agent Runtime owns scheduling when eligible; EconData Core owns canonical mapping, quality, history and publication; storage owns physical persistence and query/recovery mechanics. Existing kap-cli/tefas-cli are reused without forced migration. SRC-004 supersedes conflicting acquisition-scope suggestions in the older ACQ roadmap; existing registry/export, rights and design gates remain binding. One logical workspace for new connectors is proposed, not a mandatory repository or service.
