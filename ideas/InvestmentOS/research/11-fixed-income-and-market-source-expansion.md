# Fixed income and developed-market source expansion

Date: 2026-12-12. Owner scope: explicitly include government and private-sector/corporate bonds; prioritize US, Türkiye and developed markets (European markets including UK, Switzerland and Nordics; Japan, Canada, Australia, New Zealand, Singapore, Hong Kong; Korea as an additional advanced-market candidate with classification differences). Global institutions may supply scoped datasets. This is documentary discovery, not approval or an implementation milestone. Existing SRC-001/002/003/004, registry, rights, responsibility boundaries and release gates remain in force.

## Existing source records enriched (no duplicates)

| Existing catalog ID | Dataset | Primary documentation | Research observation |
|---|---|---|---|
| treasury-fiscal | Treasury auctions | https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/ | Government auction results and instrument terms; JSON API; not secondary trades. |
| finra | FINRA TRACE | https://syndication.finra.org/content/what-trace-and-how-can-it-help-me | Reported OTC corporate/agency/structured bond transactions. Public display and enhanced historical data rights differ; verify fee/contract. |
| evds | TCMB securities statistics | https://www.tcmb.gov.tr/wps/wcm/connect/tr/tcmb%2Btr/main%2Bmenu/istatistikler/parasal%2Bve%2Bfinansal%2Bistatistikler/menkul%2Bkiymet%2Bistatistikleri | Government and company debt securities by holder, currency and maturity; aggregate, not individual trades. |
| bist | BIST debt securities | https://www.borsaistanbul.com/en/data/debt-securities-market-data | Official market data and valuation reports; public files not equivalent to licensed feeds. Products: https://www.borsaistanbul.com/en/markets/debt-securities-market/products |
| kap | KAP debt issue and redemption notices | https://www.kap.org.tr/tr/Bildirim/1652114 | Example official corporate issue notice with ISIN, coupon, tenor and amount; separate coupon/redemption notices; not a live trade feed. |
| sec-edgar | SEC credit rating history disclosure and EDGAR | https://www.sec.gov/data-research/structured-data/rating-history-files-publication-guide | EDGAR issuer filings plus distinct NRSRO publisher-disclosed XBRL rating history pathway; actual rating data originates at agencies, not SEC EDGAR. |
| ecb | ECB yield curves and securities statistics | https://data.ecb.europa.eu/methodology/yield-curves | Estimated government curves; separately debt securities issuance/holdings aggregates: https://data.ecb.europa.eu/key-figures/financial-markets-and-securities |
| bis | BIS debt securities statistics | https://data.bis.org/topics/DSS | Domestic/international debt securities aggregates by issuer sector and currency; bulk https://data.bis.org/bulkdownload; no individual trades. |
| fed-board | Fed corporate spreads and excess bond premium | https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm | Aggregate spreads/premia; some third-party vendor inputs and distinct rights; no FRED workaround. |
| hmb | Turkey Treasury | https://www.hmb.gov.tr/ | Existing sovereign debt candidate; no claim of newly verified granular data. |

## New source candidates

| ID | Source | Coverage | Primary documentation | Priority / ACQ group | Research observation and limit |
|---|---|---|---|---|---|
| us-treasury-yields | US Treasury yield curves | US | https://home.treasury.gov/treasury-daily-interest-rate-xml-feed | A / ACQ-05 | Official daily par nominal/real curves, XML and CSV archive; curve estimates, not trades. |
| msrb-emma | MSRB EMMA | US | https://emma.msrb.org/TradeData/PriceDiscovery | B / ACQ-07, ACQ-06 | Public municipal trade/disclosure search; bulk and rating rights separate. |
| esma-firds | ESMA FIRDS and rating registers | EU | https://www.esma.europa.eu/publications-and-data/databases-and-registers | A / ACQ-07, ACQ-06 | FIRDS full/delta reference files; ERP rating history is a different dataset, not trade data. https://www.esma.europa.eu/document/firds-instructions-access-and-download-full-and-delta-reference-data-files |
| eu-bond-tape | EU bond consolidated tape (fairCT candidate) | EU | https://www.esma.europa.eu/esmas-activities/markets-and-infrastructure/consolidated-tape-providers | B / ACQ-07 | Ediphy fairCT selected 2025-07-03; live availability and entitlement unverified. Do not infer launch from selection. |
| euronext-bonds | Euronext bonds | EUROPE | https://www.euronext.com/en/listing/bonds | B / ACQ-07, ACQ-06 | Listed instrument and issuer discovery; exchange feed rights and coverage separate. |
| luxse | Luxembourg Stock Exchange | LU | https://www.luxse.com/market-overview/official-list | B / ACQ-07, ACQ-06 | Official daily security list, prospectus discovery; listing without trading possible; venue location not issuer domicile. |
| uk-bond-tape | ETS Connect UK bond consolidated tape | GB | https://www.fca.org.uk/markets/data-reporting-services-providers/bond-consolidated-tape | A / ACQ-07 | Launched 2026-06-22 per FCA https://www.fca.org.uk/news/press-releases/investors-get-real-time-view-uk-bond-market-activity-first-time; access fees/delay/history/rights to verify. |
| uk-dmo | UK Debt Management Office | GB | https://www.dmo.gov.uk/data/gilt-market/ | B / ACQ-05, ACQ-07 | Official gilt prices, yields, issuance and turnover. |
| boe | Bank of England | GB | https://www.bankofengland.co.uk/statistics/yield-curves | B / ACQ-04, ACQ-05 | Fitted nominal/real UK curves, distinct from transaction data. |
| bundesbank-bonds | Deutsche Bundesbank federal securities | DE | https://www.bundesbank.de/en/service/federal-securities/prices-and-yields | B / ACQ-04, ACQ-07 | ISIN-level federal securities reference prices and yields, not executable quotes. |
| ciro | CIRO Bond Trade Data | CA | https://bondtradedata.ciro.ca/ | A / ACQ-07 | Public reported secondary trades; coverage, publication delays and volume caps. https://www.ciro.ca/markets/corporate-and-government-bond-information |
| boc | Bank of Canada bond yields | CA | https://www.bankofcanada.ca/rates/interest-rates/bond-yield-curves/ | B / ACQ-05 | Daily government zero-coupon curve files; benchmark yields separate. |
| jsda | Japan Securities Dealers Association | JP | https://www.jsda.or.jp/en/statistics/bonds/bond_trade/index.html | A / ACQ-07 | Reported OTC corporate contract prices and historical downloads; separately statistical reference yields/rating matrix https://market.jsda.or.jp/en/statistics/bonds/prices/otc/index.html |
| japan-mof | Japan Ministry of Finance JGBs | JP | https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/ | B / ACQ-05 | Government constant-maturity yields and auction history https://www.mof.go.jp/english/policy/jgbs/auction/past_auction_results/index.html |
| rba | Reserve Bank of Australia | AU | https://www.rba.gov.au/statistics/tables/ | A / ACQ-05 | F3 corporate yield aggregates and constituent information; government yields F2; separate vendor input rights. |
| asx-bonds | ASX bonds | AU | https://www.asx.com.au/markets/trade-our-cash-market/overview/bonds.html | B / ACQ-07 | Exchange-listed debt and interest-rate security prices; not full OTC universe. |
| six-bonds | SIX Swiss Exchange bonds | CH | https://www.six-group.com/en/market-data/bonds.html | B / ACQ-07 | Listed straight/FRN/convertible/ABS/green bonds and market reports; data licensing separate. |
| nordic-stamdata | Nordic Trustee Stamdata | DK,FI,NO,SE | https://nordictrustee.com/service/bond-reference-data-stamdata/ | C / ACQ-07, ACQ-06 | Commercial reference/corporate actions and default/recovery dataset https://nordictrustee.com/service/default-recovery-data/; no assumed free access. |
| nordic-bond-pricing | Nordic Bond Pricing | NO,SE | https://www.nordicbondpricing.no/services | C / ACQ-07 | Evaluated prices and benchmarks, Swedish trade aggregates; licensed feeds, not trades. |
| rbnz | Reserve Bank of New Zealand | NZ | https://www.rbnz.govt.nz/statistics/series/exchange-and-interest-rates/wholesale-interest-rates | B / ACQ-05 | Wholesale rates and government bond yields; third-party inputs. |
| nzx-debt | NZX Debt Market | NZ | https://www.nzx.com/markets/NZDX | B / ACQ-07, ACQ-06 | Listed debt and issuer announcements; quote/price rights separate. |
| mas | Monetary Authority of Singapore | SG | https://www.mas.gov.sg/development/fixed-income | B / ACQ-05 | Corporate debt market reports and aggregate issuance; no assumed transaction-level feed. |
| hkma | Hong Kong Monetary Authority | HK | https://www.hkma.gov.hk/eng/data-publications-and-research/data-and-statistics/economic-financial-data-for-hong-kong | B / ACQ-05 | Government yield and aggregate financial statistics; granular corporate data gap. |
| kofia | Korea Financial Investment Association | KR | https://eng.kofia.or.kr/brd/m_19/list.do | B / ACQ-07 | OTC bond market trends and bond info center; exact access/data definitions pending. Korea classification differs across index providers; include as additional advanced market. |
| adb-bonds | ADB AsianBondsOnline | MULTI_COUNTRY | https://asianbondsonline.adb.org/ | B / ACQ-04, ACQ-05 | Regional bond indicators and yield curves; filter to selected developed markets; upstream dependencies and rights per series. |
| nrsro-rating-files | NRSRO rating agency history files | MULTI_COUNTRY | https://www.sec.gov/about/divisions-offices/office-credit-ratings/disclosure-of-credit-rating-histories | B / ACQ-06, ACQ-07 | SEC disclosure guide points to agency-origin XBRL history; actual agency roots/terms required; no blanket current ratings or default coverage. |

## Required dataset discovery coverage

Do not treat all fixed income as one homogeneous price series. Distinguish sovereign, corporate (financial/nonfinancial; investment grade/high yield when supported by time-valid rating), municipal, agency, supranational, covered bonds, securitized MBS/ABS, sukuk, bills/commercial paper, inflation-linked, floating, zero-coupon, convertible, callable/putable/perpetual, local/foreign currency, and bond funds/ETFs. These are future dataset/instrument descriptors, not blanket claims of availability for each provider. Eurobond denotes international issuance context, not necessarily EUR currency.

Discovery must cover:
- Instrument and issuer identity (ISIN/CUSIP where licensed, LEI, issuer/guarantor, issuance jurisdiction, trading venue, currency; separate from geographic scope).
- Terms and issue documents: issue/maturity dates, coupon/reset benchmark/spread, coupon frequency, day count, seniority/security, covenant, call/put schedule, denomination, nominal amount, minimum trade and investor eligibility.
- Primary auctions and issue events, coupon/reset/redemption and default/restructuring events; no assumption of a full historical dataset.
- Secondary reported trade price/size/time, quote bid/ask, reference/evaluated price, clean/dirty price and accrued interest, price unit, delay, volume cap, correction/cancellation and coverage flags; never conflate these kinds.
- Government nominal/real, zero/par/forward curves and corporate yield/spread curves; rating history, credit spread, default and recovery; CDS separately where lawfully available. Credit rating is an opinion, not guaranteed quality.
- Benchmark/ETF holdings and total-return data where permitted, plus issuer filings and macro debt outstanding/issuance/flows. Aggregate data is not evidence for an individual bond price.
- Derived YTM/YTC/YTW, duration, convexity, spread/OAS, cash flow valuation and FX-adjusted return belong to Financial Math/Quant under explicit convention/assumption, not fetch-only connectors. Credit/default scenarios and portfolio limits belong to Forecast/Risk. Avoid forward leakage and survivorship; retain historically valid rating, issue and instrument terms when authorized.

SourceOps owns registry/selection, source-level tags and dataset eligibility; fetch-only connector owns source-native acquisition/decoding; EconData owns accepted mappings, PIT and quality; storage owns persistence. Existing ACQ-05/06/07/04/11 groups suffice; shared protocol reuse and independently selectable small source adapters, not a new mandatory fixed-income project. Source-level facets are provisional union hints, not a dataset-level assertion; add exact dataset bindings only after entitlement and conformance. For trading coverage, distinguish issuer location, trading venue, currency and observation geography. Keep FRED/ALFRED disabled; original publisher use requires its own rights. Public website access does not grant API/retention/model/redistribution rights. No subscriptions, live data activation, source scraping or code.

## Prioritization and gaps

A: Treasury auction/curve, FINRA TRACE, KAP/BIST/EVDS, ECB/BIS, CIRO, JSDA, UK tape, ESMA reference/rating discovery, RBA. B: other developed-market official institutions/exchanges. C: commercial Nordic services only if missing lawful coverage justifies cost. A/B/C is discovery priority, not P0/P1 release readiness. Investigate individual corporate bonds, callable terms, credit ratings, default and recoveries before claiming fixed-income completeness; a comprehensive free cross-market OTC price or credit history feed is not established. Separate full-text prospectus rights and third-party ratings from platform metadata. Exact pricing/quotas/auth/retention and current operation rights remain unknown until verified.

Verification: primary publisher documentation and public capability descriptions inspected on 2026-12-12; no live endpoint requests, subscription checks, rights approval or independent review. Prior US/Türkiye sources reused by ID; new sources added to the existing faceted catalog. No pinned contract or card changes.
