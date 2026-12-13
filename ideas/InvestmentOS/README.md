# InvestmentOS

[Bağımsız veri katmanı · EconData](EconData.md)

[Tasarım rehberi](TASARIM.md) · [P0-D and P1-D design acceptance](planning/20-design-acceptance.md)

Personal, autonomous, evidence-first economic and financial research and decision support. Independently reusable products; optional integrations; no mandatory paid provider or live execution.

**Data layer** · [Collection v1 handoff](specifications/30-P1-collection-handoff.md) · [Project handoff decision](planning/18-data-project-handoff.md) · [First collection and replay scenario](specifications/29-P1-cpi-journey.md) · [Current design status](planning/09-design-closure-ledger.md) · [Storage compatibility candidate](research/24-storage-candidate.md)

## Current development baseline (proposed)

Start with [DevelopmentPlan.md](DevelopmentPlan.md) — 62 parent cards and 28 P0/P1 subcards, phase specifications, dependency graph and design gates. **Design only; application coding is blocked until the eight core design gates are closed.** [Isolated pilots](research/27-clean-offline.md) ran. Application acceptance remains pending.

| Document | Purpose |
|---|---|
| [Master plan](MasterPlan.md) | Overall vision and architecture (proposed) |
| [Engineering baseline](planning/00-baseline.md) | Explicit reconciliation of older and newer ADRs; takes precedence for new cards |
| [Storage architecture](planning/01-storage.md) | Local SQLite control plane, Parquet analytical data, migration gates |
| [Product boundaries](planning/02-products.md) | Independent packages and optional products |
| [Responsibility architecture](planning/14-responsibility-architecture.md) | 18 logical responsibility groups, accountable products, interfaces, forbidden coupling and existing-card traceability |
| [Autonomous design execution](planning/15-autonomous-design-execution.md) | Sequential P0–P7 work groups, evidence gates, resume rules and current native/review queue |
| [Contract book](planning/03-contract-book.md) | Shared data/API/fixture design |
| [Review and closure](planning/04-review-and-closure.md) | Findings, blockers, expert roles and mandatory readiness |
| [Development traceability](planning/05-development-traceability.md) | Requirements → cards → tests |
| [Ecosystem research](research/01-ecosystem.md) | Source-backed reference patterns and research queue |
| [Source rights](research/02-source-rights.md) | Source-specific restrictions and original publisher roadmap; FRED/ALFRED disabled by default |
| [Release and product roadmap](planning/07-release-and-product-roadmap.md) | Versioned release scope, independent product boundaries and package roadmaps |
| [Machine-readable card register](planning/card-register.json) | 62 parent cards + 7 subcards, product and release ownership, verified dependency structure |
| [Source and acquisition roadmap](research/07-source-project-roadmap.md) | 15 independent connector candidates, source references, reuse and conditional release targets |
| [Additional source catalog](research/09-source-catalog-expansion.md) | Candidate sources and tooling gaps, AI access and conditional discovery backlog; no live activation |
| [Fixed income and developed-market sources](research/11-fixed-income-and-market-source-expansion.md) | Sovereign and corporate bonds, transaction/issue data, credit ratings, yield curves and developed-market coverage |
| [Deep fixed-income source research](research/12-fixed-income-deep-source-research.md) | Bills, credit, funding, repo, rate derivatives, securitisation and developed-market issuer/market discovery |
| [Cross-asset and economic source priorities](research/13-cross-asset-and-economic-source-priorities.md) | 24 ranked research families and expanded multi-asset source catalog, US/Türkiye/developed markets first |
| [Category source depth and ranking](research/14-category-source-depth-and-ranking.md) | Expanded all 24 families, ranked source lists and distinct machine-readable category ranks |
| [Source access, cost and automation filters](research/15-source-access-cost-auth-automation.md) | Scoped access profiles, cost/auth/registration and automation-first discovery, evidence-backed metadata and unknown handling |
| [COL-001: Data collection orchestration](specifications/28-P1-collection-orchestration.md) | End-to-end acquisition, eligibility, fetch-only boundaries, publication, recovery and automation design; P1 review input |
| [COL-001: Collection diagrams](specifications/28a-P1-collection-diagrams.md) | Seven editable Mermaid diagrams covering ownership, activation, sequence, recovery, coverage, automation and repair |
| [Native and diagram verification](research/16-native-and-diagram-verification.md) | Actual native SQLite partial pass, preserved probe lock and seven successful Mermaid renders |
| [Native Arrow/Parquet/DuckDB verification](research/17-native-arrow-parquet-verification.md) | Actual NP02 family and NP04 physical partial pass; exact verified probe lock |
| [Native canonical/schema verification](research/18-native-canonical-schema-verification.md) | Actual NP05 partial pass, 71 structural cases and exact locked retry evidence |
| [Native SQLite stress verification](research/19-native-sqlite-stress-verification.md) | Actual NP03 concurrency, checkpoint, process-death and backup evidence |
| [Native Parquet logical verification](research/20-native-parquet-logical-verification.md) | Actual NP04 logical integrity and negative cases |
| [Native Linux security verification](research/21-native-linux-security-verification.md) | Actual NP06 host credential, LUKS2 and kernel UID tests |
| [Rust-first platform portability](planning/17-rust-first-platform-portability.md) | Nine design targets, full/portable-light profiles, OS adapter and CI qualification policy |
| [Portable contract verification](research/22-portable-contract-verification.md) | Nine target build/run results, exact binary digests and ARMv7 retry |
| [Extended native contract verification](research/23-extended-native-contract-verification.md) | Actual P0 capability, collector, config and PIT checks |
| [Fetch-only connector boundaries (SRC-004)](research/10-fetch-only-connector-boundaries.md) | Owner-directed separation of source access, orchestration, canonical data and storage; independent lightweight connector packages |
| [Agent workflow](AGENTS.md) | Incremental commit/push and coordination |

Phase-specific cards and technical specifications are linked in the development plan. The documents below remain useful detailed historical design references; conflicts are resolved in the engineering baseline and source-rights decisions rather than silently overwritten.

## Latest design checkpoint

[P0/P1 design checkpoint](planning/06-P0-P1-design-checkpoint.md) — dependency/security research, first macro adapter profile, 30 JSON Schema definitions, synthetic capability/PIT fixtures, metadata/port handoff and recorded limited design checks. P0-D/P1-D still blocked; no READY card or production implementation.

## Existing design documents

| Belge | İçerik | Durum |
| --- | --- | --- |
| [Vision](Vision.md) | Uzun vadeli vizyon, araştırma evreni, ilkeler, açık araştırma problemleri | Fikir |
| [Core](Core.md) | Çekirdek: gereksinimler, Instrument modeli, öneri nesnesi, kod olarak tez, karar defteri, dinamik IPS, numeraire motoru, aşamalar, teknik mimari, kaynak bütçeleri, proje ayrıştırması | Tasarım taslağı |
| [DataLayer](DataLayer.md) | API-first, kendini onaran veri katmanı; veri aileleri, kaynak kaydı, adaptör sözleşmesi, bitemporal depolama, doğrulama, api-anything kararı | Tasarım taslağı |
| [Research](Research.md) | Araştırma motoru: Research Exchange nesneleri, zamansal bilgi grafiği, araştırma modları, departman çerçevesi, nowcast/tahmin/senaryo, nedensellik, likidite, beklentiler, davranış, olay takvimi, alternatif veri, meta-istihbarat ve RSI | Tasarım taslağı |
| [Quant](Quant.md) | Yöntem kataloğu, strateji spec'i, backtest motoru ve önyargı kontrolleri, point-in-time replay, terfi yolu, portföy karar motoru, model portföyler, dış benchmark | Tasarım taslağı |
| [AI](AI.md) | AI katmanı: orchestrator, MCP araç kataloğu, ajan tanımları, model router, çıktı sözleşmesi ve sayı provenance, prompt yapısı, değerlendirme seti, güvenlik, maliyet | Tasarım taslağı |
| [Edge](Edge.md) | Uç katman: gateway, HTTP API, MCP (Claude, ChatGPT), web uygulaması (öncelikli, PWA), gizlilik sınıfları, erişim ve kimlik | Tasarım taslağı |
| [Traceability](Traceability.md) | Vizyondaki her bölüm, hedef ve ilkenin tasarımdaki karşılığı ve durumu | Yaşayan belge |

İlgili: [Open Economic Intelligence Network](../etl_pipeline/open-economic-intelligence-concept.md) · [AI Holding](../ai_holding.md) · [tefas-cli](https://github.com/develooper1994/tefas-cli) · [kap-cli](https://github.com/develooper1994/kap-cli)
