-- 0006 design candidate. Maintenance is not an ingest request; runner owns transaction.
CREATE TABLE maintenance_publication(
 id TEXT PRIMARY KEY NOT NULL,
 scope_hash TEXT NOT NULL,
 request_key TEXT NOT NULL,
 request_json TEXT NOT NULL CHECK(json_valid(request_json) AND json_type(request_json)='object' AND length(CAST(request_json AS BLOB))<=1048576),
 request_hash TEXT NOT NULL CHECK(length(request_hash)=64 AND request_hash NOT GLOB '*[^0-9a-f]*'),
 dataset_id TEXT NOT NULL,
 expected_generation INTEGER NOT NULL CHECK(expected_generation BETWEEN 1 AND 9007199254740990),
 expected_manifest_id TEXT NOT NULL,
 logical_digest TEXT NOT NULL,
 fence TEXT NOT NULL,
 expires_at TEXT NOT NULL,
 state TEXT NOT NULL CHECK(state IN ('running','committed','aborted')),
 result_manifest_id TEXT REFERENCES manifest(id),
 result_json TEXT CHECK(result_json IS NULL OR (json_valid(result_json) AND json_type(result_json)='object' AND length(CAST(result_json AS BLOB))<=1048576)),
 result_hash TEXT CHECK(result_hash IS NULL OR (length(result_hash)=64 AND result_hash NOT GLOB '*[^0-9a-f]*')),
 event_id TEXT UNIQUE REFERENCES outbox(event_id),
 UNIQUE(scope_hash,request_key),
 UNIQUE(result_manifest_id),
 FOREIGN KEY(dataset_id,expected_generation,expected_manifest_id) REFERENCES manifest(dataset_id,generation,id),
 CHECK((state='committed' AND result_manifest_id IS NOT NULL AND result_json IS NOT NULL AND result_hash IS NOT NULL AND event_id IS NOT NULL) OR (state IN ('running','aborted') AND result_manifest_id IS NULL AND result_json IS NULL AND result_hash IS NULL AND event_id IS NULL))
) STRICT;
CREATE TRIGGER maintenance_begin BEFORE INSERT ON maintenance_publication
WHEN NEW.state<>'running' OR NOT EXISTS(SELECT 1 FROM dataset d JOIN manifest m ON m.id=d.active_manifest_id JOIN manifest_storage_state s ON s.manifest_id=m.id WHERE d.id=NEW.dataset_id AND d.scope_hash=NEW.scope_hash AND d.generation=NEW.expected_generation AND m.id=NEW.expected_manifest_id AND m.logical_digest=NEW.logical_digest AND s.state='available')
BEGIN SELECT RAISE(ABORT,'invalid maintenance base'); END;
CREATE TRIGGER maintenance_transition BEFORE UPDATE ON maintenance_publication
WHEN OLD.state<>'running' OR NEW.state NOT IN ('committed','aborted') OR NEW.id<>OLD.id OR NEW.scope_hash<>OLD.scope_hash OR NEW.request_key<>OLD.request_key OR NEW.request_json<>OLD.request_json OR NEW.request_hash<>OLD.request_hash OR NEW.dataset_id<>OLD.dataset_id OR NEW.expected_generation<>OLD.expected_generation OR NEW.expected_manifest_id<>OLD.expected_manifest_id OR NEW.logical_digest<>OLD.logical_digest OR NEW.fence<>OLD.fence OR NEW.expires_at<>OLD.expires_at
BEGIN SELECT RAISE(ABORT,'invalid maintenance transition'); END;
CREATE TRIGGER maintenance_commit BEFORE UPDATE ON maintenance_publication WHEN NEW.state='committed'
BEGIN
 SELECT CASE WHEN NOT EXISTS(SELECT 1 FROM manifest m JOIN dataset d ON d.id=m.dataset_id JOIN manifest_storage_state s ON s.manifest_id=m.id JOIN physical_manifest_seal p ON p.manifest_id=m.id JOIN outbox e ON e.event_id=NEW.event_id WHERE m.id=NEW.result_manifest_id AND m.dataset_id=OLD.dataset_id AND m.parent_id=OLD.expected_manifest_id AND m.parent_generation=OLD.expected_generation AND m.generation=OLD.expected_generation+1 AND m.logical_digest=OLD.logical_digest AND d.active_manifest_id=m.id AND d.generation=m.generation AND s.state='available' AND e.event_type='catalog.compacted' AND e.entity_id=OLD.dataset_id AND e.revision_id=m.id AND e.payload_ref=OLD.id) THEN RAISE(ABORT,'invalid maintenance publication') END;
 SELECT CASE WHEN EXISTS(SELECT 1 FROM manifest_file f WHERE f.manifest_id=NEW.result_manifest_id AND NOT EXISTS(SELECT 1 FROM physical_retention_hold h WHERE h.file_hash=f.file_hash AND h.kind='retention' AND h.owner_id=OLD.id AND h.state='active')) THEN RAISE(ABORT,'missing maintenance output hold') END;
 SELECT CASE WHEN EXISTS(SELECT 1 FROM manifest_file f WHERE f.manifest_id=OLD.expected_manifest_id AND NOT EXISTS(SELECT 1 FROM physical_retention_hold h WHERE h.file_hash=f.file_hash AND h.kind='retention' AND h.owner_id=OLD.id AND h.state='active')) THEN RAISE(ABORT,'missing maintenance input hold') END;
END;
CREATE TRIGGER maintenance_no_delete BEFORE DELETE ON maintenance_publication BEGIN SELECT RAISE(ABORT,'immutable maintenance history'); END;
-- Normal retirement must preserve a live pinned snapshot, not only its bytes.
CREATE TRIGGER physical_retire_pinned BEFORE UPDATE OF state ON manifest_storage_state
WHEN NEW.state='retired' AND EXISTS(
 SELECT 1 FROM physical_snapshot_member m JOIN physical_snapshot_lease l ON l.snapshot_id=m.snapshot_id
 LEFT JOIN physical_read_guard g ON g.pin_id=l.pin_id
 WHERE m.manifest_id=OLD.manifest_id AND (l.state='active' OR g.state='active')
)
BEGIN SELECT RAISE(ABORT,'pinned manifest cannot retire'); END;
