# Category source depth and priority ranking

Date: 2026-12-12. Scope: US, Türkiye and developed markets first, global sources where relevant; additional advanced markets are candidate scope, not mandatory coverage. Extends [cross-asset research](13-cross-asset-and-economic-source-priorities.md) and the [faceted catalog](source-catalog-facets.json). Research only, no live acquisition or approval. O = relevant publisher capability surfaced in public documentation in this pass; H = named discovery candidate, precise dataset or terms not confirmed. Do not infer operational rights from either status.

## Ordering policy

Retain the 24 data-family priorities. Each source receives a separate consecutive rank in each family (`research_priority.category_ranks`). Editorial foundational anchors reflect investment utility, geographic relevance and original publisher importance, then existing A/B/C discovery priority, publisher role, newly observed documentation and stable ID. This is a qualitative discovery order, not empirical reliability, coverage or value-for-money measurement. Actual selection requires lawful dataset-specific rights, need, quality, freshness, cost, lineage and coverage; no activated source or fee assumed. FRED/ALFRED remains restricted and last in its family. Do not count same-origin aliases as independent corroboration. Same-provider distinct dataset/venue records should share adapter/core and source-root lineage where applicable.

## Coverage change and category leaders

| Rank | Family | Before | After | Increase | Top 5 provisional sources (in order) |
|---|---|---:|---:|---:|---|
| 1 | company_fundamentals | 19 | 26 | +7 | SEC EDGAR; KAP; JPX J-Quants; Japan FSA EDINET; Korea FSS OpenDART |
| 2 | market_prices_actions | 47 | 53 | +6 | Borsa Istanbul; JPX J-Quants; Alpaca Market Data; Nasdaq Trader; NYSE market data |
| 3 | fixed_income_credit | 84 | 91 | +7 | US Treasury yield curves; Treasury Fiscal Data; FINRA; Borsa Istanbul; TCMB EVDS |
| 4 | global_liquidity_flows | 22 | 30 | +8 | Federal Reserve Board; New York Fed; ECB; BIS; IMF |
| 5 | macro_vintages | 25 | 32 | +7 | BLS; BEA; TCMB EVDS; TÜİK; Eurostat |
| 6 | funds_etfs | 17 | 26 | +9 | SEC EDGAR; TEFAS; ICI; EFAMA fund statistics; Vanguard |
| 7 | fx_hedging | 7 | 13 | +6 | ECB; BIS; TCMB EVDS; Bank of Canada bond yields; Sveriges Riksbank rates API |
| 8 | expectations_nowcasts | 16 | 21 | +5 | Philadelphia Fed real-time research; ECB; Atlanta Fed GDPNow; New York Fed; TCMB EVDS |
| 9 | derivatives_positioning | 15 | 20 | +5 | CFTC COT; Options Clearing Corporation; Cboe; CME Group interest rates; Eurex fixed income derivatives |
| 10 | banking_stability | 10 | 18 | +8 | FDIC BankFind; FFIEC Central Data Repository; European Banking Authority; BDDK; Federal Reserve Board |
| 11 | ownership_insiders | 11 | 21 | +10 | SEC EDGAR; KAP; Korea FSS OpenDART; Japan FSA EDINET; GLEIF |
| 12 | factor_history | 13 | 17 | +4 | Kenneth French Data Library; Open Source Asset Pricing; Global Factor Data (JKP); Hou-Xue-Zhang q-factor library; AQR Data Library |
| 13 | commodities_energy_agriculture | 20 | 24 | +4 | EIA; EPİAŞ; USDA Quick Stats; FAOSTAT; World Bank |
| 14 | policy_geopolitics | 19 | 23 | +4 | Resmi Gazete; Federal Register; EUR-Lex; OFAC; US Bureau of Industry and Security |
| 15 | trade_supply_networks | 13 | 19 | +6 | UN Comtrade; Eurostat Comext; USITC DataWeb; HMRC UK Trade Info; OECD |
| 16 | real_estate | 12 | 19 | +7 | TCMB EVDS; Federal Housing Finance Agency; Eurostat; BIS; UK Office for National Statistics |
| 17 | public_procurement | 4 | 8 | +4 | USAspending; EU Tenders Electronic Daily; Türkiye EKAP; UK Find a Tender and Contracts Finder; SAM.gov public opportunities |
| 18 | consumer_labor | 11 | 21 | +10 | BLS; TÜİK; UK Office for National Statistics; Statistics Canada WDS; Australian Bureau of Statistics |
| 19 | technology_science | 9 | 13 | +4 | OpenAlex; Crossref; USPTO; WIPO; European Patent Office Open Patent Services |
| 20 | health_biotech | 6 | 10 | +4 | ClinicalTrials.gov; openFDA; European Medicines Agency; EU Clinical Trials Information System; WHO ICTRP |
| 21 | crypto_onchain | 7 | 11 | +4 | Coinbase public market data; Kraken market data; BtcTurk market data; mempool.space; Etherscan |
| 22 | climate_disasters | 8 | 11 | +3 | NOAA; Copernicus; NASA Earthdata; European Environment Agency; USGS earthquake catalog |
| 23 | physical_alternative | 6 | 10 | +4 | US Bureau of Transportation Statistics; NASA Earthdata; Copernicus; EUROCONTROL; Earth Observation Group VIIRS night lights |
| 24 | sentiment_prediction | 4 | 9 | +5 | GDELT; AAII Investor Sentiment Survey; Economic Policy Uncertainty index; Cboe; Google Trends |

## Complete category-specific source order

### 1. company_fundamentals

1. `sec-edgar` — SEC EDGAR
2. `kap` — KAP
3. `jpx-jquants` — JPX J-Quants
4. `edinet` — Japan FSA EDINET
5. `opendart` — Korea FSS OpenDART
6. `inpi-rne` — France INPI RNE
7. `fca-nsm` — UK FCA National Storage Mechanism
8. `sedar-plus` — Canada SEDAR+
9. `companies-house` — UK Companies House
10. `amf-bdifs` — France AMF BDIF
11. `evds` — TCMB EVDS
12. `german-company-register` — German Unternehmensregister
13. `asx-announcements` — ASX company announcements
14. `hkexnews` — HKEXnews
15. `nzx-equities` — NZX equity market
16. `sgx` — Singapore Exchange
17. `asic-registers` — ASIC registers
18. `swiss-zefix` — Swiss Zefix
19. `luxse` — Luxembourg Stock Exchange
20. `msrb-emma` — MSRB EMMA
21. `company-ir` — Company investor relations
22. `open-ownership` — Open Ownership
23. `openfilings` — OpenFilings
24. `yahoo-finance` — Yahoo Finance
25. `alpha-vantage` — Alpha Vantage
26. `fmp` — Financial Modeling Prep

### 2. market_prices_actions

1. `bist` — Borsa Istanbul
2. `jpx-jquants` — JPX J-Quants
3. `alpaca` — Alpaca Market Data
4. `nasdaq-trader` — Nasdaq Trader
5. `nyse` — NYSE market data
6. `deutsche-boerse` — Deutsche Börse Xetra data
7. `euronext-bonds` — Euronext bonds
8. `openfigi` — OpenFIGI
9. `krx` — Korea Exchange data
10. `esma-firds` — ESMA FIRDS and rating registers
11. `fca-nsm` — UK FCA National Storage Mechanism
12. `sec-edgar` — SEC EDGAR
13. `treasury-fiscal` — Treasury Fiscal Data
14. `asx-announcements` — ASX company announcements
15. `hkexnews` — HKEXnews
16. `kap` — KAP
17. `london-stock-exchange` — London Stock Exchange
18. `nasdaq-nordic` — Nasdaq Nordic
19. `nzx-equities` — NZX equity market
20. `sgx` — Singapore Exchange
21. `tsx` — TMX Toronto Stock Exchange
22. `openbb` — OpenBB provider catalog
23. `bundesbank-bonds` — Deutsche Bundesbank federal securities
24. `asx-bonds` — ASX bonds
25. `athens-exchange` — Athens Exchange
26. `bme` — BME Spanish exchanges
27. `borsa-italiana` — Borsa Italiana
28. `cboe` — Cboe
29. `cboe-europe` — Cboe Europe equities
30. `eurex` — Eurex fixed income derivatives
31. `luxse` — Luxembourg Stock Exchange
32. `nzx-debt` — NZX Debt Market
33. `six-bonds` — SIX Swiss Exchange bonds
34. `taiwan-exchange` — Taiwan Stock Exchange
35. `takasbank` — Takasbank
36. `tase` — Tel Aviv Stock Exchange
37. `vienna-exchange` — Vienna Stock Exchange
38. `nasdaq-data-link` — Nasdaq Data Link
39. `tradingview` — TradingView
40. `yahoo-finance` — Yahoo Finance
41. `edi-corporate-actions` — Exchange Data International
42. `alpha-vantage` — Alpha Vantage
43. `crsp` — CRSP
44. `databento` — Databento
45. `fmp` — Financial Modeling Prep
46. `ftse-russell` — FTSE Russell
47. `massive` — Massive market data
48. `msci` — MSCI index data
49. `nordic-stamdata` — Nordic Trustee Stamdata
50. `norgate` — Norgate Data
51. `sp-dji` — S&P Dow Jones Indices
52. `stooq` — Stooq
53. `tiingo` — Tiingo

### 3. fixed_income_credit

1. `us-treasury-yields` — US Treasury yield curves
2. `treasury-fiscal` — Treasury Fiscal Data
3. `finra` — FINRA
4. `bist` — Borsa Istanbul
5. `evds` — TCMB EVDS
6. `kap` — KAP
7. `ecb` — ECB
8. `bis` — BIS
9. `ciro` — CIRO Bond Trade Data
10. `jsda` — Japan Securities Dealers Association
11. `riksbank` — Sveriges Riksbank rates API
12. `aft` — Agence France Trésor
13. `aofm` — Australian Office of Financial Management
14. `bank-korea` — Bank of Korea ECOS
15. `belgian-debt-agency` — Belgian Debt Agency
16. `boj` — Bank of Japan
17. `dsta` — Dutch State Treasury Agency
18. `eiopa` — EIOPA
19. `esma-firds` — ESMA FIRDS and rating registers
20. `fed-board` — Federal Reserve Board
21. `german-finance-agency` — Deutsche Finanzagentur
22. `italy-treasury` — Italian Treasury public debt
23. `ny-fed` — New York Fed
24. `rba` — Reserve Bank of Australia
25. `sec-edgar` — SEC EDGAR
26. `spain-tesoro` — Tesoro Público
27. `sifma` — SIFMA fixed income statistics
28. `uk-bond-tape` — ETS Connect UK bond consolidated tape
29. `openfigi` — OpenFIGI
30. `bank-israel` — Bank of Israel
31. `greece-debt` — Greece Ministry of Economy and Finance public debt
32. `bank-greece` — Bank of Greece
33. `boc` — Bank of Canada bond yields
34. `boe` — Bank of England
35. `bundesbank-bonds` — Deutsche Bundesbank federal securities
36. `canada-finance` — Canada Department of Finance
37. `danmarks-nationalbank` — Danmarks Nationalbank
38. `eu-funding` — European Commission EU borrowing
39. `fhfa` — Federal Housing Finance Agency
40. `finland-treasury` — Finland State Treasury
41. `ginnie-mae` — Ginnie Mae
42. `hk-bond-market` — Hong Kong Government Bond Programme
43. `hkma` — Hong Kong Monetary Authority
44. `hmb` — Turkey Ministry of Treasury and Finance
45. `igcp` — Portugal IGCP
46. `japan-mof` — Japan Ministry of Finance JGBs
47. `korea-treasury` — Korea Ministry of Economy and Finance KTB
48. `mas` — Monetary Authority of Singapore
49. `norges-bank` — Norges Bank
50. `ntma` — Ireland NTMA
51. `nz-debt-management` — New Zealand Debt Management
52. `oebfa` — Austrian Treasury OeBFA
53. `rbnz` — Reserve Bank of New Zealand
54. `riksgalden` — Swedish National Debt Office
55. `snb` — Swiss National Bank
56. `spk` — SPK
57. `swiss-ffa` — Swiss Federal Finance Administration
58. `uk-dmo` — UK Debt Management Office
59. `adb-bonds` — ADB AsianBondsOnline
60. `asx-bonds` — ASX bonds
61. `dtcc` — DTCC public data and reference services
62. `euronext-bonds` — Euronext bonds
63. `luxse` — Luxembourg Stock Exchange
64. `msrb-emma` — MSRB EMMA
65. `nzx-debt` — NZX Debt Market
66. `six-bonds` — SIX Swiss Exchange bonds
67. `tase` — Tel Aviv Stock Exchange
68. `afme` — AFME securitisation research
69. `ecbc` — European Covered Bond Council
70. `eib` — European Investment Bank
71. `esm` — European Stability Mechanism
72. `fannie-mae` — Fannie Mae capital markets
73. `freddie-mac` — Freddie Mac capital markets
74. `icma-green` — ICMA sustainable finance reference
75. `kofia` — Korea Financial Investment Association
76. `eu-bond-tape` — EU bond consolidated tape (fairCT candidate)
77. `jcr-er` — JCR Eurasia Rating
78. `nrsro-rating-files` — NRSRO rating agency history files
79. `climate-bonds` — Climate Bonds Initiative
80. `atlantis-data` — Atlantis Data Solutions
81. `bloomberg-fixed-income` — Bloomberg fixed income data
82. `bondfish` — Bondfish
83. `cbonds` — Cbonds
84. `european-datawarehouse` — European DataWarehouse
85. `fitch` — Fitch Ratings
86. `ice-fixed-income` — ICE fixed income data
87. `lseg-fixed-income` — LSEG fixed income
88. `moodys` — Moody's Ratings
89. `nordic-bond-pricing` — Nordic Bond Pricing
90. `nordic-stamdata` — Nordic Trustee Stamdata
91. `sp-ratings` — S&P Global Ratings

### 4. global_liquidity_flows

1. `fed-board` — Federal Reserve Board
2. `ny-fed` — New York Fed
3. `ecb` — ECB
4. `bis` — BIS
5. `imf` — IMF
6. `treasury-tic` — Treasury TIC
7. `ofr` — Office of Financial Research
8. `evds` — TCMB EVDS
9. `efama` — EFAMA fund statistics
10. `aofm` — Australian Office of Financial Management
11. `bank-korea` — Bank of Korea ECOS
12. `boj` — Bank of Japan
13. `chicago-fed` — Chicago Fed data
14. `rba` — Reserve Bank of Australia
15. `treasury-fiscal` — Treasury Fiscal Data
16. `icma` — ICMA market data
17. `bank-israel` — Bank of Israel
18. `apra` — Australian Prudential Regulation Authority
19. `boe` — Bank of England
20. `korea-treasury` — Korea Ministry of Economy and Finance KTB
21. `usgs` — USGS
22. `cls` — CLS Group market data
23. `dtcc` — DTCC public data and reference services
24. `fsb` — Financial Stability Board
25. `mkk-vap` — MKK VAP
26. `unctadstat` — UNCTAD Data Hub
27. `investment-association` — UK Investment Association
28. `world-gold-council` — World Gold Council
29. `bondfish` — Bondfish
30. `epfr` — EPFR

### 5. macro_vintages

1. `bls` — BLS
2. `bea` — BEA
3. `evds` — TCMB EVDS
4. `tuik` — TÜİK
5. `eurostat` — Eurostat
6. `philadelphia-fed` — Philadelphia Fed real-time research
7. `imf` — IMF
8. `oecd` — OECD
9. `statistics-canada` — Statistics Canada WDS
10. `ons` — UK Office for National Statistics
11. `abs-statistics` — Australian Bureau of Statistics
12. `atlanta-fed` — Atlanta Fed GDPNow
13. `census` — US Census
14. `destatis` — Destatis GENESIS
15. `ecb` — ECB
16. `estat-japan` — Japan e-Stat
17. `fed-board` — Federal Reserve Board
18. `insee` — INSEE
19. `treasury-fiscal` — Treasury Fiscal Data
20. `bis` — BIS
21. `boc` — Bank of Canada bond yields
22. `canada-finance` — Canada Department of Finance
23. `cleveland-fed` — Cleveland Fed data
24. `dallas-fed` — Dallas Fed data
25. `hmb` — Turkey Ministry of Treasury and Finance
26. `kosis` — Korean Statistical Information Service
27. `sbb` — Turkey Strategy and Budget Presidency
28. `world-bank` — World Bank
29. `jst-macrohistory` — Jorda-Schularick-Taylor Macrohistory
30. `shiller` — Robert Shiller data
31. `nber` — NBER research data
32. `fred` — FRED/ALFRED

### 6. funds_etfs

1. `sec-edgar` — SEC EDGAR
2. `tefas` — TEFAS
3. `ici` — ICI
4. `efama` — EFAMA fund statistics
5. `vanguard` — Vanguard
6. `ishares` — iShares
7. `state-street` — State Street
8. `invesco` — Invesco
9. `wisdomtree` — WisdomTree fund holdings
10. `sedar-plus` — Canada SEDAR+
11. `euronext-bonds` — Euronext bonds
12. `takasbank` — Takasbank
13. `investment-association` — UK Investment Association
14. `dimensional-funds` — Dimensional Fund Advisors
15. `fidelity-funds` — Fidelity fund research
16. `global-x` — Global X ETFs
17. `schwab-am` — Schwab Asset Management
18. `sprott-funds` — Sprott funds
19. `victory-capital` — Victory Capital
20. `world-gold-council` — World Gold Council
21. `tidal` — Tidal Financial Group
22. `justetf` — JustETF
23. `etf-com` — ETF.com
24. `etfdb` — ETF Database
25. `epfr` — EPFR
26. `morningstar` — Morningstar

### 7. fx_hedging

1. `ecb` — ECB
2. `bis` — BIS
3. `evds` — TCMB EVDS
4. `boc` — Bank of Canada bond yields
5. `riksbank` — Sveriges Riksbank rates API
6. `ny-fed` — New York Fed
7. `cme` — CME Group interest rates
8. `boe` — Bank of England
9. `cls` — CLS Group market data
10. `fed-board` — Federal Reserve Board
11. `imf` — IMF
12. `bank-israel` — Bank of Israel
13. `oanda-market-data` — OANDA market data

### 8. expectations_nowcasts

1. `philadelphia-fed` — Philadelphia Fed real-time research
2. `ecb` — ECB
3. `atlanta-fed` — Atlanta Fed GDPNow
4. `ny-fed` — New York Fed
5. `evds` — TCMB EVDS
6. `boj` — Bank of Japan
7. `boc` — Bank of Canada bond yields
8. `european-commission-surveys` — European Commission business and consumer surveys
9. `chicago-fed` — Chicago Fed data
10. `fed-board` — Federal Reserve Board
11. `imf` — IMF
12. `cleveland-fed` — Cleveland Fed data
13. `dallas-fed` — Dallas Fed data
14. `ifo` — ifo Institute
15. `ism` — Institute for Supply Management
16. `michigan-surveys` — University of Michigan Surveys of Consumers
17. `zew` — ZEW economic sentiment
18. `kalshi-data` — Kalshi market data
19. `conference-board` — The Conference Board
20. `polymarket-data` — Polymarket public market data
21. `sp-pmi` — S&P Global PMI

### 9. derivatives_positioning

1. `cftc` — CFTC COT
2. `occ` — Options Clearing Corporation
3. `cboe` — Cboe
4. `cme` — CME Group interest rates
5. `eurex` — Eurex fixed income derivatives
6. `bist` — Borsa Istanbul
7. `jpx-jquants` — JPX J-Quants
8. `sgx` — Singapore Exchange
9. `esma-firds` — ESMA FIRDS and rating registers
10. `bis` — BIS
11. `krx` — Korea Exchange data
12. `cboe-europe` — Cboe Europe equities
13. `dtcc` — DTCC public data and reference services
14. `finra` — FINRA
15. `ice-exchange` — ICE exchange derivatives
16. `lme` — London Metal Exchange
17. `fia` — Futures Industry Association
18. `isda` — ISDA research
19. `databento` — Databento
20. `massive` — Massive market data

### 10. banking_stability

1. `fdic` — FDIC BankFind
2. `ffiec` — FFIEC Central Data Repository
3. `eba` — European Banking Authority
4. `bddk` — BDDK
5. `fed-board` — Federal Reserve Board
6. `ecb` — ECB
7. `bis` — BIS
8. `ncua` — National Credit Union Administration
9. `cfpb` — Consumer Financial Protection Bureau
10. `bank-korea` — Bank of Korea ECOS
11. `chicago-fed` — Chicago Fed data
12. `ny-fed` — New York Fed
13. `apra` — Australian Prudential Regulation Authority
14. `bank-greece` — Bank of Greece
15. `finma` — FINMA
16. `osfi` — Canada OSFI
17. `pcaob` — Public Company Accounting Oversight Board
18. `fsb` — Financial Stability Board

### 11. ownership_insiders

1. `sec-edgar` — SEC EDGAR
2. `kap` — KAP
3. `opendart` — Korea FSS OpenDART
4. `edinet` — Japan FSA EDINET
5. `gleif` — GLEIF
6. `mkk-vap` — MKK VAP
7. `sedi-canada` — Canada SEDI
8. `amf-bdifs` — France AMF BDIF
9. `afm-registers` — Netherlands AFM registers
10. `inpi-rne` — France INPI RNE
11. `companies-house` — UK Companies House
12. `esma-firds` — ESMA FIRDS and rating registers
13. `german-company-register` — German Unternehmensregister
14. `hkexnews` — HKEXnews
15. `fca-registers` — FCA public registers
16. `ofac` — OFAC
17. `swiss-zefix` — Swiss Zefix
18. `taiwan-exchange` — Taiwan Stock Exchange
19. `open-ownership` — Open Ownership
20. `openfilings` — OpenFilings
21. `opencorporates` — OpenCorporates

### 12. factor_history

1. `fama-french` — Kenneth French Data Library
2. `open-asset-pricing` — Open Source Asset Pricing
3. `jkp-factors` — Global Factor Data (JKP)
4. `global-q` — Hou-Xue-Zhang q-factor library
5. `aqr-data` — AQR Data Library
6. `jst-macrohistory` — Jorda-Schularick-Taylor Macrohistory
7. `shiller` — Robert Shiller data
8. `damodaran` — Aswath Damodaran data
9. `nasdaq-data-link` — Nasdaq Data Link
10. `bloomberg-fixed-income` — Bloomberg fixed income data
11. `crsp` — CRSP
12. `ftse-russell` — FTSE Russell
13. `ice-fixed-income` — ICE fixed income data
14. `lseg-fixed-income` — LSEG fixed income
15. `msci` — MSCI index data
16. `norgate` — Norgate Data
17. `sp-dji` — S&P Dow Jones Indices

### 13. commodities_energy_agriculture

1. `eia` — EIA
2. `epias` — EPİAŞ
3. `usda` — USDA Quick Stats
4. `faostat` — FAOSTAT
5. `world-bank` — World Bank
6. `usgs` — USGS
7. `entso-e` — ENTSO-E
8. `entsog` — ENTSOG Transparency Platform
9. `gas-infrastructure-europe` — Gas Infrastructure Europe AGSI/ALSI
10. `lme` — London Metal Exchange
11. `usda-ams` — USDA Agricultural Marketing Service
12. `dallas-fed` — Dallas Fed data
13. `epdk` — EPDK
14. `tuik` — TÜİK
15. `usda-fas` — USDA Foreign Agricultural Service
16. `bist` — Borsa Istanbul
17. `cme` — CME Group interest rates
18. `eex` — European Energy Exchange
19. `ice-exchange` — ICE exchange derivatives
20. `jodi` — JODI oil and gas
21. `opec` — OPEC monthly oil market report
22. `lbma` — London Bullion Market Association
23. `world-gold-council` — World Gold Council
24. `iea` — IEA

### 14. policy_geopolitics

1. `resmi-gazete` — Resmi Gazete
2. `federal-register` — Federal Register
3. `eur-lex` — EUR-Lex
4. `ofac` — OFAC
5. `us-bis-export` — US Bureau of Industry and Security
6. `congress` — Congress.gov
7. `eu-sanctions` — EU sanctions map and lists
8. `uk-sanctions` — UK sanctions list
9. `sipri` — SIPRI military expenditure
10. `epdk` — EPDK
11. `eu-commission-press` — European Commission press corner
12. `openfda` — openFDA
13. `spk` — SPK
14. `usaspending` — USAspending
15. `white-house` — White House
16. `wto` — WTO
17. `global-trade-alert` — Global Trade Alert
18. `ucdp` — Uppsala Conflict Data Program
19. `un` — United Nations
20. `acled` — ACLED
21. `gdelt` — GDELT
22. `ap` — Associated Press
23. `reuters` — Reuters

### 15. trade_supply_networks

1. `un-comtrade` — UN Comtrade
2. `eurostat-comext` — Eurostat Comext
3. `usitc-dataweb` — USITC DataWeb
4. `hmrc-trade` — HMRC UK Trade Info
5. `oecd` — OECD
6. `ny-fed` — New York Fed
7. `portwatch` — IMF PortWatch
8. `unctadstat` — UNCTAD Data Hub
9. `census` — US Census
10. `eurostat` — Eurostat
11. `japan-customs` — Japan Customs trade statistics
12. `us-bis-export` — US Bureau of Industry and Security
13. `usda-fas` — USDA Foreign Agricultural Service
14. `faostat` — FAOSTAT
15. `un-cefact` — UN CEFACT
16. `baci` — CEPII BACI
17. `global-trade-alert` — Global Trade Alert
18. `wiod` — World Input-Output Database
19. `openfilings` — OpenFilings

### 16. real_estate

1. `evds` — TCMB EVDS
2. `fhfa` — Federal Housing Finance Agency
3. `eurostat` — Eurostat
4. `bis` — BIS
5. `ons` — UK Office for National Statistics
6. `land-registry` — HM Land Registry price paid data
7. `statistics-canada` — Statistics Canada WDS
8. `abs-statistics` — Australian Bureau of Statistics
9. `nareit` — Nareit research
10. `census` — US Census
11. `ginnie-mae` — Ginnie Mae
12. `hk-rvd` — Hong Kong Rating and Valuation Department
13. `singapore-ura` — Singapore Urban Redevelopment Authority
14. `fannie-mae` — Fannie Mae capital markets
15. `freddie-mac` — Freddie Mac capital markets
16. `jst-macrohistory` — Jorda-Schularick-Taylor Macrohistory
17. `european-datawarehouse` — European DataWarehouse
18. `redfin-data` — Redfin Data Center
19. `zillow-research` — Zillow Research data

### 17. public_procurement

1. `usaspending` — USAspending
2. `ted` — EU Tenders Electronic Daily
3. `ekap` — Türkiye EKAP
4. `uk-procurement` — UK Find a Tender and Contracts Finder
5. `sam-gov` — SAM.gov public opportunities
6. `canadabuys` — CanadaBuys
7. `austender` — AusTender
8. `world-bank` — World Bank

### 18. consumer_labor

1. `bls` — BLS
2. `tuik` — TÜİK
3. `ons` — UK Office for National Statistics
4. `statistics-canada` — Statistics Canada WDS
5. `abs-statistics` — Australian Bureau of Statistics
6. `ilostat` — ILOSTAT
7. `cfpb` — Consumer Financial Protection Bureau
8. `estat-japan` — Japan e-Stat
9. `ny-fed` — New York Fed
10. `eurofound` — Eurofound
11. `eurostat` — Eurostat
12. `kosis` — Korean Statistical Information Service
13. `ifo` — ifo Institute
14. `indeed-hiring-lab` — Indeed Hiring Lab
15. `ism` — Institute for Supply Management
16. `michigan-surveys` — University of Michigan Surveys of Consumers
17. `opportunity-insights` — Opportunity Insights Economic Tracker
18. `zew` — ZEW economic sentiment
19. `adp` — ADP National Employment Report
20. `conference-board` — The Conference Board
21. `sp-pmi` — S&P Global PMI

### 19. technology_science

1. `openalex` — OpenAlex
2. `crossref` — Crossref
3. `uspto` — USPTO
4. `wipo` — WIPO
5. `epo-ops` — European Patent Office Open Patent Services
6. `openaire` — OpenAIRE
7. `nih-reporter` — NIH RePORTER
8. `nsf-awards` — US National Science Foundation awards
9. `github-public` — GitHub
10. `pubmed` — PubMed
11. `github-archive` — GH Archive
12. `nber` — NBER research data
13. `semantic-scholar` — Semantic Scholar

### 20. health_biotech

1. `clinicaltrials` — ClinicalTrials.gov
2. `openfda` — openFDA
3. `ema` — European Medicines Agency
4. `ctis` — EU Clinical Trials Information System
5. `who-ictrp` — WHO ICTRP
6. `japan-pmda` — Japan PMDA
7. `health-canada` — Health Canada drug product database
8. `tga` — Australia Therapeutic Goods Administration
9. `cms` — CMS open data
10. `nih-reporter` — NIH RePORTER

### 21. crypto_onchain

1. `coinbase-market` — Coinbase public market data
2. `kraken-market` — Kraken market data
3. `btcturk-market` — BtcTurk market data
4. `mempool-space` — mempool.space
5. `etherscan` — Etherscan
6. `coin-metrics` — Coin Metrics
7. `coingecko` — CoinGecko API
8. `defillama` — DefiLlama
9. `binance-archives` — Binance public archives
10. `deribit-market` — Deribit market data
11. `google-blockchain` — Google Cloud blockchain analytics

### 22. climate_disasters

1. `noaa` — NOAA
2. `copernicus` — Copernicus
3. `nasa-earthdata` — NASA Earthdata
4. `european-environment-agency` — European Environment Agency
5. `usgs-earthquakes` — USGS earthquake catalog
6. `openfema` — OpenFEMA
7. `eumetsat` — EUMETSAT
8. `emdat` — EM-DAT disaster database
9. `eex` — European Energy Exchange
10. `nasa-firms` — NASA FIRMS
11. `global-carbon-project` — Global Carbon Project

### 23. physical_alternative

1. `us-bts` — US Bureau of Transportation Statistics
2. `nasa-earthdata` — NASA Earthdata
3. `copernicus` — Copernicus
4. `eurocontrol` — EUROCONTROL
5. `viirs-nightlights` — Earth Observation Group VIIRS night lights
6. `opensky-network` — OpenSky Network
7. `usace-waterborne` — US Army Corps of Engineers waterborne commerce
8. `nasa-firms` — NASA FIRMS
9. `openstreetmap` — OpenStreetMap
10. `open-meteo` — Open-Meteo

### 24. sentiment_prediction

1. `gdelt` — GDELT
2. `aaii-sentiment` — AAII Investor Sentiment Survey
3. `economic-policy-uncertainty` — Economic Policy Uncertainty index
4. `cboe` — Cboe
5. `google-trends` — Google Trends
6. `kalshi-data` — Kalshi market data
7. `polymarket-data` — Polymarket public market data
8. `manifold-research` — Manifold Markets research data
9. `acled` — ACLED

## New discovery candidates (96)

| ID | Families | Source | Geography | Priority/evidence | Discovery URL | Scope and caveat |
|---|---|---|---|---|---|---|
| inpi-rne | 1, 11 | France INPI RNE | FR | A/O | https://data.inpi.fr/content/editorial/Acces_API_Entreprises | Registry accounts and documents; registration and exact availability by entity. |
| german-company-register | 1, 11 | German Unternehmensregister | DE | A/H | https://www.unternehmensregister.de/ | Official publication portal; programmatic access and statement coverage pending. |
| amf-bdifs | 1, 11 | France AMF BDIF | FR | A/H | https://bdif.amf-france.org/ | Issuer notices and shareholding reports; exact formats pending. |
| swiss-zefix | 1, 11 | Swiss Zefix | CH | B/H | https://www.zefix.ch/ | Registry identity and legal notices; do not assume full accounts or ownership. |
| openfilings | 1, 11, 15 | OpenFilings | MULTI_COUNTRY | C/O | https://openfilings.org/ | Advertised normalized filings and suppliers; validate primary-source provenance, coverage and terms. |
| open-ownership | 1, 11 | Open Ownership | GLOBAL | B/H | https://www.openownership.org/ | Beneficial ownership standards and public registers; privacy, coverage and lineage. |
| asic-registers | 1 | ASIC registers | AU | B/H | https://asic.gov.au/online-services/search-asics-registers/ | Registry documents and extracts; fees and access rights. |
| nasdaq-data-link | 2, 12 | Nasdaq Data Link | MULTI_COUNTRY | C/O | https://www.nasdaq.com/products/data/data-link/api | Commercial datasets including Sharadar; each upstream and entitlement separate. |
| vienna-exchange | 2 | Vienna Stock Exchange | AT | B/H | https://www.wienerborse.at/en/ | Market and listing data; feed rights. |
| athens-exchange | 2 | Athens Exchange | GR | B/H | https://www.athexgroup.gr/en | Advanced-market scope candidate; local classifications vary. |
| taiwan-exchange | 2, 11 | Taiwan Stock Exchange | TW | B/H | https://www.twse.com.tw/en/ | Additional advanced Asian market; market classification differs. |
| cboe-europe | 2, 9 | Cboe Europe equities | EUROPE | B/H | https://www.cboe.com/europe/equities/ | Venue-specific coverage; use same Cboe adapter family. |
| edi-corporate-actions | 2 | Exchange Data International | GLOBAL | C/O | https://developer.exchange-data.com/api-documentation/world_corporate_actions/GetHistoricalCorporateActions | Licensed data; compare Nasdaq Data Link EDI origin, do not double count. |
| bank-israel | 3, 7, 4 | Bank of Israel | IL | B/O | https://www.boi.org.il/en/economic-roles/financial-markets/monetary-instruments/central-bank-bills-makam/ | Makam auctions observed; FX and liquidity series to verify separately. |
| greece-debt | 3 | Greece Ministry of Economy and Finance public debt | GR | B/O | https://minfin.gov.gr/en/fiscal-policy/public-debt/public-debt-data/ | Treasury bill yield and debt publications; exact datasets. |
| bank-greece | 3, 10 | Bank of Greece | GR | B/H | https://www.bankofgreece.gr/en/statistics | Financial and monetary statistics; verify individual bond and bank series. |
| korea-treasury | 3, 4 | Korea Ministry of Economy and Finance KTB | KR | B/H | https://ktb.moef.go.kr/eng/ | Government debt issuance/auction portal; exact interface pending. |
| bank-korea | 3, 4, 10 | Bank of Korea ECOS | KR | A/H | https://ecos.bok.or.kr/ | Statistical data portal; verify API and vintage/terms. |
| hk-bond-market | 3 | Hong Kong Government Bond Programme | HK | B/H | https://www.hkgb.gov.hk/ | Issuer terms and tenders; distinct from HKMA aggregates. |
| efama | 4, 6 | EFAMA fund statistics | GLOBAL | A/O | https://www.efama.org/newsroom/news/global-investment-fund-flows-show-moderate-recovery-q2-2026 | Worldwide quarterly fund flows; country aggregates, publication lag. |
| epfr | 4, 6 | EPFR | GLOBAL | C/H | https://epfr.com/ | Commercial fund flow research; overlap and panel coverage. |
| fsb | 4, 10 | Financial Stability Board | GLOBAL | B/H | https://www.fsb.org/ | Nonbank financial intermediation reports; underlying national data. |
| cls | 4, 7 | CLS Group market data | GLOBAL | B/O | https://www.cls-group.com/products/data/clsmarketdata/ | Monthly FX volume and commercial executed datasets; turnover is not directional net flows. |
| statistics-canada | 5, 18, 16 | Statistics Canada WDS | CA | A/O | https://www.statcan.gc.ca/en/developers/wds | JSON and SDMX access; revisions and exact vintage availability. |
| abs-statistics | 5, 18, 16 | Australian Bureau of Statistics | AU | A/O | https://www.abs.gov.au/statistics/application-programming-interfaces-apis/data-api-user-guide | SDMX REST API beta; rate/capability and release checks. |
| ons | 5, 18, 16 | UK Office for National Statistics | GB | A/O | https://www.ons.gov.uk/economy/economicoutputandproductivity/output/methodologies/coronavirusandthelatestindicatorsfortheukeconomyandsocietymethodology | Real-time indicators observed; ONS API scope and third-party terms separate. |
| estat-japan | 5, 18 | Japan e-Stat | JP | A/H | https://www.e-stat.go.jp/en | Official statistical portal/API candidate; exact datasets. |
| kosis | 5, 18 | Korean Statistical Information Service | KR | B/H | https://kosis.kr/eng/ | National statistics; API and terms verification. |
| destatis | 5 | Destatis GENESIS | DE | A/H | https://www-genesis.destatis.de/ | Official statistical database; exact API and release time. |
| insee | 5 | INSEE | FR | A/H | https://www.insee.fr/en/accueil | National statistical datasets and API portal candidate. |
| wisdomtree | 6 | WisdomTree fund holdings | US | A/O | https://www.wisdomtree.com/us/products/fund-holdings | Fund data and download; product-specific dates and rights. |
| schwab-am | 6 | Schwab Asset Management | US | B/H | https://www.schwabassetmanagement.com/ | Issuer fund holdings and disclosures; exact exports. |
| fidelity-funds | 6 | Fidelity fund research | US | B/H | https://www.fidelity.com/ | Fund documents and disclosures; plan/share-class distinctions. |
| global-x | 6 | Global X ETFs | US | B/H | https://www.globalxetfs.com/ | Issuer fund pages; don't infer third-party scraper permission. |
| dimensional-funds | 6 | Dimensional Fund Advisors | MULTI_COUNTRY | B/H | https://www.dimensional.com/ | Fund exposures and disclosures; country/share class. |
| investment-association | 6, 4 | UK Investment Association | GB | B/O | https://www.theia.org/Data | UK fund flow statistics; commercial FundAnalyser rights separate. |
| sprott-funds | 6 | Sprott funds | MULTI_COUNTRY | B/H | https://sprott.com/ | Physical commodity and resource investment vehicles; verify share class. |
| riksbank | 7, 3 | Sveriges Riksbank rates API | SE | A/O | https://www.riksbank.se/en-gb/statistics/interest-rates-and-exchange-rates/retrieving-interest-rates-and-exchange-rates-via-api/faq--the-api-for-interest-rates-and-exchange-rates/ | Official documented rates API; publisher describes no-charge reuse, still record per-operation rights. |
| oanda-market-data | 7 | OANDA market data | MULTI_COUNTRY | C/H | https://developer.oanda.com/ | Venue/broker quotes and history; not executable for all users. |
| ifo | 8, 18 | ifo Institute | DE | B/H | https://www.ifo.de/en | Business climate survey; terms and vintage. |
| zew | 8, 18 | ZEW economic sentiment | DE | B/H | https://www.zew.de/en | Financial market survey; precise data access pending. |
| european-commission-surveys | 8 | European Commission business and consumer surveys | EU | A/H | https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys_en | Economic sentiment surveys; historical vintages and seasonal adjustment. |
| fia | 9 | Futures Industry Association | GLOBAL | B/O | https://www.fia.org/fia/etd-tracker | Global volume/open interest by venue; shared exchange origin. |
| ice-exchange | 9 | ICE exchange derivatives | MULTI_COUNTRY | B/H | https://www.ice.com/market-data | Exchange contract/market datasets distinct from ICE evaluated fixed income; common provider family. |
| isda | 9 | ISDA research | GLOBAL | B/H | https://www.isda.org/ | Derivatives market research and survey data; terms. |
| cfpb | 10, 18 | Consumer Financial Protection Bureau | US | A/O | https://www.consumerfinance.gov/data-research/consumer-credit-trends/ | Aggregated consumer credit trends; no individual profiling. |
| ncua | 10 | National Credit Union Administration | US | A/O | https://ncua.gov/analysis/credit-union-corporate-call-report-data | Quarterly credit union call reports; cohort and accounting changes. |
| finma | 10 | FINMA | CH | B/H | https://www.finma.ch/en/ | Supervisory publications and financial sector statistics; exact data. |
| pcaob | 10 | Public Company Accounting Oversight Board | US | B/H | https://pcaobus.org/ | Audit inspections and auditor identity; not an automatic quality verdict. |
| sedi-canada | 11 | Canada SEDI | CA | A/H | https://www.sedi.ca/ | Official insider reports; access and terms. |
| afm-registers | 11 | Netherlands AFM registers | NL | B/H | https://www.afm.nl/en/sector/registers | Public major holdings/short positions and director dealings; reporting thresholds. |
| fca-registers | 11 | FCA public registers | GB | B/H | https://www.fca.org.uk/markets/short-selling | Disclosed short positions; not entire market, exact thresholds. |
| open-asset-pricing | 12 | Open Source Asset Pricing | US | A/O | https://www.openassetpricing.com/ | Academic cross-sectional factors; reconstructed signals and upstream restrictions. |
| global-q | 12 | Hou-Xue-Zhang q-factor library | US | B/H | https://global-q.org/ | Factor portfolios and q-factor returns; exact releases and terms. |
| damodaran | 12 | Aswath Damodaran data | MULTI_COUNTRY | B/H | https://pages.stern.nyu.edu/~adamodar/New_Home_Page/data.html | Valuation inputs and risk premiums; modeled estimates vs observations. |
| usda-ams | 13 | USDA Agricultural Marketing Service | US | A/H | https://www.ams.usda.gov/market-news | Agricultural physical-market reports; exact API and units. |
| gas-infrastructure-europe | 13 | Gas Infrastructure Europe AGSI/ALSI | EUROPE | A/H | https://agsi.gie.eu/ | Gas storage and LNG terminal data; key and terms. |
| entsog | 13 | ENTSOG Transparency Platform | EUROPE | A/H | https://transparency.entsog.eu/ | Cross-border gas capacity/flow; meter and unit semantics. |
| sipri | 14 | SIPRI military expenditure | GLOBAL | B/O | https://www.sipri.org/databases/milex | Military spending series from open sources; revisions and estimates. |
| ucdp | 14 | Uppsala Conflict Data Program | GLOBAL | B/H | https://ucdp.uu.se/ | Conflict events and definitions; no tactical/operational targeting. |
| global-trade-alert | 14, 15 | Global Trade Alert | GLOBAL | B/H | https://globaltradealert.org/ | Policy intervention database; methodology and access. |
| eu-commission-press | 14 | European Commission press corner | EU | B/H | https://ec.europa.eu/commission/presscorner/home/en | Official announcements, not legal effective date. |
| usitc-dataweb | 15 | USITC DataWeb | US | A/O | https://www.usitc.gov/applications/dataweb/api/dataweb_query_api.html | API account; US Census underlying trade origin, not independent confirmation. |
| hmrc-trade | 15 | HMRC UK Trade Info | GB | A/O | https://www.uktradeinfo.com/api-documentation | REST JSON trade statistics; classifications and disclosure limits. |
| japan-customs | 15 | Japan Customs trade statistics | JP | B/H | https://www.customs.go.jp/toukei/info/index_e.htm | Official trade tables; reporting and HS revision. |
| un-cefact | 15 | UN CEFACT | GLOBAL | B/H | https://unece.org/trade/uncefact | Trade code lists and interoperability, not actual shipments. |
| singapore-ura | 16 | Singapore Urban Redevelopment Authority | SG | B/H | https://www.ura.gov.sg/ | Property transaction/market statistics; API eligibility. |
| hk-rvd | 16 | Hong Kong Rating and Valuation Department | HK | B/H | https://www.rvd.gov.hk/en/ | Property market statistics; exact tables. |
| redfin-data | 16 | Redfin Data Center | US | C/H | https://www.redfin.com/news/data-center/ | Market aggregates and vendor models; terms. |
| uk-procurement | 17 | UK Find a Tender and Contracts Finder | GB | A/O | https://www.gov.uk/government/publications/open-contracting | OCDS JSON APIs; distinct notice/award stages. |
| canadabuys | 17 | CanadaBuys | CA | B/H | https://canadabuys.canada.ca/en | Tender and award discovery; exact bulk datasets. |
| austender | 17 | AusTender | AU | B/H | https://www.tenders.gov.au/ | Contract notices; access and OCDS scope pending. |
| opportunity-insights | 18 | Opportunity Insights Economic Tracker | US | B/H | https://tracktherecovery.org/ | High-frequency economic tracker; verify maintenance and third-party terms. |
| eurofound | 18 | Eurofound | EU | B/H | https://www.eurofound.europa.eu/ | Labor/working conditions surveys; aggregated data and sampling. |
| openaire | 19 | OpenAIRE | GLOBAL | B/O | https://api.openaire.eu/ | Research metadata APIs; publication rights distinct. |
| nsf-awards | 19 | US National Science Foundation awards | US | B/H | https://www.nsf.gov/awardsearch/ | Grant records and API discovery; funding not product success. |
| semantic-scholar | 19 | Semantic Scholar | GLOBAL | C/H | https://www.semanticscholar.org/product/api | Publication graph; API keys, rights and citation lag. |
| epo-ops | 19 | European Patent Office Open Patent Services | MULTI_COUNTRY | B/H | https://www.epo.org/en/searching-for-patents/data/web-services/ops | Patent metadata and family data; registration, quotas, coverage. |
| japan-pmda | 20 | Japan PMDA | JP | B/H | https://www.pmda.go.jp/english/ | Approval and safety reports; exact machine access. |
| who-ictrp | 20 | WHO ICTRP | GLOBAL | B/H | https://www.who.int/clinical-trials-registry-platform | Aggregated registry search; duplicate trial roots. |
| health-canada | 20 | Health Canada drug product database | CA | B/H | https://health-products.canada.ca/dpd-bdpp/index-eng.jsp | Drug products/authorization discovery; historical status and rights. |
| tga | 20 | Australia Therapeutic Goods Administration | AU | B/H | https://www.tga.gov.au/ | ARTG and safety notices; no efficacy inference. |
| mempool-space | 21 | mempool.space | GLOBAL | B/H | https://mempool.space/docs/api | Bitcoin chain/mempool data; self-hosting option; no personal profiling. |
| etherscan | 21 | Etherscan | GLOBAL | B/H | https://docs.etherscan.io/ | Blockchain explorer API; key and quotas; addresses not identified persons by default. |
| google-blockchain | 21 | Google Cloud blockchain analytics | GLOBAL | C/H | https://cloud.google.com/blockchain-analytics/docs | Public dataset query cost and service rights; chain coverage. |
| deribit-market | 21 | Deribit market data | GLOBAL | C/H | https://docs.deribit.com/ | Read-only derivatives data; no account/order integration. |
| openfema | 22 | OpenFEMA | US | B/H | https://www.fema.gov/about/openfema | Disaster declarations and assistance; reported losses vs actual costs. |
| eumetsat | 22 | EUMETSAT | EUROPE | C/H | https://www.eumetsat.int/ | Meteorological satellite data; storage/processing cost. |
| global-carbon-project | 22 | Global Carbon Project | GLOBAL | C/H | https://globalcarbonproject.org/ | Carbon budget estimates; revisions and model assumptions. |
| us-bts | 23 | US Bureau of Transportation Statistics | US | B/H | https://www.bts.gov/ | Freight and passenger transportation indicators; official series. |
| eurocontrol | 23 | EUROCONTROL | EUROPE | B/H | https://www.eurocontrol.int/ | Air traffic trends; exact data portal and access terms. |
| usace-waterborne | 23 | US Army Corps of Engineers waterborne commerce | US | B/H | https://www.iwr.usace.army.mil/ | Aggregated waterways freight statistics; exact data files. |
| open-meteo | 23 | Open-Meteo | GLOBAL | C/H | https://open-meteo.com/ | Weather data/model aggregation; underlying rights and free/commercial distinction. |
| aaii-sentiment | 24 | AAII Investor Sentiment Survey | US | B/H | https://www.aaii.com/sentimentsurvey | Weekly investor survey, sample and rights. |
| economic-policy-uncertainty | 24 | Economic Policy Uncertainty index | MULTI_COUNTRY | B/H | https://www.policyuncertainty.com/ | News-based uncertainty index; methodology and underlying publications. |
| manifold-research | 24 | Manifold Markets research data | GLOBAL | C/H | https://manifold.markets/ | Play-money forecasts; self-selection and calibration limitations. |

## Existing record enrichments and aliases

| Existing ID | Dataset/discovery | Link | Note |
|---|---|---|---|
| boe | London FX Joint Standing Committee survey | https://www.bankofengland.co.uk/markets/london-foreign-exchange-joint-standing-committee/results-of-the-semi-annual-fx-turnover-survey-april-2026 | Distinct dataset alias under existing BoE root; semiannual turnover not forward prices. |
| cleveland-fed | Cleveland Fed inflation nowcast dataset | https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting | Dataset alias of existing Cleveland Fed; merge into root instead of counting. |
| ice-exchange | ICE commodity market reports | https://www.ice.com/ | Dataset alias for ICE exchange; merge into common entry. |
| world-bank | World Bank procurement notices | https://projects.worldbank.org/en/projects-operations/procurement | Dataset alias for World Bank; distinct project procurement scope. |
| noaa | NOAA Storm Events Database | https://www.ncei.noaa.gov/stormevents/ | Dataset alias under NOAA; merge rather than duplicate. |
| bis | family enrichment | https://data.bis.org/topics/FX | FX turnover and OTC FX derivatives; source-level discovery only. |
| ny-fed | family enrichment | https://www.newyorkfed.org/fxc/fx-volume-survey | Semiannual North American FX turnover by instrument/currency; not actual hedge quotes. |
| ecb | family enrichment | https://www.ecb.europa.eu/stats/ecb_surveys/html/index.en.html | SPF, bank lending and household expectation surveys; supervisory statistics separately. |
| boj | family enrichment | https://www.boj.or.jp/en/statistics/tk/index.htm | Tankan business survey candidate; release vintage. |
| boc | family enrichment | https://www.bankofcanada.ca/publications/bos/ | Business Outlook Survey candidate. |
| jpx-jquants | family enrichment | https://www.jpx.co.jp/english/markets/derivatives/index.html | Derivative contract data; plan entitlements. |
| sgx | family enrichment | https://www.sgx.com/research-education/derivatives | Public historical derivatives page explicitly personal/noncommercial; no inferred production rights. |
| eurostat | family enrichment | https://ec.europa.eu/eurostat/web/housing-price-statistics | House prices, sales and rents, official employment and social datasets. |
| faostat | family enrichment | https://www.fao.org/worldfoodsituation/foodpricesindex | FAO food price index discovery; common FAO origin. |
| openfda | family enrichment | https://open.fda.gov/apis/drug/ | FDA drug datasets; actual authorization and drug labeling distinct. |
| world-bank | family enrichment | https://projects.worldbank.org/en/projects-operations/procurement | Procurement records; project/award identity. |
| nasa-earthdata | family enrichment | https://www.earthdata.nasa.gov/ | Remote sensing datasets and climate hazard proxies, separate exact bindings. |
| cboe | family enrichment | https://www.cboe.com/us/options/market_statistics/ | Options-implied sentiment proxy, not direct sentiment. |
| gdelt | family enrichment | https://www.gdeltproject.org/ | News-derived sentiment metadata; not objective probability. |
| sec-edgar | family enrichment | https://www.sec.gov/data-research/sec-markets-data | Ownership and insider forms, original publication lag. |

## Integration and verification

SRC-004 applies: independent fetch-only connectors; no DB, persistent cache or analytics in the connector. SourceOps owns discovery/rights-aware scheduling, EconData owns canonical validation, storage owns persistence. Reuse common protocol and existing ACQ groups. No changes to implementation cards, pinned roadmap or gates. Source-level tags do not assert same-dataset coverage. Candidate exact endpoint, entitlement, license, cost, quotas, source lineage and PIT behavior need review before activation. Public data does not imply model or redistribution rights.

Author checks: 253 + 96 = 349 unique catalog records; 23 new O and 73 H; 19 existing/newly added root records enriched; all 24 family counts strictly increased; consecutive per-family ranks, facet membership, denied-by-default activation and FRED restriction checked. No live endpoints, independent review, pricing test or runtime verification. The ordering remains provisional.
