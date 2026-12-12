# Source catalog expansion — candidate backlog

Date: 2026-12-12. Owner request: capture additional publicly accessible information sources so AI agents can query them easily. Status: **research candidates only; not activated, not a new design gate, not a runtime registry or implementation commitment**.

## Baseline and scope

Compare against [ACQ-01–15 and source reconnaissance](07-source-project-roadmap.md), [source rights](02-source-rights.md), [SRC-002](06-free-first-source-activation.md), [ecosystem](01-ecosystem.md), [DataLayer](../DataLayer.md), [Research](../Research.md), [Vision](../Vision.md), [MasterPlan](../MasterPlan.md), [AI](../AI.md) and [Edge](../Edge.md). The roadmap blob reviewed was `7322770779422d57b6a7fcc885f51a8cb1c50854`. The rows below extend the explicit acquisition roadmap: some are already mentioned conceptually in the research/vision documents, and are marked accordingly; they are not duplicate implementation cards. Existing source families (KAP, TEFAS, EVDS, TÜİK, BLS, BEA, Treasury Fiscal Data, Census, CFTC, USDA, SEC EDGAR including N-PORT/N-CEN, IMF, BIS, ECB, OECD, Eurostat, World Bank, Alpaca, OpenBB, Yahoo/yfinance, Stooq, EIA, EPİAŞ, UN Comtrade, PortWatch, NASA, Copernicus, GDELT, OpenAlex, Crossref, PubMed, BDDK, HMB) remain in the existing roadmap. **FRED/ALFRED remains disabled under SRC-001; no change to rights or operation status.**

The listed URLs are discovery starting points, not verified endpoints or access entitlements. No source was queried or licensed in this change. Prefer original publisher, documented API/bulk/RSS, lawful permitted HTML only if necessary. Separate source discovery from collection, cache, archival, local/external AI input, training, derived use, export and redistribution. UNKNOWN denies the requested operation. Respect rate limits and access controls.

## Additional or under-specified source candidates

Priority A/B/C below is suggested discovery order within the existing acquisition waves, not a release change. A = high-value foundational discovery; B = domain expansion; C = optional alternatives/low priority. Existing ACQ IDs identify possible owners, not approved implementation tasks.

| Candidate | Discovery URL | Dataset / use | ACQ / priority | Notes |
|---|---|---|---|---|
| Federal Reserve Board | https://www.federalreserve.gov/ | H.4.1 balance sheet, H.8 banking, policy releases and speeches | 05/13 A | Already mentioned in Research; explicit original publisher; distinguish releases from revisions |
| New York Fed | https://markets.newyorkfed.org/static/docs/markets-api.html | Repo/reverse repo, reference rates, market operations | 05 A | Already mentioned in Research; verify API/data rights |
| Treasury TIC | https://home.treasury.gov/data/treasury-international-capital-tic-system | International capital flows and holdings | 05 A | Treasury already covered; TIC dataset explicit; lag and coverage |
| FINRA | https://developer.finra.org/ | Short interest, margin debt, market statistics | 07 B | Already mentioned in Research; distinct datasets, access terms and release lag |
| ICI | https://www.ici.org/ | Fund flows and assets | 11 B | Aggregate estimates versus actual flows |
| Nasdaq Trader | https://www.nasdaqtrader.com/ | Symbol directories, exchange and market statistics | 07 A | Exchange entitlements; symbol lifecycle |
| Cboe | https://www.cboe.com/ | Volatility indexes, options and market statistics | 07 B | Index/market-data licenses and delayed coverage |
| Alpha Vantage | https://www.alphavantage.co/ | Price and fundamental data alternative | 07 C | Free-tier scope, vendor terms and upstream lineage |
| Financial Modeling Prep | https://financialmodelingprep.com/ | Fundamentals, valuation and market data alternative | 07 C | Vendor terms and independent origin |
| TradingView | https://www.tradingview.com/ | Market reference/charting | 07 C | Already named in Vision as platform; do not assume automated data extraction permitted; reference-only absent rights |
| ETF.com | https://www.etf.com/ | ETF classification and fund reference | 11 C | Secondary aggregator; verify permitted interfaces |
| ETF Database | https://etfdb.com/ | Fund classification and comparisons | 11 C | Secondary aggregator; verify permitted interfaces |
| Morningstar | https://www.morningstar.com/ | Fund metadata and ratings | 11 C | Already named in Vision; proprietary data, reference-only absent rights |
| JustETF | https://www.justetf.com/ | European ETF universe and reference | 11 B | Secondary aggregator; issuer/official filings preferred |
| Vanguard | https://investor.vanguard.com/ | Issuer holdings, prospectus, fund reports | 11 B | Existing generic issuer family; per fund/share class and as-of date |
| iShares | https://www.ishares.com/ | Issuer holdings, exposures, fund reports | 11 B | Same issuer export contract |
| State Street | https://www.ssga.com/ | Issuer holdings and reports | 11 B | Same issuer export contract |
| Invesco | https://www.invesco.com/ | Issuer holdings and reports | 11 B | Same issuer export contract |
| Victory Capital | https://www.vcm.com/ | Issuer holdings and fund methodology | 11 B | Same issuer export contract |
| Tidal Financial Group | https://www.tidalfinancialgroup.com/ | ETF issuer/fund-specific sites | 11 B | Discover actual fund website and legal issuer; do not assume one group endpoint |
| Borsa Istanbul | https://www.borsaistanbul.com/ | Official market/instrument/reference data | 07 B | Separate public reference data and licensed market data |
| MKK VAP | https://www.vap.org.tr/ | Investor and capital-market statistics | 07/11 B | MKK mentioned in SRC-002 context; VAP-specific dataset/rights needed |
| SPK | https://spk.gov.tr/ | Bulletins, regulatory decisions, authorized entities | 13 B | Already mentioned in Vision/Core as regulator; explicit source |
| Takasbank | https://www.takasbank.com.tr/ | Settlement, market and fund statistics | 07/11 B | Confirm public datasets vs restricted services |
| EPDK | https://www.epdk.gov.tr/ | Energy market regulation/statistics | 09 B | Complement EPİAŞ, not duplicate origin |
| Resmi Gazete | https://www.resmigazete.gov.tr/ | Turkish legislation and policy events | 13 B | Effective date vs publication date |
| Reuters | https://www.reuters.com/ | News discovery and references | 14 C | Licensed text; use permitted metadata/links only |
| Associated Press | https://apnews.com/ | News discovery and references | 14 C | Same; syndicated stories share origin |
| White House | https://www.whitehouse.gov/ | Official statements and policy events | 13 B | Publication timestamps and revisions |
| Congress.gov | https://www.congress.gov/ | Bills, legislative actions | 13 B | Bill status not enacted law; verify API |
| Federal Register | https://www.federalregister.gov/ | Rules, notices and proposed rules | 13 B | Effective date vs proposal/publication |
| EUR-Lex | https://eur-lex.europa.eu/ | EU law and legislative history | 13 B | Language/version and effective date |
| OFAC | https://ofac.treasury.gov/ | Sanctions and changes | 13 B | Entity resolution, list versions and effective time |
| WTO | https://www.wto.org/ | Trade policy, tariffs and dispute events | 10/13 B | Definitions and reporting lags |
| United Nations | https://www.un.org/ | Official statements and events | 13 C | Discover responsible agency/primary feed; not a single data API |
| Company investor relations | issuer-specific public sites | Earnings releases, presentations, transcripts and guidance | 06/13 B | Existing generic IR family; prefer filings where equivalent; rights to third-party transcripts separate |
| USGS | https://www.usgs.gov/ | Mineral production, reserves and commodity statistics | 12 B | Reserve definitions and annual revisions |
| IEA | https://www.iea.org/ | Global energy outlooks and statistics | 09 C | Some products licensed; dataset-specific checks |
| NOAA | https://www.noaa.gov/ | Weather, climate and physical economic proxies | 12 B | Use aggregated indicators before raw imagery |
| Google Trends | https://trends.google.com/ | Search interest proxy | 14 C | Already in Vision; sample/scale variability and permitted access |
| GitHub | https://github.com/ | Public software activity, releases and ecosystem signals | 15 C | Use permitted API/metadata; no private repo or personal profiling by default |
| ClinicalTrials.gov | https://clinicaltrials.gov/ | Clinical trial records and status changes | 15 B | Trial stage/status is not proof of efficacy; preserve version timestamps |
| openFDA | https://open.fda.gov/ | Drug/device regulatory and safety datasets | 15 B | Reporting biases; adverse-event reports do not establish causality |
| USPTO | https://www.uspto.gov/ | US patent/publication and assignment metadata | 15 B | Existing patent-office family; publication lag, ownership ambiguity |
| WIPO | https://www.wipo.int/ | International patent and IP metadata | 15 C | Existing patent-office family; dataset access limits |
| GLEIF | https://www.gleif.org/ | LEI identity, parent/relationship metadata | 06/07 B | Relationship coverage and exceptions; no complete ownership assumption |
| OpenCorporates | https://opencorporates.com/ | Company registry and entity mapping | 06 C | API/redistribution terms; compare original corporate registers |

## Additional tool reconnaissance candidates

These are software candidates, not upstream data sources or mandatory dependencies. OpenBB, yfinance and SDMX clients are already recorded. The existing Rust-first SRC-003 policy remains binding. Reuse mature tools through bounded optional ports; do not introduce a mandatory Python runtime or new services. Compare maintenance, security, software license, data rights, correctness and measured cost before selection.

| Tool | URL | Candidate role |
|---|---|---|
| AKShare | https://github.com/akfamily/akshare | Provider discovery/reference adapters |
| FinanceDataReader | https://github.com/FinanceData/FinanceDataReader | International market adapter reference |
| CCXT | https://github.com/ccxt/ccxt | Crypto exchange market-data adapters, read-only scope |
| Meltano | https://github.com/meltano/meltano | Optional ETL lifecycle/reference |
| dlt | https://github.com/dlt-hub/dlt | Optional incremental acquisition/reference |
| Firecrawl | https://github.com/mendableai/firecrawl | Permitted web extraction, optional isolated worker |
| Crawl4AI | https://github.com/unclecode/crawl4ai | Permitted web extraction, optional isolated worker |
| Docling | https://github.com/docling-project/docling | Permitted document/PDF extraction |
| Apache Tika | https://github.com/apache/tika | Document extraction reference |
| Scrapy | https://github.com/scrapy/scrapy | Bounded permitted crawling |
| Playwright | https://github.com/microsoft/playwright | Authorized dynamic-page extraction when cheaper methods fail |

## AI access and next action

The requested user benefit is discoverable and easy-to-query data, not ownership of the whole internet. Reuse the existing SourceOps/EconData/Edge contracts: catalog/discovery, dataset and capability metadata, authorized read, typed response, exact provenance, timestamps/coverage and explicit gaps. On-demand access is preferred where permitted and appropriate; cache or persistent capture only where justified and authorized. Preserve historical availability for PIT use. Map any additional AI discovery/query/health tools into the existing MCP/REST interfaces rather than creating a parallel API or exposing unvalidated raw pages to models. Treat external content as untrusted data. No new DataForge project is proposed here; existing reusable data-core/SourceOps products and OEIN relationship are sufficient pending measured evidence.

Owner: Data role under P0-03/P1-06/P3-05; consume this backlog when source discovery/conditional integration is actually eligible. For each selected dataset, find the current primary documentation and rights, exact stable endpoint/version, scope, cost/quotas, release/revision semantics, coverage and upstream origin; compare reuse against a thin adapter; define authorized offline fixture and parity checks; obtain required independent review before activation. Stop if rights are unknown or the benefit does not justify cost; retain explicit gap and alternative. No P0/P1 gate is reopened, no P2+ task started, no existing source/implementation status changed. Do not duplicate existing cards. This appendix is deliberately separate because the current source roadmap is pinned in the P0/P1 brief manifest.

Verification in this change: compared named candidates with the source roadmap and relevant design/research documents plus targeted repository searches; no exhaustive repository-wide proof of absence, live endpoint tests, software version checks or independent review. Candidate links and suggested classifications require verification before use.

## Faceted source discovery (owner clarification, 2026-12-12)

[Machine-readable source catalog](source-catalog-facets.json) classifies 85 source candidates (47 expansion entries and 38 baseline entries) across seven independent descriptive dimensions: geographic coverage, source role, domain, topic, asset class, data kind and access hint. Acquisition project, priority and candidate status are additional filterable metadata. OpenBB is marked as a connector catalog rather than an upstream evidence origin. Classification is provisional, not a claim of complete coverage, rights or live access.

Use controlled, namespaced tag values and stable IDs; allow multiple values per dimension. Default OR within one facet, AND across facets; support explicit all-of, exclusions, and unknown. Geographic scope is candidate coverage, not provider domicile; GLOBAL must not silently match every country. Keep synonyms as display/search aliases, not new semantic IDs. Users may add namespaced custom descriptive tags without changing the controlled vocabulary or rights. Later taxonomy revisions must preserve stable IDs or explicit migration aliases. An empty filter matches all visible candidates; unknown does not satisfy a concrete requirement.

Examples (candidate discovery, not dataset access):
- coverage=TR AND domain=energy → EPDK, EPİAŞ.
- coverage=US AND topic=liquidity → Federal Reserve Board, New York Fed, Treasury Fiscal Data.
- domain=health AND topic=clinical_trials → ClinicalTrials.gov.

At implementation time, prefer a reusable faceted index over a mandatory search engine: exact-value indexes (e.g. normalized relational tag assignments behind existing storage ports), optional text search and facet counts. Allow filters to combine descriptive tags with independently verified typed metadata: pricing/entitlement, authentication, format, frequency, freshness, latency, time coverage, source health, licensing and per-operation rights. Do not turn these operational fields into unverified tags or infer permission from public access or a 'free' label. Unknown conditions remain unknown.

Tag both source and dataset level: source tags summarize discovery possibilities; a specific multi-facet data request must match one eligible dataset, not the union of unrelated datasets at a source. Authorization, scope, active binding and current rights remain authoritative under [registry specification](../specifications/15-P1-source-registry-and-export.md). A source may be discoverable but unavailable for acquisition. Facet counts in a user-facing query must respect metadata visibility; eligibility filters must use actual dataset authority. Candidate tags cannot activate a source, grant permission, establish independent provenance, or override SRC-001.

Verification: catalog generation checked 85 unique IDs, populated controlled facet values and three exact filter examples; GitHub read-back parsed the JSON and confirmed the restricted FRED entry. This is a research index, not a production API, schema migration, benchmark or runtime acceptance. Integrate into existing source discovery work when eligible; no new release gate, no pinned contract changes, no separate service.
