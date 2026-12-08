# P1 — metadata layout and storage port handoff

Status: proposed design; not executable SQL or Rust application code. Read S01, H01–H10, DEP-002 and contracts/v1/p1.schema.json. No SQL or storage choice may be delegated to a coding model after design freeze.

## Physical schema contract
All metadata tables STRICT, UUID/hash/UTC/decimal fields TEXT, counters INTEGER >=0, booleans INTEGER CHECK 0/1. JSON TEXT validated by application schema before write and CHECK json_valid where available. Primary keys NOT NULL; foreign_keys enabled per connection; deletes RESTRICT unless explicitly stated. Append-only records have update/delete-denial triggers; projections mutable only inside storage transaction. For v1 timestamps canonical fixed-width UTC micros compare lexically. Indexes below are mandatory; all table migrations versioned and checksum-pinned.

| Table | Columns (PK first; nullable marked ?) | Constraints/indexes |
|---|---|---|
| schema_migration | version INTEGER, checksum TEXT, applied_at TEXT | PK version; immutable |
| source | id TEXT, root_origin_id TEXT, active_version INTEGER, status TEXT | PK id; status candidate/approved/disabled/degraded/quarantined |
| source_version | source_id TEXT, version INTEGER, descriptor_json TEXT, descriptor_hash TEXT, effective_at TEXT | PK(source_id,version), FK source; immutable |
| rights_version | id TEXT, source_id TEXT, dataset_key TEXT, version INTEGER, terms_url TEXT, terms_hash TEXT, checked_at TEXT, expires_at TEXT, policy_json TEXT | PK id; UNIQUE(source_id,dataset_key,version); immutable |
| rights_state | source_id TEXT, dataset_key TEXT, rights_id TEXT, status TEXT, generation INTEGER | PK(source_id,dataset_key); FK rights_version; active/revoked/suspended; current generation CAS |
| instrument | id TEXT, asset_class TEXT, created_at TEXT | PK id; immutable |
| instrument_mapping | id TEXT, instrument_id TEXT, scheme TEXT, external_id TEXT, venue TEXT, valid_from TEXT, valid_to TEXT?, known_from TEXT, known_to TEXT?, evidence_ref TEXT, revision_id TEXT | PK id; FK instrument; index(scheme,external_id,venue,valid_from,known_from); valid_to>valid_from when present; known_to>known_from when present; conflicts explicitly modeled before approval |
| ingest_request | key TEXT, request_hash TEXT, state TEXT, result_ref TEXT?, attempt INTEGER, lease_until TEXT?, error_code TEXT? | PK key; state reserved/running/committed/failed/quarantined; committed requires result_ref |
| object_catalog | hash TEXT, byte_count INTEGER, codec TEXT, relative_path TEXT, created_at TEXT, state TEXT | PK hash; unique relative_path; staged/verified/quarantined/deleted |
| object_access | hash TEXT, rights_id TEXT, source_id TEXT | PK(hash,rights_id,source_id); FK object_catalog/rights_version/source; rights source must match |
| dataset | id TEXT, family TEXT, active_manifest_id TEXT?, generation INTEGER | PK id; family immutable; active pointer CAS; generation starts 0 |
| manifest | id TEXT, dataset_id TEXT, parent_id TEXT?, generation INTEGER, logical_digest TEXT, descriptor_hash TEXT, published_at TEXT, state TEXT | PK id; UNIQUE(dataset_id,generation); FK dataset and parent; immutable |
| snapshot_pin | pin_id TEXT, manifest_id TEXT, owner TEXT, expires_at TEXT? | PK pin_id; FK manifest; index(manifest_id,expires_at) |
| outbox | event_id TEXT, entity_id TEXT, revision_id TEXT, event_type TEXT, schema_version TEXT, payload_ref TEXT, idempotency_key TEXT, created_at TEXT, delivered_at TEXT? | PK event_id; UNIQUE(idempotency_key); index(delivered_at,created_at); immutable payload, mutable delivery projection |
| consumer_receipt | consumer_id TEXT, event_id TEXT, applied_at TEXT | PK(consumer_id,event_id); immutable |
| quarantine | id TEXT, source_id TEXT, request_key TEXT, reason_code TEXT, safe_details TEXT, raw_ref TEXT?, created_at TEXT, state TEXT | PK id; FK source/ingest_request; raw_ref only if rights allow |

Source active pointer and rights active pointer refer to matching source/version; enforce cross-table match transactionally (or composite FK after schema freeze). A mapping conflict cannot be silently merged. If closing known_to of a mapping projection is needed, store immutable mapping revisions and derive current interval; never mutate historical evidence. Exact migration SQL to be generated and run against approved SQLite before P1-D approval; this table spec is not a claimed executable migration.

## Ports (language-neutral type signatures)
Result<T> = Ok(T) or ContractError; all commands include Scope, effective_policy_hash and trace_id. No storage-specific object crosses module boundary.
- MetadataStore.begin_write(expected_generation?) -> WriteTransaction; single writer actor owns transaction. WriteTransaction.commit() -> CommitReceipt; rollback() -> (); no external provider/network inside transaction.
- SourceRegistry.get(source_id,version?) -> SourceDescriptor; currentRights(source_id,dataset_key,operation,now) -> RightsDecision; deny unknown, expired, revoked. Operation checks cover each side effect separately.
- BlobStore.put(stream,source_id,rights_id,expected_hash?,max_bytes) -> BlobRef(hash,byte_count,source_id,rights_id); open(BlobRef,capability) -> bounded reader; verify(BlobRef) -> checksum result; never accept raw untrusted paths.
- DatasetCatalog.current(dataset_id) -> ManifestRef?; pin(snapshot_id,owner,ttl) -> PinToken; publish(expected_generation,manifest,ingest_key,request_hash,event) -> CommitReceipt; unpin(token) -> (); stage/validate objects before publication. ManifestRef includes immutable content hash, no mutable path exposed.
- ObservationStore.append_batch(IngestRequest,rows,capability) -> IngestReceipt(request_key,manifest_ref,accepted_count,rejected_count,diagnostics); query(QuerySpec,capability) -> QueryPage(rows,manifest_ref,cutoff,mode,completeness,gaps,conflicts,next_cursor?,lineage); exact query uses selected $defs in p1.schema.json. QueryPage returns result flags separately from intrinsic observation state. No adjusted data unless adjustment method and corporate-action inputs verified; unsupported policy explicit error.
- Error mapping: INVALID_ARGUMENT for input/semantic violation; SCHEMA_MISMATCH for unsupported version; INTEGRITY_FAILURE for corrupt bytes/hash or broken manifest; CONFLICT for key mismatch or stale CAS; RIGHTS_DENIED for disallowed operation; BUSY for bounded local lock/queue; UNAVAILABLE for source/engine missing; no partial success as complete.

## Semantic validation order
1. Enforce exact JSON schema and explicit date-time/UUID/URI format assertion; reject unknown keys and unsupported version.
2. Validate time bound earliest<=latest, instant precision equal endpoints, valid_from<valid_to, accepted_at>=received_at; validate timezone and date precision using approved TZ database. Numeric string canonical, <=28 significant digits and scale<=18; currency/metric/unit compatibility from frozen registry. Validate referenced IDs and lineage/rights source association.
3. Validate canonical content hash (exclude content_hash only), logical observation key and unique revision; idempotency key request hash exact match; validate manifest files hash, path within root, row counts, logical digest and parent generation.
4. Authorize current rights/scope before read/write/network; actual public replay eligibility separate from legal rights. Unknown publication never becomes historic fact. Local capture chain may be used only in local-known when verified; source_revision_order is publisher-proven order, not arbitrary arrival order.
5. On validation failure do not publish; bounded diagnostics safe, no prohibited payload retained. For query validate rights again before cursor/each page and no silent fallback to latest.

## Golden cases and acceptance
Read fixtures/design/p1-pit.json, F01 local/public 8 query cases, negative type/state/page/mode/interval and denied-operation cases. Implement code in future repo, not ProjectIdeas. Test names: pit::local_before_capture, pit::local_after_capture, pit::public_date_bound, pit::unknown_availability, pit::revision_and_origin_conflict, rights::deny_before_side_effect, manifest::crash_before_publish, manifest::ack_retry, sqlite::minimum_engine_and_integrity, sqlite::separate_db_outbox. Test command cargo test --locked -p investmentos-storage (crate name proposal to freeze P0-D). P1-D still needs executable JSON Schema validation with semantic rules, complete selected contracts (QueryPage/receipts/instrument/action/unit), exact migration SQL, native dependency lock and independent sign-off. No runtime tests executed.
