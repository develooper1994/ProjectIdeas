# Storage architecture — local to distributed

Status: proposed contract. SQLite is the control plane, not the large research warehouse.

## Placement and authority
| Plane | Default | Scale-out candidate | Authority |
|---|---|---|---|
| Transactional metadata, job/rights/catalog, audit | SQLite WAL, single writer | PostgreSQL | Transactional store |
| Private ledger | Separate encrypted SQLite, append journal | Dedicated PostgreSQL schema/database | Ledger only |
| Bulk observations, revisions, entity graph, features | Parquet/ZSTD + DuckDB | Iceberg tables on S3-compatible object store, distributed compute as required | Published dataset snapshot |
| Raw documents, images, captures | Local content-addressed files | S3-compatible storage | SHA-256 original bytes + rights metadata |
| Low-latency market queries | DuckDB initially | ClickHouse projection | Rebuildable projection, never canonical ledger |
| Search, vectors, graph indexes | Local lexical index/edge traversal | Specialized index if justified | Rebuildable projection |

SQLite WAL requires same-host access and has one writer at a time. Do not open it over NFS. DuckDB can prune Parquet reads by columns and filters. Iceberg supplies snapshot/manifest and partition evolution concepts. ClickHouse merge deduplication may be eventual; never rely on it for transactional uniqueness. See [research](../research/01-ecosystem.md).

## Ports
All paths and SQL are adapter-private; no SQL or database row types cross a product boundary.
- MetadataStore: transaction(command,idempotency_key), get(id), compare_and_set(id,expected_version,value), list(cursor,limit).
- LedgerStore: append_balanced(entry,expected_book_sequence), entries(book,range), checkpoint(book). No update/delete of posted entries; corrections by reversal.
- BlobStore: put(stream,rights_id), open(hash,capability), verify(hash). Digest of original bytes; store compressed bytes separately; reject invalid digest.
- DatasetCatalog: stage(manifest), publish(expected_parent,manifest_id), pin(snapshot_id), unpin, list. Publish is atomic CAS; readers pin one manifest; no mixed generation scans.
- ObservationStore: append_batch(batch,request_id), query(QuerySpec,snapshot_id). Stable sort; preserve revisions; explicit unknown/stale/conflict. No in-place rewrite of history.
- SearchProjection: build(snapshot), search(query,scope), status. If stale, expose index snapshot, do not silently substitute fresh claims.

## File and manifest contract
Raw objects: objects/sha256/<first-two-hex>/<remaining-hex>. Dataset files: datasets/<family>/schema=<major>/year=<YYYY>/month=<MM>/<sha256>.parquet. Date partitions are UTC economic valid date for observations; coarse series grouping/sort by series_id, valid_at, available_at, received_at, revision_id. Never partition by ticker. Late revisions append files, not overwrite. Proposed 128–512 MiB target compressed file size subject to workload; small daily batches initially allowed; compaction writes new files and new manifest. Manifest fields: schema version, dataset ID, parent, file hashes, row counts, min/max time, generation, source/rights versions, creation timestamp, partition spec, logical content digest, producer version. Persist immutable manifest before catalog transaction. Stage -> hash/validate -> durable atomic rename or confirmed object upload -> CAS publish + outbox -> acknowledge; crash before publish leaves unreachable objects; GC only after grace period and no references/pins, rights and retention checks. A storage crash cannot promote partial dataset. SQLite busy errors bounded retry, then explicit BUSY.

## Scale gates (proposed, not measured)
Reference workloads on 4-core/8 GiB SSD: 1m/100m/1b synthetic observation rows with real distributions (series cardinality, vintages, sparse/frequent updates), 1/4/16 concurrent readers, ingestion and compaction running. Record compressed bytes/row, p50/p95/p99 latency, throughput, peak RSS, CPU, disk temp, queue age, recovery and cost. Initial acceptance for 100m rows: bounded date/series lookup p95 <=2s, one-year 50-series aggregate <=10s, peak RSS <=6 GiB including worker processes under reference load; 1b test is exploratory, not a guarantee. Metadata 10 writes/s + 10 readers p95 <=100ms, no lost/duplicated records. Reopen on 3 representative measured runs missing target after profiling/partition tuning or when multi-host writes required. No arbitrary migration just because disk reaches a size.

## Migration protocol
1. Freeze canonical contract, source snapshot and hashes. Build destination in isolation; do not modify source.
2. Import immutable datasets/ledger with original IDs and availability metadata; capture delta from outbox with monotonic sequence; verify totals by book/currency and canonical logical hashes.
3. Replay deterministic PIT, ledger, quality/rights and recovery suites against both adapters. Compare canonical results (not byte-for-byte Parquet compression).
4. Shadow reads then bounded cutover: pause writers, apply remaining delta, verify watermark, switch config atomically, resume. Keep prior engine read-only; rollback only before new writes or by replaying verified reverse deltas. Never split-brain or naive dual-write.
5. Log migration event and cost; preserve pinned historical snapshots, legal deletion constraints, and restore procedure. If mismatch, stop and retain source.

Backup uses SQLite online backup/checkpoint plus pinned manifest and object hashes; restore to staging and validate before serving. Initial RPO 24h and RTO 4h for single-user backup, zero tolerated logical loss within a committed local transaction (not hardware disaster). Private backup encrypted; separate restore keys. Disk-full rejects new publication; existing snapshots remain readable. Retention and legal deletion override indefinite raw storage where required; retain lawful tombstone/digest only.

## Dependency rules
No engine-specific SDK leaks beyond adapters. Do not install PostgreSQL/ClickHouse/Iceberg until scale-out card activation. Storage migration cards are mandatory designs, PARKED implementations. The initial product must boot offline with SQLite and Parquet only.

## STOR-001 backend-neutral contract

[STOR-001](../specifications/18-storage-abstraction-and-conformance.md) is the owner-approved refinement. SQLite is the reference transactional adapter, not a permanent domain dependency. Capability-specific Rust ports, typed atomic commands, backend-private native SQL/optional ORM, conformance suite and explicit migration/activation checks are mandatory. Initial local profile and existing SQLite schema evidence retained; no other backend supported until validated. No general-purpose ORM project.
