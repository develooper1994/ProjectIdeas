# Source rights and acquisition roadmap — 2026-12-08

Status: primary-document screening only. No live collection, storage permission, commercial distribution or AI use is approved by this document. D00/P0-D and P0-03 must record the exact terms, rights and source-specific fixture license before activation.

## Critical finding: FRED/ALFRED is not an unrestricted archive

The [FRED Services terms](https://fred.stlouisfed.org/legal/terms/) include ALFRED and additional API/MCP-specific restrictions. The API terms prohibit using its content in connection with storage/caching/archiving or incorporating it into a database, and prohibit use connected to AI/software development/training. The general terms also restrict AI-related development/training; underlying series can have additional third-party rights. Personal use guidance does not override these explicit restrictions. See the [2024 terms update](https://fred.stlouisfed.org/news/2024/06/weve-updated-our-terms-of-use-action-requested). Do not work around these conditions by alternate endpoints, scraping, manual extraction or a third-party wrapper.

**Decision SRC-001:** FRED/ALFRED is reference-only for the documented vintage concept; disabled for InvestmentOS collection, storage, model input, training and redistribution by default. No implementation adapter activated or test dataset sourced from FRED without specific written permission/qualified review of the intended uses. Use synthetic vintage fixtures and original publishers instead, with independently verified rights. This supersedes FRED-first archival assumptions in MasterPlan, Vision, Core, ecosystem research and early cards. Vintage gaps are explicit; no fabricated historical release history.

## Prioritized candidate source matrix

| Priority / source | Verified API/documentation capability | Expected research family / test | Remaining approval |
|---|---|---|---|
| A1 [BLS developer API](https://www.bls.gov/developers/) | Public version 1, registered version 2; time series | CPI/employment; preserve period code, value, footnotes and release timestamp; synthetic revisions first | Current data reuse, archive/AI/model rights, exact series/date history and limits |
| A1 [BEA API](https://apps.bea.gov/API/docs/index.htm) | Dataset API and user guide | GDP, income, industry accounts; table and line IDs, unit multiplier, release vintage | Same checks; key/limits; confirm historical vintages rather than assume |
| A1 [Treasury Fiscal Data API](https://fiscaldata.treasury.gov/api-documentation/) | Dataset-specific fields and dictionaries | Debt, fiscal flows; dataset record date, amount/unit, paging and release eligibility | Terms, exact fiscal datasets and stock/flow distinction |
| A1 [SEC EDGAR](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) / [reuse FAQ](https://www.sec.gov/about/webmaster-frequently-asked-questions) / [access](https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data) | Public submissions and XBRL; SEC FAQ allows reuse of government-created content and public filings; fair-access ceiling currently 10 requests/sec aggregate | Accession, acceptance timestamp, filing amendment, taxonomy and units; conservative global limiter <=2 requests/s default, honor current guidance | Check dataset/third-party material and intended retention/model use; no assumption all embedded third-party content is reusable |
| A2 [CFTC COT](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm), [PRE](https://publicreporting.cftc.gov/stories/s/r4w3-av2u) | Weekly/historical reports and API | Position categories, report date vs publication, contracts/units; not daily dealer positions | Dataset rights and rate limits; classification limitations |
| B [ECB SDMX](https://data.ecb.europa.eu/help/api/overview) | SDMX 2.1 statistical data/metadata | European macro/rates; dimension keys and units, revision history | Dataset-specific rights and timing |
| B [BIS SDMX](https://data.bis.org/help/tools) | Statistical data and metadata API | International banking, credit, FX/liquidity; coverage and revisions | Rights by series and release vintage |
| BLOCKED [FRED/ALFRED](https://fred.stlouisfed.org/legal/terms/) | Vintage API concept exists | Method reference only; synthetic tests | Explicit permission for exact intended uses or keep disabled |
| C US equities/ETF/FX/crypto/options/commodities | No universal free market-data entitlement confirmed | OHLCV, actions, universe history, option quote snapshot, settlement calendar | Candidate-by-candidate first-party/exchange/vendor terms, retention/AI/export rights, survivorship and coverage. Synthetic fixture fallback. |
| C Global/alternative sources | Existing Vision candidates UN Comtrade, IMF, World Bank, EIA, OECD, NASA/Copernicus, KAP/TEFAS/TCMB, social/news | Trade, supply networks, energy, satellite, emerging markets | Each requires current source-specific investigation; no blanket approval. |

## Rights contract

RightsPolicy per source/dataset/version/purpose: collection, transient processing, raw retention, normalized retention, cache, derived calculation, model inference input, model development/training, publication, commercial redistribution, cross-border transfer, third-party processors; each is ALLOW/DENY/UNKNOWN with proof and expiration. Effective rights is the intersection of all applicable source, dataset, contract and user restrictions. UNKNOWN treated as DENY for that operation. A denied archive cannot be stored in temporary staging or backup; transient permission does not imply retention permission. Source licensing and software licensing separate. Derived artifacts carry upstream rights and revocation lineage. Rights check before fetch, parse, persistence, retrieval, model call and export. Record terms version URL/hash/date and decision rationale only if permitted; refresh terms on schedule, freeze affected capability when changed/unknown. Revocation invalidates downstream access; legal deletion overrides immutable storage where required.

Acceptance: denied FRED retention fixture yields RIGHTS_DENIED before any network request or staging write; missing training permission prevents model calls/training; SEC fixture limiter shared across processes; root publisher and syndicated copy not independent corroboration; no synthetic fixture derived from prohibited source. Every approved source has offline synthetic or expressly licensed test records and approved usage scope.

## Remaining research work

P0-03 freezes source registry and first lawful source paths; P1-06 implements only approved adapters. Source discovery keeps searching original publishers and open datasets, not circumventing terms. Geographic and alternative data research under P3-05; commercial/distribution under EXT-D. Unavailable historical vintages become coverage gaps or prospective collection, not inferred past snapshots. No paid subscription or legal representation is assumed.

## SRC-002 scope correction

[Free-first acquisition and scoped activation](06-free-first-source-activation.md) refines the approval process above. Documentary screening and synthetic/offline design do not depend on live-source approval; ordinary clearly permitted operation approval uses documented current terms and accountable review; ambiguous/restricted operations remain disabled pending clarification. SRC-001 stays in force. D0-C design is closed, source activation conditional and nonblocking.
