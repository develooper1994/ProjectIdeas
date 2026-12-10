-- 0007 candidate: configuration identity and atomic activation, not an authority grant.
CREATE TABLE config_snapshot(
 hash TEXT PRIMARY KEY NOT NULL CHECK(length(hash)=64 AND hash NOT GLOB '*[^0-9a-f]*'),
 kind TEXT NOT NULL CHECK(kind IN ('root','task')),
 base_generation INTEGER NOT NULL CHECK(base_generation BETWEEN 1 AND 9007199254740991),
 base_root_hash TEXT REFERENCES config_snapshot(hash),
 scope_hash TEXT NOT NULL,
 body_json TEXT NOT NULL CHECK(json_valid(body_json) AND json_type(body_json)='object' AND length(CAST(body_json AS BLOB))<=65536),
 created_at TEXT NOT NULL,
 CHECK((kind='root' AND base_root_hash IS NULL) OR (kind='task' AND base_root_hash IS NOT NULL))
) STRICT;
CREATE UNIQUE INDEX config_root_generation ON config_snapshot(base_generation) WHERE kind='root';
CREATE TABLE config_current(
 singleton INTEGER PRIMARY KEY CHECK(singleton=1),
 generation INTEGER NOT NULL CHECK(generation BETWEEN 1 AND 9007199254740991),
 root_hash TEXT NOT NULL UNIQUE REFERENCES config_snapshot(hash),
 event_id TEXT NOT NULL UNIQUE REFERENCES outbox(event_id)
) STRICT;
CREATE TRIGGER config_snapshot_binding BEFORE INSERT ON config_snapshot
WHEN NEW.kind='task' AND NOT EXISTS(SELECT 1 FROM config_current c JOIN config_snapshot r ON r.hash=c.root_hash WHERE c.root_hash=NEW.base_root_hash AND c.generation=NEW.base_generation AND r.kind='root')
BEGIN SELECT RAISE(ABORT,'stale config root'); END;
CREATE TRIGGER config_snapshot_no_update BEFORE UPDATE ON config_snapshot BEGIN SELECT RAISE(ABORT,'immutable config'); END;
CREATE TRIGGER config_snapshot_no_delete BEFORE DELETE ON config_snapshot BEGIN SELECT RAISE(ABORT,'immutable config'); END;
CREATE TRIGGER config_current_initial BEFORE INSERT ON config_current
WHEN NEW.generation<>1 OR NOT EXISTS(SELECT 1 FROM config_snapshot s JOIN outbox e ON e.event_id=NEW.event_id WHERE s.hash=NEW.root_hash AND s.kind='root' AND s.base_generation=NEW.generation AND e.event_type='config.activated' AND e.payload_ref=s.hash)
BEGIN SELECT RAISE(ABORT,'invalid initial config'); END;
CREATE TRIGGER config_current_next BEFORE UPDATE ON config_current
WHEN NEW.singleton<>OLD.singleton OR NEW.generation<>OLD.generation+1 OR NOT EXISTS(SELECT 1 FROM config_snapshot s JOIN config_snapshot p ON p.hash=OLD.root_hash JOIN outbox e ON e.event_id=NEW.event_id WHERE s.hash=NEW.root_hash AND s.kind='root' AND s.base_generation=NEW.generation AND s.scope_hash=p.scope_hash AND e.event_type='config.activated' AND e.payload_ref=s.hash)
BEGIN SELECT RAISE(ABORT,'invalid config activation'); END;
CREATE TRIGGER config_current_insert_epoch AFTER INSERT ON config_current BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER config_current_update_epoch AFTER UPDATE ON config_current BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER config_current_no_delete BEFORE DELETE ON config_current BEGIN SELECT RAISE(ABORT,'immutable config identity'); END;
