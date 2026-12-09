-- 0005 reference design draft; runner owns transaction. No application code.
CREATE TABLE physical_file(
 hash TEXT PRIMARY KEY NOT NULL CHECK(length(hash)=64 AND hash NOT GLOB '*[^0-9a-f]*'),
 byte_count INTEGER NOT NULL CHECK(byte_count BETWEEN 1 AND 536870912),
 row_count INTEGER NOT NULL CHECK(row_count>0),
 schema_hash TEXT NOT NULL,
 partition_year INTEGER NOT NULL CHECK(partition_year BETWEEN 1 AND 9999),
 partition_month INTEGER NOT NULL CHECK(partition_month BETWEEN 1 AND 12),
 min_valid_from TEXT NOT NULL,max_valid_to TEXT NOT NULL CHECK(max_valid_to>min_valid_from),
 state TEXT NOT NULL CHECK(state IN ('verified','quarantined','deleting','deleted'))
) STRICT;
CREATE TABLE physical_stage(
 stage_id TEXT PRIMARY KEY NOT NULL, request_key TEXT NOT NULL REFERENCES ingest_request(key),
 file_hash TEXT NOT NULL REFERENCES physical_file(hash), fence TEXT NOT NULL,
 expires_at TEXT NOT NULL,state TEXT NOT NULL CHECK(state IN ('active','consumed','expired')),
 UNIQUE(request_key,file_hash,fence)
) STRICT;
CREATE TABLE manifest_storage_state(
 manifest_id TEXT PRIMARY KEY NOT NULL REFERENCES manifest(id),
 state TEXT NOT NULL CHECK(state IN ('building','available','retired','unavailable')),
 generation INTEGER NOT NULL CHECK(generation>0)
) STRICT;
CREATE TABLE manifest_file(
 manifest_id TEXT NOT NULL REFERENCES manifest(id),file_hash TEXT NOT NULL REFERENCES physical_file(hash),
 PRIMARY KEY(manifest_id,file_hash)
) STRICT;
CREATE INDEX manifest_file_reverse ON manifest_file(file_hash,manifest_id);
CREATE TABLE physical_snapshot(
 id TEXT PRIMARY KEY NOT NULL,scope_hash TEXT NOT NULL,created_at TEXT NOT NULL,
 content_hash TEXT NOT NULL,member_count INTEGER NOT NULL CHECK(member_count BETWEEN 1 AND 64),
 sealed INTEGER NOT NULL CHECK(sealed IN (0,1))
) STRICT;
CREATE TABLE physical_snapshot_member(
 snapshot_id TEXT NOT NULL REFERENCES physical_snapshot(id),dataset_id TEXT NOT NULL,
 generation INTEGER NOT NULL,manifest_id TEXT NOT NULL,manifest_hash TEXT NOT NULL,logical_digest TEXT NOT NULL,
 PRIMARY KEY(snapshot_id,dataset_id),
 FOREIGN KEY(dataset_id,generation,manifest_id) REFERENCES manifest(dataset_id,generation,id)
) STRICT;
CREATE TABLE physical_snapshot_lease(
 pin_id TEXT PRIMARY KEY NOT NULL,snapshot_id TEXT NOT NULL REFERENCES physical_snapshot(id),
 owner_id TEXT NOT NULL,scope_hash TEXT NOT NULL,created_at TEXT NOT NULL,
 expires_at TEXT NOT NULL CHECK(expires_at>created_at),
 state TEXT NOT NULL CHECK(state IN ('active','released','expired'))
) STRICT;
CREATE INDEX physical_lease_lookup ON physical_snapshot_lease(snapshot_id,state);
CREATE TABLE physical_read_guard(
 guard_id TEXT PRIMARY KEY NOT NULL,pin_id TEXT NOT NULL REFERENCES physical_snapshot_lease(pin_id),
 boot_id TEXT NOT NULL,state TEXT NOT NULL CHECK(state IN ('active','released'))
) STRICT;
CREATE INDEX physical_guard_lookup ON physical_read_guard(pin_id,state);
CREATE TRIGGER file_identity_immutable BEFORE UPDATE OF hash,byte_count,row_count,schema_hash,partition_year,partition_month,min_valid_from,max_valid_to ON physical_file BEGIN SELECT RAISE(ABORT,'immutable file identity'); END;
CREATE TRIGGER file_delete_guard BEFORE UPDATE OF state ON physical_file WHEN NEW.state IN ('deleting','deleted') AND OLD.state<>NEW.state BEGIN
 SELECT CASE WHEN EXISTS(SELECT 1 FROM physical_stage WHERE file_hash=OLD.hash AND state='active') OR EXISTS(SELECT 1 FROM manifest_file f JOIN manifest_storage_state m ON m.manifest_id=f.manifest_id WHERE f.file_hash=OLD.hash AND m.state IN ('building','available')) OR EXISTS(SELECT 1 FROM manifest_file f JOIN dataset d ON d.active_manifest_id=f.manifest_id WHERE f.file_hash=OLD.hash) OR EXISTS(SELECT 1 FROM manifest_file f JOIN physical_snapshot_member m ON m.manifest_id=f.manifest_id JOIN physical_snapshot_lease l ON l.snapshot_id=m.snapshot_id LEFT JOIN physical_read_guard g ON g.pin_id=l.pin_id WHERE f.file_hash=OLD.hash AND (l.state='active' OR g.state='active')) THEN RAISE(ABORT,'file referenced') END;
 SELECT CASE WHEN NEW.state='deleted' AND OLD.state<>'deleting' THEN RAISE(ABORT,'delete not claimed') END;
END;
CREATE TRIGGER file_no_delete BEFORE DELETE ON physical_file BEGIN SELECT RAISE(ABORT,'immutable file history'); END;
CREATE TRIGGER stage_insert_guard BEFORE INSERT ON physical_stage WHEN NEW.state<>'active' OR NOT EXISTS(SELECT 1 FROM physical_file f JOIN ingest_request r ON r.key=NEW.request_key WHERE f.hash=NEW.file_hash AND f.state='verified' AND r.state='running' AND r.fence=NEW.fence AND NEW.expires_at<=r.lease_until) BEGIN SELECT RAISE(ABORT,'invalid stage'); END;
CREATE TRIGGER stage_transition BEFORE UPDATE ON physical_stage WHEN OLD.state<>'active' OR NEW.state NOT IN ('consumed','expired') OR NEW.stage_id<>OLD.stage_id OR NEW.request_key<>OLD.request_key OR NEW.file_hash<>OLD.file_hash OR NEW.fence<>OLD.fence OR NEW.expires_at<>OLD.expires_at BEGIN SELECT RAISE(ABORT,'invalid stage transition'); END;
CREATE TRIGGER storage_transition BEFORE UPDATE ON manifest_storage_state WHEN NEW.manifest_id<>OLD.manifest_id OR NEW.generation<>OLD.generation+1 OR NOT ((OLD.state='building' AND NEW.state IN ('available','unavailable')) OR (OLD.state='available' AND NEW.state IN ('retired','unavailable')) OR (OLD.state='unavailable' AND NEW.state='retired')) BEGIN SELECT RAISE(ABORT,'invalid storage transition'); END;
CREATE TRIGGER manifest_file_insert_guard BEFORE INSERT ON manifest_file WHEN NOT EXISTS(SELECT 1 FROM manifest_storage_state m JOIN physical_file f ON f.hash=NEW.file_hash WHERE m.manifest_id=NEW.manifest_id AND m.state='building' AND f.state='verified') BEGIN SELECT RAISE(ABORT,'invalid file link'); END;
CREATE TRIGGER manifest_file_no_update BEFORE UPDATE ON manifest_file BEGIN SELECT RAISE(ABORT,'immutable file link'); END;
CREATE TRIGGER manifest_file_no_delete BEFORE DELETE ON manifest_file BEGIN SELECT RAISE(ABORT,'immutable file link'); END;
CREATE TRIGGER snapshot_member_insert_guard BEFORE INSERT ON physical_snapshot_member WHEN NOT EXISTS(SELECT 1 FROM physical_snapshot s JOIN dataset d ON d.id=NEW.dataset_id JOIN manifest m ON m.id=NEW.manifest_id JOIN manifest_storage_state a ON a.manifest_id=m.id WHERE s.id=NEW.snapshot_id AND s.sealed=0 AND d.scope_hash=s.scope_hash AND m.dataset_id=d.id AND m.generation=NEW.generation AND m.descriptor_hash=NEW.manifest_hash AND m.logical_digest=NEW.logical_digest AND a.state='available') BEGIN SELECT RAISE(ABORT,'invalid snapshot member'); END;
CREATE TRIGGER snapshot_member_no_update BEFORE UPDATE ON physical_snapshot_member BEGIN SELECT RAISE(ABORT,'immutable snapshot member'); END;
CREATE TRIGGER snapshot_member_no_delete BEFORE DELETE ON physical_snapshot_member BEGIN SELECT RAISE(ABORT,'immutable snapshot member'); END;
CREATE TRIGGER snapshot_seal_guard BEFORE UPDATE ON physical_snapshot WHEN OLD.sealed<>0 OR NEW.sealed<>1 OR NEW.id<>OLD.id OR NEW.scope_hash<>OLD.scope_hash OR NEW.created_at<>OLD.created_at OR NEW.content_hash<>OLD.content_hash OR NEW.member_count<>OLD.member_count OR NEW.member_count<>(SELECT count(*) FROM physical_snapshot_member WHERE snapshot_id=OLD.id) BEGIN SELECT RAISE(ABORT,'invalid snapshot seal'); END;
CREATE TRIGGER snapshot_initial BEFORE INSERT ON physical_snapshot WHEN NEW.sealed<>0 BEGIN SELECT RAISE(ABORT,'snapshot not built'); END;
CREATE TRIGGER lease_insert_guard BEFORE INSERT ON physical_snapshot_lease WHEN NEW.state<>'active' OR NOT EXISTS(SELECT 1 FROM physical_snapshot s WHERE s.id=NEW.snapshot_id AND s.sealed=1 AND s.scope_hash=NEW.scope_hash) OR EXISTS(SELECT 1 FROM physical_snapshot_member m JOIN manifest_storage_state a ON a.manifest_id=m.manifest_id WHERE m.snapshot_id=NEW.snapshot_id AND a.state<>'available') BEGIN SELECT RAISE(ABORT,'invalid snapshot lease'); END;
CREATE TRIGGER lease_transition BEFORE UPDATE ON physical_snapshot_lease WHEN OLD.state<>'active' OR NEW.pin_id<>OLD.pin_id OR NEW.snapshot_id<>OLD.snapshot_id OR NEW.owner_id<>OLD.owner_id OR NEW.scope_hash<>OLD.scope_hash OR NEW.created_at<>OLD.created_at OR NEW.expires_at<OLD.expires_at OR (NEW.state<>'active' AND NEW.expires_at<>OLD.expires_at) BEGIN SELECT RAISE(ABORT,'invalid lease transition'); END;
CREATE TRIGGER read_guard_insert BEFORE INSERT ON physical_read_guard WHEN NEW.state<>'active' OR NOT EXISTS(SELECT 1 FROM physical_snapshot_lease WHERE pin_id=NEW.pin_id AND state='active') BEGIN SELECT RAISE(ABORT,'invalid read guard'); END;
CREATE TRIGGER read_guard_transition BEFORE UPDATE ON physical_read_guard WHEN OLD.state<>'active' OR NEW.state<>'released' OR NEW.guard_id<>OLD.guard_id OR NEW.pin_id<>OLD.pin_id OR NEW.boot_id<>OLD.boot_id BEGIN SELECT RAISE(ABORT,'invalid read guard transition'); END;
CREATE TRIGGER file_initial BEFORE INSERT ON physical_file WHEN NEW.state<>'verified' BEGIN SELECT RAISE(ABORT,'file not verified'); END;
CREATE TRIGGER file_transition BEFORE UPDATE OF state ON physical_file WHEN NOT ((OLD.state='verified' AND NEW.state IN ('quarantined','deleting')) OR (OLD.state='quarantined' AND NEW.state IN ('verified','deleting')) OR (OLD.state='deleting' AND NEW.state IN ('deleted','quarantined'))) BEGIN SELECT RAISE(ABORT,'invalid file transition'); END;
CREATE TRIGGER storage_initial BEFORE INSERT ON manifest_storage_state WHEN NEW.state<>'building' OR NEW.generation<>1 BEGIN SELECT RAISE(ABORT,'invalid storage initial'); END;
CREATE TRIGGER storage_available_guard BEFORE UPDATE OF state ON manifest_storage_state WHEN NEW.state='available' AND (NOT EXISTS(SELECT 1 FROM manifest_file WHERE manifest_id=OLD.manifest_id) OR EXISTS(SELECT 1 FROM manifest_file f JOIN physical_file p ON p.hash=f.file_hash WHERE f.manifest_id=OLD.manifest_id AND p.state<>'verified')) BEGIN SELECT RAISE(ABORT,'unverified manifest files'); END;
CREATE TRIGGER pointer_storage_guard BEFORE UPDATE OF active_manifest_id ON dataset WHEN NEW.active_manifest_id IS NOT NULL AND NOT EXISTS(SELECT 1 FROM manifest_storage_state WHERE manifest_id=NEW.active_manifest_id AND state='available') BEGIN SELECT RAISE(ABORT,'unavailable publication'); END;
CREATE TRIGGER stage_no_delete BEFORE DELETE ON physical_stage BEGIN SELECT RAISE(ABORT,'immutable stage history'); END;
CREATE TRIGGER storage_no_delete BEFORE DELETE ON manifest_storage_state BEGIN SELECT RAISE(ABORT,'immutable storage history'); END;
CREATE TRIGGER snapshot_no_delete BEFORE DELETE ON physical_snapshot BEGIN SELECT RAISE(ABORT,'immutable snapshot history'); END;
CREATE TRIGGER lease_no_delete BEFORE DELETE ON physical_snapshot_lease BEGIN SELECT RAISE(ABORT,'immutable lease history'); END;
CREATE TRIGGER read_guard_no_delete BEFORE DELETE ON physical_read_guard BEGIN SELECT RAISE(ABORT,'immutable guard history'); END;
