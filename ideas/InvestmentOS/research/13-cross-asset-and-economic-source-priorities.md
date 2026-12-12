# Cross-asset and economic source priorities

Date: 2026-12-12. Scope: US, Türkiye, developed/advanced markets first; globally scoped statistics and intelligence only where relevant. Extend existing [fixed-income research](12-fixed-income-deep-source-research.md), [faceted catalog](source-catalog-facets.json), and SRC-004. All entries are research candidates; no source operation approved, no live collection. Documentary evidence D means publisher documentation surfaced during this pass, H means a named discovery candidate requiring exact dataset and access verification. No claim that all URLs, datasets, fees or rights are verified.

## Research value order

This order ranks data families by general personal multi-asset investment research value, not capital allocation or mandatory build order. Task-specific need can override ranking. Existing A/B/C connector acquisition priority remains separate. Rights/eligibility are hard gates; never promote source because of rank. Prefer existing maintained connector and original free publisher; paid sources only for a measured gap. Each source has one or more family IDs and a primary family rank in the catalog. Legacy source mappings are provisional topic-based; a source may cover several families, not necessarily in the same dataset. No score implies reliability.

| Rank | Family ID | Research priority | Motivation |
|---|---|---|---|
| 1 | company_fundamentals | critical | Company fundamentals and cash flow; PIT filings |
| 2 | market_prices_actions | critical | Tradable universe, prices, delistings and actions |
| 3 | fixed_income_credit | critical | Yield, credit, cashflows and duration |
| 4 | global_liquidity_flows | critical | Funding, capital flows and market liquidity |
| 5 | macro_vintages | critical | Economic drivers, original releases and revisions |
| 6 | funds_etfs | critical | Exposure, fees, holdings and flows |
| 7 | fx_hedging | critical | Common numeraire and hedge costs |
| 8 | expectations_nowcasts | high | Expectation gap and surprise |
| 9 | derivatives_positioning | high | Derivatives, positioning and hedges |
| 10 | banking_stability | high | Banking and financial stress |
| 11 | ownership_insiders | high | Governance and shareholder concentration |
| 12 | factor_history | high | Research baselines and factor robustness |
| 13 | commodities_energy_agriculture | high | Physical supply, demand and costs |
| 14 | policy_geopolitics | high | Regulatory and geopolitical catalysts |
| 15 | trade_supply_networks | high | Trade dependencies and sector exposures |
| 16 | real_estate | medium | Property and REIT cycles |
| 17 | public_procurement | medium | Contract awards and fiscal demand |
| 18 | consumer_labor | medium | Labor, demand and household behavior |
| 19 | technology_science | medium | R&D and technology change |
| 20 | health_biotech | medium | Clinical and regulatory catalysts |
| 21 | crypto_onchain | medium | Digital asset and on-chain market risk |
| 22 | climate_disasters | conditional | Hazards, transition and exposure |
| 23 | physical_alternative | conditional | Physical activity proxies |
| 24 | sentiment_prediction | conditional | Noisy narrative/expectation indicators |

## New source candidates — sorted by earliest family rank and acquisition priority

| ID | Source | Scope | Documentary starting point | Family rank | Acquisition priority/evidence | Scope and constraint |
|---|---|---|---|---|---|---|
| asx-announcements | ASX company announcements | AU | https://www.asx.com.au/markets/trade-our-cash-market/announcements | 1, 2 | A/H | Official announcements and market references; no blanket bulk permission. |
| companies-house | UK Companies House | GB | https://developer.company-information.service.gov.uk/overview/ | 1, 11 | A/D | Public company records and filings; accounts not all standardized, private-company coverage distinct. |
| edinet | Japan FSA EDINET | JP | https://disclosure2.edinet-fsa.go.jp/ | 1, 11 | A/H | Official disclosure system; exact API v2, key and Japanese XBRL review needed. |
| fca-nsm | UK FCA National Storage Mechanism | GB | https://www.fca.org.uk/markets/primary-markets/regulatory-disclosures/national-storage-mechanism | 1, 2 | A/D | Official listed issuer disclosures; MIRA/API transition verify at implementation, no current API assumption. |
| hkexnews | HKEXnews | HK | https://www.hkexnews.hk/ | 1, 2, 11 | A/H | Issuer announcements and interest disclosures; distinct feed rights. |
| jpx-jquants | JPX J-Quants | JP | https://www.jpx.co.jp/english/markets/other-data-services/j-quants-api/index.html | 1, 2, 9 | A/D | Personal API; plan-dependent prices, financials and dividend coverage; official CLI/MCP exists, reuse first. Pro is separate. |
| nzx-equities | NZX equity market | NZ | https://www.nzx.com/markets/NZSX | 1, 2 | A/H | Extend existing NZX debt family via shared connector; market data rights pending. |
| opendart | Korea FSS OpenDART | KR | https://opendart.fss.or.kr/intro/main.do | 1, 11 | A/D | Structured IFRS accounts and filing API; key, issuer mapping and revisions. |
| sedar-plus | Canada SEDAR+ | CA | https://www.sedarplus.ca/ | 1, 6 | A/H | Issuer and fund filings; permitted machine access and historical coverage pending. |
| sgx | Singapore Exchange | SG | https://www.sgx.com/ | 1, 2, 9 | A/H | Issuer announcements, listed products and market data discovery; license separately. |
| deutsche-boerse | Deutsche Börse Xetra data | DE | https://www.cashmarket.deutsche-boerse.com/cash-en/Data-Tech/statistics/market-data | 2 | A/D | Official market data products; historical/intraday licensing. |
| krx | Korea Exchange data | KR | https://data.krx.co.kr/ | 2, 9 | A/H | Official data portal; exact accessible endpoints/terms pending. |
| london-stock-exchange | London Stock Exchange | GB | https://www.londonstockexchange.com/ | 2 | A/H | Market and listed instrument data; RNS and licensed history discovery. |
| nasdaq-nordic | Nasdaq Nordic | DK,FI,SE,IS | https://www.nasdaq.com/solutions/nasdaq-nordic | 2 | A/H | Nordic venue feeds; confirm exact geography/product rights. |
| nyse | NYSE market data | US | https://www.nyse.com/market-data | 2 | A/H | Primary venue market/reference data; consolidated SIP and exchange feed not equivalent. |
| tsx | TMX Toronto Stock Exchange | CA | https://www.tsx.com/ | 2 | A/H | TSX/TSXV reference and market data, delistings; licensing. |
| bme | BME Spanish exchanges | ES | https://www.bolsasymercados.es/ | 2 | B/H | SIX group; venue identity distinct; terms pending. |
| borsa-italiana | Borsa Italiana | IT | https://www.borsaitaliana.it/ | 2 | B/H | Euronext group; reuse upstream connector where possible. |
| tase | Tel Aviv Stock Exchange | IL | https://www.tase.co.il/en | 2, 3 | B/H | Additional developed-market candidate; data products and entitlement pending. |
| crsp | CRSP | US | https://www.crsp.org/ | 2, 12 | C/H | Licensed research benchmark; avoid lookahead and price/return convention mismatch. |
| databento | Databento | MULTI_COUNTRY | https://databento.com/ | 2, 9 | C/H | Licensed event-level market/reference data; high volume costs. |
| ftse-russell | FTSE Russell | GLOBAL | https://www.lseg.com/en/ftse-russell | 12, 2 | C/H | Benchmark methodology and licensed index series. |
| massive | Massive market data | US | https://massive.com/docs | 2, 9 | C/H | Commercial market data alternative; formerly Polygon.io; check exact plan. |
| msci | MSCI index data | GLOBAL | https://www.msci.com/indexes | 12, 2 | C/H | Index methodology and licensed historical constituents/returns; no assumed free bulk. |
| norgate | Norgate Data | MULTI_COUNTRY | https://norgatedata.com/ | 2, 12 | C/H | Historical universes/delisted stocks candidate; commercial entitlement. |
| sp-dji | S&P Dow Jones Indices | GLOBAL | https://www.spglobal.com/spdji/en/ | 12, 2 | C/H | Index methodology and historical membership terms. |
| tiingo | Tiingo | US | https://www.tiingo.com/ | 2 | C/H | Historical market data candidate; licensed scope and survivorship. |
| chicago-fed | Chicago Fed data | US | https://www.chicagofed.org/research/data/index | 4, 8, 10 | A/D | NFCI/ANFCI and activity series; revisions and third-party inputs. |
| apra | Australian Prudential Regulation Authority | AU | https://www.apra.gov.au/statistics | 10, 4 | B/H | Banking, superannuation and insurance statistics. |
| unctadstat | UNCTAD Data Hub | GLOBAL | https://unctadstat.unctad.org/ | 15, 4 | B/H | Trade/investment and maritime statistics; data revisions and coverage. |
| world-gold-council | World Gold Council | GLOBAL | https://www.gold.org/goldhub/data | 13, 4, 6 | B/H | Gold demand, central bank reserves, ETF flows; source lineage and terms. |
| atlanta-fed | Atlanta Fed GDPNow | US | https://www.atlantafed.org/research-and-data/data/gdpnow | 8, 5 | A/D | Model nowcasts, not official forecast or realized GDP. |
| philadelphia-fed | Philadelphia Fed real-time research | US | https://www.philadelphiafed.org/surveys-and-data/real-time-data-research | 5, 8 | A/D | Real-time macro vintages, SPF, ADS and Livingston; not every series has a complete vintage. |
| cleveland-fed | Cleveland Fed data | US | https://www.clevelandfed.org/indicators-and-data | 5, 8 | B/H | Inflation nowcasting/expectation estimates; methodology and timestamps. |
| dallas-fed | Dallas Fed data | US | https://www.dallasfed.org/research | 5, 8, 13 | B/H | Trimmed mean PCE, energy survey and regional surveys. |
| jst-macrohistory | Jorda-Schularick-Taylor Macrohistory | MULTI_COUNTRY | https://www.macrohistory.net/database/ | 12, 5, 16 | B/D | Long-run macro-financial and asset return series; reconstructed not necessarily historical availability. |
| shiller | Robert Shiller data | US | https://www.econ.yale.edu/~shiller/data.htm | 12, 5 | B/D | Long-horizon price/dividend/earnings/CAPE, historical reconstructions. |
| nber | NBER research data | MULTI_COUNTRY | https://www.nber.org/research/data | 19, 5 | C/H | Dataset directory, per-dataset terms and source roots. |
| ism | Institute for Supply Management | US | https://www.ismworld.org/supply-management-news-and-reports/reports/ism-report-on-business/ | 8, 18 | B/H | Manufacturing/services survey releases; historical dataset terms. |
| michigan-surveys | University of Michigan Surveys of Consumers | US | https://data.sca.isr.umich.edu/ | 8, 18 | B/H | Consumer sentiment and inflation expectations; historical data rights. |
| conference-board | The Conference Board | MULTI_COUNTRY | https://www.conference-board.org/ | 8, 18 | C/H | Leading and consumer confidence indices; license restrictions. |
| kalshi-data | Kalshi market data | US | https://docs.kalshi.com/ | 24, 8 | C/H | Read-only event contract prices as noisy expectations; no trade execution. |
| polymarket-data | Polymarket public market data | GLOBAL | https://docs.polymarket.com/ | 24, 8 | C/H | Research only; prices not calibrated probabilities; access and jurisdiction constraints. |
| sp-pmi | S&P Global PMI | GLOBAL | https://www.spglobal.com/marketintelligence/en/mi/products/pmi.html | 8, 18 | C/H | Commercial survey histories; press release access not data reuse permission. |
| occ | Options Clearing Corporation | US | https://www.theocc.com/market-data/market-data-reports/volume-and-open-interest/volume-query | 9 | A/D | Options volume/open interest and contract adjustments; no full options chain history assumption. |
| lme | London Metal Exchange | GLOBAL | https://www.lme.com/en/Market-Data/Reports-and-data/Monthly-overview | 13, 9 | B/D | Public overview; licensed prices and detailed warehouse datasets distinct. |
| eba | European Banking Authority | EU | https://eba.europa.eu/risk-and-data-analysis/risk-analysis/eu-wide-transparency-exercise | 10 | A/D | Bank-by-bank transparency and stress data; reporting cohorts vary. |
| fdic | FDIC BankFind | US | https://api.fdic.gov/banks/docs | 10 | A/D | Bank-level public data and history; verify exact datasets. |
| ffiec | FFIEC Central Data Repository | US | https://cdr.ffiec.gov/public/ | 10 | A/H | Call reports, bank identity/quarter and restatements. |
| osfi | Canada OSFI | CA | https://www.osfi-bsif.gc.ca/ | 10 | B/H | Regulated financial institution data; discover exact downloadable tables. |
| fama-french | Kenneth French Data Library | MULTI_COUNTRY | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html | 12 | A/D | US/international research returns and archives; reconstructed history, hypothetical portfolios and upstream CRSP. |
| aqr-data | AQR Data Library | MULTI_COUNTRY | https://www.aqr.com/Insights/Datasets/About-the-AQR-Data-Library | 12 | B/D | Research portfolios, not actual fund performance; methodology and rights. |
| jkp-factors | Global Factor Data (JKP) | GLOBAL | https://www.globalfactor.net/ | 12 | B/H | Academic factor datasets candidate; exact licensing/download and PIT limitations. |
| eex | European Energy Exchange | EUROPE | https://www.eex.com/en/market-data | 13, 22 | B/H | Power/gas/carbon prices and market reports; feed entitlements. |
| faostat | FAOSTAT | GLOBAL | https://faostat.fao.org/faostat/ | 13, 15 | B/D | Food/agriculture statistics and API portal; series-level license. |
| jodi | JODI oil and gas | GLOBAL | https://www.jodidata.org/ | 13 | B/H | Monthly oil/gas balance data; missing reporters and revisions. |
| lbma | London Bullion Market Association | GLOBAL | https://www.lbma.org.uk/prices-and-data | 13 | B/H | Precious metal benchmarks and market data; benchmark licensing. |
| opec | OPEC monthly oil market report | GLOBAL | https://www.opec.org/ | 13 | B/H | Oil supply/demand and estimates; distinguish actual data vs forecast. |
| usda-fas | USDA Foreign Agricultural Service | GLOBAL | https://apps.fas.usda.gov/psdonline/ | 13, 15 | B/H | PSD and WASDE-related data; distinguish releases and forecasts. |
| eu-sanctions | EU sanctions map and lists | EU | https://www.sanctionsmap.eu/ | 14 | B/H | Official legal acts are authoritative; consolidate lists only under permitted terms. |
| uk-sanctions | UK sanctions list | GB | https://www.gov.uk/government/publications/the-uk-sanctions-list | 14 | B/H | List publication and revisions; legal effective time, not automatic trade conclusion. |
| us-bis-export | US Bureau of Industry and Security | US | https://www.bis.gov/ | 14, 15 | B/H | Export control regulations and lists; distinct from Bank for International Settlements. |
| usaspending | USAspending | US | https://api.usaspending.gov/ | 17, 14 | B/D | Federal awards and spending API; obligations not necessarily revenue or payments. |
| acled | ACLED | GLOBAL | https://acleddata.com/ | 14, 24 | C/H | Event dataset access/terms and reporting bias; not causal proof. |
| baci | CEPII BACI | GLOBAL | https://www.cepii.fr/CEPII/en/bdd_modele/presentation.asp?id=37 | 15 | B/H | Reconciled bilateral trade from Comtrade; shared upstream, annual lag. |
| wiod | World Input-Output Database | MULTI_COUNTRY | https://www.rug.nl/ggdc/valuechain/wiod/ | 15 | B/H | Historical input-output tables; edition, age and source assumptions. |
| land-registry | HM Land Registry price paid data | GB | https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads | 16 | B/H | Property transaction prices; jurisdiction England/Wales not all UK, data privacy. |
| nareit | Nareit research | US | https://www.reit.com/data-research | 16 | B/H | REIT market, index returns and property sector statistics. |
| zillow-research | Zillow Research data | US | https://www.zillow.com/research/data/ | 16 | C/H | Modeled prices/rents, not actual transactions; terms. |
| ekap | Türkiye EKAP | TR | https://ekap.kik.gov.tr/ | 17 | B/H | Public tender and award discovery; permitted access methods and terms. |
| sam-gov | SAM.gov public opportunities | US | https://open.gsa.gov/api/get-opportunities-public-api/ | 17 | B/H | Opportunity notices; not awarded revenue. |
| ted | EU Tenders Electronic Daily | EU | https://developer.ted.europa.eu/ | 17 | B/D | Procurement notices, search API; award vs tender distinction. |
| adp | ADP National Employment Report | US | https://adpemploymentreport.com/ | 18 | B/H | Private payroll estimates, not BLS counts. |
| ilostat | ILOSTAT | GLOBAL | https://ilostat.ilo.org/data/ | 18 | B/H | Labor statistics and definitions; national series comparability. |
| indeed-hiring-lab | Indeed Hiring Lab | MULTI_COUNTRY | https://www.hiringlab.org/ | 18 | B/H | Aggregate job posting indicators; not vacancies census, terms. |
| github-archive | GH Archive | GLOBAL | https://www.gharchive.org/ | 19 | C/H | Public GitHub event archives; no private data or individual profiling. |
| nih-reporter | NIH RePORTER | US | https://api.reporter.nih.gov/ | 19, 20 | C/H | Research project/award API candidate; grants not commercial product validation. |
| cms | CMS open data | US | https://data.cms.gov/ | 20 | B/H | Aggregate reimbursement, utilization and pricing datasets; privacy/definitions. |
| ctis | EU Clinical Trials Information System | EU | https://euclinicaltrials.eu/ | 20 | B/H | Public trials portal; compare ClinicalTrials.gov overlapping registrations. |
| ema | European Medicines Agency | EU | https://www.ema.europa.eu/en/medicines | 20 | B/H | Regulatory assessments, authorisations and safety; no investment efficacy claim. |
| btcturk-market | BtcTurk market data | TR | https://docs.btcturk.com/ | 21 | B/H | Local currency crypto market, public read-only data and terms. |
| coinbase-market | Coinbase public market data | GLOBAL | https://docs.cdp.coinbase.com/ | 21 | B/H | Read-only market data; venue coverage and terms. |
| kraken-market | Kraken market data | GLOBAL | https://docs.kraken.com/api/ | 21 | B/H | Public market-data endpoints; no account/order access needed for research. |
| coin-metrics | Coin Metrics | GLOBAL | https://docs.coinmetrics.io/ | 21 | C/H | Community/commercial datasets; avoid conflating network and exchange flows. |
| coingecko | CoinGecko API | GLOBAL | https://docs.coingecko.com/ | 21 | C/H | Aggregated prices and token metadata; free-tier and rights. |
| defillama | DefiLlama | GLOBAL | https://defillama.com/docs/api | 21 | C/H | DeFi TVL, stablecoins, protocol metrics; methodology and shared upstream. |
| emdat | EM-DAT disaster database | GLOBAL | https://www.emdat.be/ | 22 | C/H | Historical disaster and loss estimates; registration/terms and missingness. |
| european-environment-agency | European Environment Agency | EUROPE | https://www.eea.europa.eu/en/datahub | 22 | C/H | Emissions and environmental datasets; methodology and permissions. |
| nasa-firms | NASA FIRMS | GLOBAL | https://firms.modaps.eosdis.nasa.gov/ | 22, 23 | C/H | Satellite fire detections; overlapping NASA Earthdata, not verified damage. |
| usgs-earthquakes | USGS earthquake catalog | GLOBAL | https://earthquake.usgs.gov/fdsnws/event/1/ | 22 | C/H | Hazard events; do not infer economic damage without exposure and actual evidence. |
| opensky-network | OpenSky Network | GLOBAL | https://opensky-network.org/ | 23 | C/H | Flight telemetry/traffic aggregate research; access terms and geographic bias. |
| openstreetmap | OpenStreetMap | GLOBAL | https://www.openstreetmap.org/ | 23 | C/H | Infrastructure mapping under license; not live economic flows. |
| viirs-nightlights | Earth Observation Group VIIRS night lights | GLOBAL | https://eogdata.mines.edu/ | 23 | C/H | Economic activity proxy, lights affected by many confounders; rights. |

## Existing source enrichment

| ID | Evidence | Primary documentation or discovery start | Additional discovery |
|---|---|---|---|
| sec-edgar | D | https://www.sec.gov/data-research/sec-markets-data | Financial statement/notes bulk datasets, Forms 13F, 3/4/5, N-PORT, BDC schedules, filings; 13F delayed and incomplete. Individual filings/acceptance time still needed. |
| ecb | D | https://www.ecb.europa.eu/stats/exchange_rates/html/index.en.html | Daily reference FX rates, not executable quotes; add ECB survey of professional forecasters and securities holdings as discovery targets. |
| bis | H | https://data.bis.org/ | Effective exchange rates, property prices, global liquidity, cross-border banking and credit aggregates; exact dataset bindings pending. |
| imf | H | https://data.imf.org/ | COFER reserve currency allocation, portfolio/direct investment positions, IFS and WEO vintages where documented; aggregate holdings not transactions. |
| oecd | D | https://www.oecd.org/en/data/datasets/inter-country-input-output-tables.html | ICIO and TiVA country/sector input-output linkages; underlying sources and lag, not company shipment graph. |
| world-bank | D | https://www.worldbank.org/en/research/commodity-markets | Pink Sheet commodity benchmark histories; terms and benchmark definition per series. |
| fhfa | D | https://www.fhfa.gov/data/house-price-index | US house price indexes at multiple geographic scales, CSV and historical series; distinct from MBS loan-level data. |
| cboe | D | https://www.cboe.com/us/options/market_statistics/historical_data/ | Public VIX and put/call/volume series; full historical option chains and quotes separate licensed products. |
| esma-firds | D | https://www.esma.europa.eu/publications-and-data/databases-and-registers | National short position disclosure links, fund/market registers, MiCA; national registers are actual roots, not one EU trade feed. |
| boc | D | https://www.bankofcanada.ca/valet/docs | Valet API for rates, FX and other macro series; distinguish benchmark rates from market quotes. |
| euronext-bonds | D | https://www.euronext.com/en/data | Expand Euronext venue coverage to equities/ETFs reference, historical and corporate actions; commercial data rights. |
| fed-board | H | https://www.federalreserve.gov/data.htm | H.10 FX, H.8 bank assets, Z.1 financial accounts, SLOOS and industrial production; original publisher dataset-specific rights. |
| ny-fed | H | https://www.newyorkfed.org/microeconomics/sce | Survey of Consumer Expectations, household debt/credit, global supply chain pressure index; no survey/PIT guarantee without exact evidence. |
| evds | H | https://evds3.tcmb.gov.tr/ | TRY FX, market participants survey, sector balance sheets, housing price index and monetary data; verify exact series/rights. |
| mkk-vap | H | https://www.vap.org.tr/ | Investor composition, holdings and ownership statistics candidate; distinguish aggregate and private investor data. |
| bist | H | https://www.borsaistanbul.com/ | Equity/VIOP market data, index changes, corporate action references, commodity/precious metals market; licensed history separately. |
| kap | H | https://www.kap.org.tr/ | Issuer periodic financials, ownership/management disclosures, dividends, splits and material events; validate exact notices through existing kap-cli. |
| tefas | H | https://www.tefas.gov.tr/ | Fund price/return and metadata; distinguish holdings disclosures from daily NAV and fund flow estimates. |
| cme | H | https://www.cmegroup.com/markets.html | FX and commodity futures alongside rates; actual forward/hedge costs and margin/settlement require exact contracts. |
| eurex | H | https://www.eurex.com/ | Equity/index futures and options, contract specifications, settlement and open interest; licensed products. |
| clinicaltrials | H | https://clinicaltrials.gov/ | Study status, phase, interventions and result publication; preserve revisions and deduplicate EU registries. |

## Required dataset distinctions

Company financials: original filing timestamp, accounting framework, period/context, currency/unit, restatements, consolidated/standalone, share count, capex and cash flow. Compute FCF in Financial Math, not fetcher. Markets: raw trades, quotes, adjusted/unadjusted prices, dividend/split effective dates, historical listings/delistings, stale data, corporate action corrections; no survivor-only backtest. Funds: NAV vs traded price, AUM and units outstanding, net flows vs price change, exact holdings date, share-class and hedged share class, expense and tax structure, index reconstitution. FX: reference vs executable quote, spot vs forwards/swaps, settlement and FX basis. Macro: release time, revisions and forecast vintage; no backdating. Ownership: 13F/insider filings are delayed, incomplete and not guaranteed trade direction; avoid private personal profiling. Factors: academic simulated returns not live products and not necessarily available at historical cutoffs. Commodity: actual physical stock/flows vs futures contract/roll and benchmark price; quantities/units matter. Alternatives: proxies not direct proof, evaluate incremental signal after costs, reporting bias and privacy. Crypto and prediction market sources are read-only research, not trade integrations. Procurement: notice vs award vs payment vs issuer revenue, entity/parent linkage and timing. News and policy: actual publication/effective dates and original source lineage.

## Integration and checks

Existing SourceOps owns catalog/discovery, fetch-only modules acquire data, EconData validates/normalizes/PIT and storage persists; Research/Quant/Risk compute derived metrics. Reuse existing ACQ groups; no new mandatory product, service, implementation card or release gate. Existing design/independent review remains binding. No bypass of access controls, no scraping full text by default, no commercial redistribution inferred from public access. FRED/ALFRED stays restricted by SRC-001. New dataset approval requires current exact endpoint and rights, documented coverage, cost, rate limits and reproducible tests. Prioritize family rank then A/B/C; for tied rank use stable ID, not a fabricated accuracy score. High-priority gaps still include comprehensive PIT international stock history/delistings, options chains, OTC FX/credit, fund flows/holdings and granular supply chain; many sources commercially licensed. This is not an exhaustive inventory of every country, exchange or dataset.

Author verification: 160 existing + 93 new = 253, 21 enriched; 19 new documentary D and 74 discovery H. Checked unique IDs, facet membership, family ranks and ordering, unchanged restricted FRED and no activation. No live source endpoint, entitlement, independent review or runtime verification.
