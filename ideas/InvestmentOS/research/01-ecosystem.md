# Research ledger — ecosystem and architecture (2026-12-08)

Status: primary-document reconnaissance, not installation, license approval or benchmark. Each observation below links to the source consulted by web search on this date. Candidate status only.

| ID | Primary source | Observed pattern | Reuse decision / required experiment |
|---|---|---|---|
| E01 | [SQLite WAL](https://www.sqlite.org/wal.html) | Same-host WAL, concurrent readers, serialized writing | Control-plane only; run writer/backup stress. |
| E02 | [DuckDB Parquet](https://duckdb.org/docs/stable/data/parquet/overview) | Projection/filter pushdown | Bulk local store; benchmark bounded scans and compaction. |
| E03 | [Iceberg specification](https://iceberg.apache.org/spec/) | Snapshot manifests and schema/partition evolution | Study scale-out; compare snapshot consistency and migration. |
| E04 | [PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) | Isolation/retry semantics for concurrent writes | Transactional scale-out candidate; parity + retry tests. |
| E05 | [ClickHouse deduplication example](https://clickhouse.com/blog/building-a-medallion-architecture-for-bluesky-json-data-with-clickhouse) | Background merge deduplication | Serving projection only; prove deterministic query and rebuild. |
| E06 | [OpenBB providers](https://docs.openbb.co/odp/python/extensions/providers) | Independent provider extension pattern | Adapter-only candidate; freeze version and verify per-source rights. No OpenBB-specific types in core. |
| E07 | [FRED real-time periods](https://fred.stlouisfed.org/docs/api/fred/realtime_period.html), [vintage dates](https://fred.stlouisfed.org/docs/api/fred/series_vintagedates.html) | Historical revision dates | Vintage concept only; use synthetic fixture and original publishers. FRED/ALFRED collection and retention disabled by SRC-001; see [source rights](02-source-rights.md). |
| E08 | [SEC EDGAR data API](https://www.sec.gov/search-filings/edgar-application-programming-interfaces), [fair access](https://www.sec.gov/about/developer-resources) | Public filing submissions/XBRL and access rules | First filing connector; accession, acceptance time, period, units/context; obey current limits. |
| E09 | [OpenLineage object model](https://openlineage.io/docs/spec/object-model/) | Dataset/job/run lineage | Map export to schema; optional interoperability, no dependency at runtime. |
| E10 | [Temporal durable execution](https://docs.temporal.io/durable-execution) | Durable workflow recovery | Adopt lifecycle pattern; use local leases/outbox first. |
| E11 | [LEAN reality modeling](https://www.quantconnect.com/docs/v2/writing-algorithms/reality-modeling/key-concepts) | Pluggable brokerage, fills, costs and capacity assumptions | Reference comparison; no engine adoption without fixture parity. |
| E12 | [Qlib documentation index](https://github.com/microsoft/qlib/blob/main/docs/index.rst) | Workflow and PIT database documentation | Candidate Python challenger; inspect implementation, no claim of leakage-free results. |
| E13 | [TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) | Ordered folds and gap | Add explicit label purge/embargo for overlapping labels; verify split manifest. |
| E14 | [Beancount core](https://github.com/beancount/beancount/blob/master/beancount/core/docs.md) | Double-entry model/inventory | Independent ledger reference fixtures. |
| E15 | [OWASP prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html), [agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) | Indirect injection risk and layered controls | Capability isolation, structured validation, sandbox, multilingual injection fixtures. |
| E16 | [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/) | Logs, traces, metrics | Optional exporter; mandatory local redacted instrumentation. |

## Unverified candidates and follow-up research
Vision/MasterPlan list QuantLib, vectorbt, Riskfolio-Lib, FinanceToolkit, RD-Agent, TradingAgents, Dexter, BeforeIT.jl, ABM/SFC/CGE, alternative satellite/trade datasets and charts. These are research queue entries, not verified dependencies. For each: exact primary URL, release/commit, license SPDX + separate data rights, maintenance indicators, 3 golden fixtures, offline installation, resource usage, security surface, build/integrate/reject decision, owner, linked card. Record negative outcomes. Data rights must be reviewed per dataset, not inferred from open source licenses. No paywall or access-control bypass.

Research record template: question; search date; sources and versions; observations; uncertainties; alternatives; experiment, expected result and stop condition; decision; evidence location; affected cards. No claim that an external service, library, or dataset is production-ready without executing the pilot. No numerical performance claims are verified here.
