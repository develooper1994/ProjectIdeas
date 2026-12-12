# Fixed income deep source research — developed-market expansion

Date: 2026-12-12. Scope: US, Türkiye and developed/advanced markets, global sources only where relevant to that scope. Extend [previous research](11-fixed-income-and-market-source-expansion.md) and [faceted catalog](source-catalog-facets.json); do not claim exhaustive global coverage. All new records are **research candidates**, not authorized live sources. D = publisher documentation or relevant publication family observed in this pass; H = official/provider discovery starting point, exact dataset not yet confirmed; V = commercial vendor documentation observed, no independent verification of advertised coverage. All access, fees, machine access, retention, model-use and redistribution rights remain unapproved. Preserve SRC-001 FRED restriction and SRC-004 fetch-only boundaries. No new service, card, subscription or implementation.

## New candidates (49)

| ID | Source | Geographic scope | Discovery link | Priority / evidence | Capability and limitation |
|---|---|---|---|---|---|
| ofr | Office of Financial Research | US | https://www.financialresearch.gov/short-term-funding-monitor/ | A / D | Repo markets, MMF holdings and short-term funding; overlap with SEC N-MFP and NY Fed; no independent double counting. |
| sifma | SIFMA fixed income statistics | US | https://www.sifma.org/research/statistics/us-fixed-income-securities-statistics | A / D | Issuance, outstanding and trading by sector; upstream source and aggregation definitions differ. |
| openfigi | OpenFIGI | GLOBAL | https://www.openfigi.com/api/documentation | A / D | FIGI mapping including ISIN and TRACE identifiers; mapping is not a price or ownership feed; review identifier rights. |
| fhfa | Federal Housing Finance Agency | US | https://www.fhfa.gov/data/comprehensive-data-inventory | B / D | UMBS/MBS disclosure and mortgage performance inventory; agency-origin overlaps. |
| fannie-mae | Fannie Mae capital markets | US | https://capitalmarkets.fanniemae.com/mortgage-backed-securities | B / D | PoolTalk issuance/monthly pool disclosures; separate loan-performance datasets and privacy/terms. |
| freddie-mac | Freddie Mac capital markets | US | https://capitalmarkets.freddiemac.com/ | B / H | Discover official securities disclosure and loan performance files; FHFA inventory corroborates publication family, exact endpoints pending. |
| ginnie-mae | Ginnie Mae | US | https://bulk.ginniemae.gov/ | B / D | Daily, weekly, factor and monthly pool/loan disclosures; large files, bounded extraction and privacy. |
| eiopa | EIOPA | EU | https://www.eiopa.europa.eu/tools-and-data/risk-free-interest-rate-term-structures_en | A / D | Regulatory risk-free term structures and methodologies; not executable yields. |
| icma | ICMA market data | EUROPE | https://www.icmagroup.org/market-practice-and-regulatory-policy/repo-and-collateral-markets/market-data/icma-european-repo-market-survey/ | A / D | European repo survey and secondary bond market studies; sample/period and upstream lineage. |
| afme | AFME securitisation research | EUROPE | https://www.afme.eu/publications/data-research/securitisation-data-snapshot-q3-2026/ | B / D | European securitisation issuance/market aggregates; third-party contributions. |
| aofm | Australian Office of Financial Management | AU | https://www.aofm.gov.au/data-hub | A / D | Treasury and indexed bond issuance, buybacks and securities lending; RMBS auction history separately. |
| aft | Agence France Trésor | FR | https://www.aft.gouv.fr/en/dernieres-adjudications | A / D | OAT auction history XLS, BTF short-term bills and inflation-linked/green instrument terms. |
| german-finance-agency | Deutsche Finanzagentur | DE | https://www.deutsche-finanzagentur.de/en/federal-securities/trading/tradeable-securities | A / D | Bund/Bobl/Schatz/Bubill instrument lists and auctions; Bundesbank prices remain distinct. |
| spain-tesoro | Tesoro Público | ES | https://www.tesoro.es/es/deuda-publica/subastas/resultados-subastas-anteriores | A / D | Historical auctions of Letras, Bonos, Obligaciones and indexed bonds. |
| dsta | Dutch State Treasury Agency | NL | https://english.dsta.nl/latest/statistical-information/issuance-results | A / D | Auction spreadsheets for Dutch State Loans and Treasury Certificates. |
| belgian-debt-agency | Belgian Debt Agency | BE | https://www.debtagency.be/en/productctstatistics | A / D | Treasury certificate auctions and outstanding XML; OLO bond data separately. |
| oebfa | Austrian Treasury OeBFA | AT | https://www.oebfa.at/en/presse/presseuebersicht/2026.html | B / D | Official government bond and treasury bill auction announcements/results. |
| igcp | Portugal IGCP | PT | https://www.igcp.pt/en/ | B / D | Government bonds and Treasury bills auction notices/results; verified individual 2026 notices. |
| riksgalden | Swedish National Debt Office | SE | https://en.riksgalden.se/en/statistics/statistics-regarding-government-securities/ | B / D | Auction history, switches/buybacks and outstanding securities. |
| norges-bank | Norges Bank | NO | https://www.norges-bank.no/en/ | B / D | Government debt management and published auction-calendar family; exact interface pending. |
| italy-treasury | Italian Treasury public debt | IT | https://www.dt.mef.gov.it/en/debito_pubblico/ | A / H | BOT/BTP/CCT and inflation-linked issuance; confirm current official data endpoints. |
| ntma | Ireland NTMA | IE | https://www.ntma.ie/ | B / H | Government debt issuance and auction discovery; exact dataset pending. |
| finland-treasury | Finland State Treasury | FI | https://www.treasuryfinland.fi/ | B / H | Government borrowing and benchmark issues; exact dataset pending. |
| danmarks-nationalbank | Danmarks Nationalbank | DK | https://www.nationalbanken.dk/en | B / H | Government debt, Danish mortgage bond and rates statistical families; exact series pending. |
| snb | Swiss National Bank | CH | https://data.snb.ch/en | B / H | Discover government curve/interest rate series and money-market statistics. |
| swiss-ffa | Swiss Federal Finance Administration | CH | https://www.efv.admin.ch/ | B / H | Federal bond and money-market debt register/auction discovery. |
| nz-debt-management | New Zealand Debt Management | NZ | https://debtmanagement.treasury.govt.nz/ | B / H | NZ government bonds and Treasury bills, tender and issuance discovery. |
| canada-finance | Canada Department of Finance | CA | https://www.canada.ca/en/department-finance.html | B / H | Federal debt management strategy and reports; BoC auction data separate. |
| boj | Bank of Japan | JP | https://www.stat-search.boj.or.jp/index_en.html | A / H | Time-series catalog; discover CP, corporate bond and JGB operations and rates separately. |
| eu-funding | European Commission EU borrowing | EU | https://commission.europa.eu/strategy-and-policy/eu-budget/eu-borrower-investor-relations_en | B / H | EU-Bonds/EU-Bills issuance and allocation; distinct issuer from ECB. |
| esm | European Stability Mechanism | EUROPE | https://www.esm.europa.eu/investors | B / H | ESM/EFSF debt issuance and investor information. |
| eib | European Investment Bank | GLOBAL | https://www.eib.org/en/investor-relations/index.htm | B / H | Multilateral issuer instruments and sustainability issuance. |
| cme | CME Group interest rates | US | https://www.cmegroup.com/markets/interest-rates.html | B / H | Treasury and SOFR futures/options, settlements/open interest and contract specifications; licensing. |
| eurex | Eurex fixed income derivatives | EUROPE | https://www.eurex.com/ | B / H | Bund/Bobl/Schatz and other rate derivatives; exact product/settlement feed and licensing. |
| dtcc | DTCC public data and reference services | US | https://www.dtcc.com/ | B / H | Discover public SDR dissemination and clearing metrics; distinguish FICC, SDR, GTR and commercial files; no assumed unrestricted data. |
| european-datawarehouse | European DataWarehouse | EUROPE | https://eurodw.eu/ | C / H | Securitisation repository and loan-level access eligibility/fees; no default access. |
| ecbc | European Covered Bond Council | EUROPE | https://hypo.org/ecbc/ | B / H | Covered bond market statistics and transparency resources; dataset and rights pending. |
| icma-green | ICMA sustainable finance reference | GLOBAL | https://www.icmagroup.org/sustainable-finance/ | B / H | Standards and reference discovery; not a complete live bond universe. |
| climate-bonds | Climate Bonds Initiative | GLOBAL | https://www.climatebonds.net/ | C / H | Green bond market classifications and reports; dataset entitlement pending. |
| moodys | Moody's Ratings | GLOBAL | https://ratings.moodys.com/ | C / H | Ratings and default/recovery research; commercial history and issuer publication rights separate. |
| sp-ratings | S&P Global Ratings | GLOBAL | https://www.spglobal.com/ratings/en/ | C / H | Rating histories, default studies and credit risk; verify NRSRO disclosure separately. |
| fitch | Fitch Ratings | GLOBAL | https://www.fitchratings.com/ | C / H | Issuer/security ratings and recovery studies; no inferred free bulk API. |
| jcr-er | JCR Eurasia Rating | TR | https://www.jcrer.com.tr/ | B / H | Turkish issuer/instrument rating reports; verify access and history. |
| cbonds | Cbonds | GLOBAL | https://cbonds.com/api/bonds/ | C / V | Vendor bond terms, market/history API; paid entitlement, exact coverage and origin. |
| bondfish | Bondfish | unknown | https://bondfish.com/en/api | C / V | Vendor reference, EOD yield/price and broker availability metadata; not proof of personal trade access. |
| lseg-fixed-income | LSEG fixed income | GLOBAL | https://www.lseg.com/en/data-catalogue/fixed-income | C / V | Commercial pricing, reference, index and analytics; evaluated price versus reported trade. |
| ice-fixed-income | ICE fixed income data | GLOBAL | https://www.ice.com/fixed-income-data-services | C / H | Evaluated prices, indices and curves; specific commercial dataset discovery. |
| bloomberg-fixed-income | Bloomberg fixed income data | GLOBAL | https://www.bloomberg.com/professional/ | C / H | Commercial BVAL, indices and reference discovery; no terminal access assumed. |
| atlantis-data | Atlantis Data Solutions | GLOBAL | https://www.atlantisdatasolutions.com/api | C / V | Vendor advertised API coverage only; independently verify data provenance and terms. |

## Existing records enriched (17)

| Existing ID | Documentary starting point | Dataset discovery |
|---|---|---|
| fed-board | https://www.federalreserve.gov/releases/cp/about.htm | Commercial paper rates and outstanding (DTCC-derived), Fed data catalog corporate MTN/new issues/dealer financing; estimated rate not individual trade. |
| ny-fed | https://markets.newyorkfed.org/static/docs/markets-api.html | SOFR/TGCR/BGCR, primary dealer positions/trades/fails, securities lending, SOMA and MBS operations, tri-party repo. Distinguish underlying shared OFR/DTCC origins. |
| treasury-fiscal | https://fiscaldata.treasury.gov/datasets/treasury-securities-buybacks/ | Buyback announcements/results for coupon debt and TIPS; supplement auction and outstanding debt research. |
| sec-edgar | https://www.sec.gov/data-research/sec-markets-data/dera-form-n-mfp-data-sets | N-MFP holdings downloadable; research N-PORT, ABS-EE and BDC data separately; source disclosures not evaluated prices. |
| ecb | https://data.ecb.europa.eu/data/datasets/EMMS/data-information | EMMS money market repo/short-term issuance/FX swap/OIS; CSEC issue stocks/flows, SHSS holdings; eligible assets daily list https://www.ecb.europa.eu/paym/html/midEA.en.html; collateral eligibility is not guarantee. |
| bis | https://data.bis.org/topics/OTC_DER/tables-and-dashboards | OTC rate/credit swaps including CDS aggregates by rating/maturity/counterparty; distinguish notional from exposure. |
| cftc | https://www.cftc.gov/About/EconomicAnalysis/ReportsOCE/index.htm | Weekly swap report interest rate/credit market positions and volume; Treasury/rate futures COT separate. |
| bist | https://www.borsaistanbul.com/endeksler/bist-kyd-endeksleri | BIST-KYD bond indices, TLREF/TLREFK benchmarks, repo and international bond markets; rights to feed/index history separate. |
| spk | https://spk.gov.tr/istatistikler/istatistiksel-veriler/aylik-istatistikler | Primary market securities issuance monthly statistics; official prospectus/qualified investor rules separate. |
| boe | https://www.bankofengland.co.uk/markets/sonia-benchmark/ | SONIA historical benchmark and sterling wholesale funding context, not a bond price. |
| esma-firds | https://www.esma.europa.eu/esmas-activities/markets-and-infrastructure/securitisation | Securitisation repository registry and regulatory scope; eligible access restricted by law; not unrestricted data. |
| finra | https://www.finra.org/finra-data/fixed-income | TRACE agency, Treasury, corporate and securitized product families; distinguish aggregate/public display from licensed detailed feeds. |
| boc | https://www.bankofcanada.ca/rates/interest-rates/ | Discover Government of Canada auction results, CORRA and benchmark rates in addition to curves; exact endpoint pending. |
| rba | https://www.rba.gov.au/statistics/tables/ | Corporate spread and government yield series, money-market/reference rates; verify underlying licensed inputs. |
| hmb | https://www.hmb.gov.tr/ | Discover domestic borrowing auction schedule/results, debt stock and external issue details, gold and sukuk issues; exact tables pending. |
| kap | https://www.kap.org.tr/ | Debt offering, financing bills, coupon/redemption, credit rating and restructuring disclosures; precise notice types pending. |
| world-bank | https://www.worldbank.org/en/programs/debt-statistics/statistics | Debt statistics aggregate and separate World Bank Treasury issuer securities discovery; issuer origin distinct from aggregates. |

Additional verification paths: ECB [SHSS](https://data.ecb.europa.eu/data/datasets/SHSS/data-information), [CSEC and other datasets](https://data.ecb.europa.eu/data/datasets), [collateral download](https://www.ecb.europa.eu/mopo/coll/assets/html/list-MID.en.html); NY Fed [primary dealer statistics](https://www.newyorkfed.org/markets/counterparties/primary-dealers-statistics), [repo statistics](https://www.newyorkfed.org/research/tri-party-repo); OFR [repo](https://www.financialresearch.gov/short-term-funding-monitor/datasets/repo/), [money market funds](https://www.financialresearch.gov/short-term-funding-monitor/datasets/mmf/); Fannie Mae [loan performance](https://capitalmarkets.fanniemae.com/credit-risk-transfer/fannie-mae-single-family-loan-performance-data); BIST [debt markets](https://www.borsaistanbul.com/piyasalar/borclanma-araclari-piyasasi), [TLREF](https://www.borsaistanbul.com/endeksler/tlref), [TLREFK](https://www.borsaistanbul.com/endeksler/tlrefk). The links are documentary starting points, not a tested acquisition implementation.

## Fixed-income intelligence and research requirements

These are candidate research questions, not recommendations or a strategy promotion. Interest rate and credit positions can suffer large losses; no automatic leverage, margin or live execution. Assign these to existing L06/L09/L10/L11/L13 owners when their phases are eligible, not to connectors. No new mandatory Quant work, phase gate or schema implied.

| Research family | Necessary evidence | Main limitations / risk |
|---|---|---|
| Cash management / ladder / liability matching | Bills, issue/settlement/cash-flow calendar, money-market yields, coupon conventions | Reinvestment, credit, tax and accessibility |
| Duration / curve shape / carry and rolldown | Zero/par curves, actual bond prices, cashflows, financing rates | Curve movement, bid-ask, model basis, negative carry |
| Inflation-linked / real return | Nominal and real yields, official CPI, indexation rules, deflation floors | Inflation lag, liquidity premium, currency |
| Credit relative value / rating migration / fallen angels | Matched duration/currency/seniority, trades/quotes, time-valid ratings, issuer debt and covenants | Default, spread widening, stale/evaluated prices, survivorship |
| Corporate financing stress / refinancing wall | Issue terms, maturity/call schedules, issuer financials, CP, credit spreads, default/recovery | Private debt gaps; issuer and guarantor mapping |
| Liquidity and funding stress | Repo/SOFR/€STR/SONIA/TLREF, dealer positions/fails, collateral/haircuts, MMF holdings | Aggregates, shared upstream, funding rollover, repo not guaranteed |
| Cross-country/currency relative value | Matched curves, FX spot/forward, hedge cost, settlement/holiday and tax conventions | FX basis, currency and country risks |
| Rate hedge / curve trades research | Cash bonds, interest-rate futures/swaps/options, contract specs, settlement, margin and basis | Leverage, variation margin, collateral calls, model error; no guaranteed hedge |
| Securitised cash flows | Pool factors, amortization, tranche waterfall, loan performance, prepayment/default assumptions | Extension/contraction, model, credit and privacy risks |
| Distressed/restructuring | Defaults, seniority, security/covenants, insolvency/restructuring events, recovery | Illiquidity, complex legal rights, recovery uncertainty |
| Fund/ETF vs individual bonds | Historical holdings, NAV/market price, cash distributions, index methodology, duration and tracking | Fund fees, turnover, liquidity, differing cash-flow horizons |

Dataset-level facets should distinguish price type (executed, quote, evaluated, indicative, modeled), instrument subtype, rate conventions, credit seniority, currency, issuer vs venue geography, coupon schedule and options; use typed terms rather than free-text guesses. Add exact coverage/availability and original source to each binding. Source-level facet matches are only discovery. Record publication lag, correction/cancellation, volume caps, delisting, default, missingness, rights and upstream overlap. Never infer same-dataset availability from provider-level tag unions. Separate institutional-only or qualified-investor access from research availability; actual trading eligibility is not established by a publicly displayed bond.

## Remaining gaps and next actions

Prioritize existing ACQ-05/07/06/04/11 discovery, then optional vendor comparisons only if lawful public sources do not fill a measured gap. Confirm granular corporate OTC trade coverage, individual default/recovery and historical ratings, swap quotes/curves, bid/ask history, complete MBS/ABS/CLO terms, historical index constituents, and broker-available quantities/fees. Public and institutional access differ by market. Named official candidates with H status need dataset verification, and commercial V claims need independent diligence. Investigate regional sources for the remaining developed-market coverage gaps (including Greece if in scope, Israel, and other selected jurisdictions), local auction endpoints and exchange/APAs; this pass is not a comprehensive global inventory. No provider-specific fetcher owns database, durable cache, historical archive, portfolio or pricing analytics. Existing P0-03/P1-06/P3-05 conditional discovery path and P0–P7 design gates remain unchanged.

Author checks: 111 prior records + 49 new = 160, 17 enriched; 19 new D, 26 H, 4 V; unique IDs, facet vocabulary and FRED restriction checked. No live data request, account entitlement, independent review, benchmark or runtime acceptance.
