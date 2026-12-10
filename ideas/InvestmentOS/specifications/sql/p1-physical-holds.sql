-- Append to 0005 reference draft in a single migration. Empty pre-release history only.
-- SQL guards supplement, not replace, typed command authorization and hash verification.
CREATE TABLE physical_manifest_seal(
 manifest_id TEXT PRIMARY KEY NOT NULL REFERENCES manifest(id),
 descriptor_json TEXT NOT NULL CHECK(json_valid(descriptor_json) AND json_type(descriptor_json)='object' AND length(CAST(descriptor_json AS BLOB))<=16777216),
 descriptor_hash TEXT NOT NULL CHECK(length(descriptor_hash)=64 AND descriptor_hash NOT GLOB '*[^0-9a-f]*'),
 file_count INTEGER NOT NULL CHECK(file_count BETWEEN 1 AND 100000)
) STRICT;
CREATE TABLE physical_file_entitlement(
 manifest_id TEXT NOT NULL,file_hash TEXT NOT NULL,
 source_id TEXT NOT NULL,dataset_key TEXT NOT NULL,rights_id TEXT NOT NULL,
 PRIMARY KEY(manifest_id,file_hash,source_id,dataset_key,rights_id),
 FOREIGN KEY(manifest_id,file_hash) REFERENCES manifest_file(manifest_id,file_hash),
 FOREIGN KEY(source_id,dataset_key,rights_id) REFERENCES rights_version(source_id,dataset_key,id)
) STRICT;
CREATE TABLE physical_retention_hold(
 hold_id TEXT PRIMARY KEY NOT NULL,file_hash TEXT NOT NULL REFERENCES physical_file(hash),
 kind TEXT NOT NULL CHECK(kind IN ('backup','recovery','retention')),
 owner_id TEXT NOT NULL,created_at TEXT NOT NULL,
 state TEXT NOT NULL CHECK(state IN ('active','released'))
) STRICT;
CREATE INDEX physical_hold_lookup ON physical_retention_hold(file_hash,state);
CREATE TABLE physical_rights_epoch(
 singleton INTEGER PRIMARY KEY CHECK(singleton=1),
 epoch INTEGER NOT NULL CHECK(epoch BETWEEN 1 AND 9007199254740991)
) STRICT;
INSERT INTO physical_rights_epoch VALUES(1,1);
CREATE TRIGGER physical_epoch_forward BEFORE UPDATE ON physical_rights_epoch
WHEN NEW.singleton<>OLD.singleton OR NEW.epoch<>OLD.epoch+1
BEGIN SELECT RAISE(ABORT,'invalid rights epoch'); END;
CREATE TRIGGER physical_epoch_no_delete BEFORE DELETE ON physical_rights_epoch
BEGIN SELECT RAISE(ABORT,'immutable rights epoch identity'); END;
CREATE TRIGGER physical_rights_update AFTER UPDATE ON rights_state
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER physical_rights_insert AFTER INSERT ON rights_state
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER physical_rights_delete AFTER DELETE ON rights_state
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER physical_activation_update AFTER UPDATE ON source_dataset_state
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER physical_activation_insert AFTER INSERT ON source_dataset_state
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER physical_activation_delete AFTER DELETE ON source_dataset_state
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER physical_source_change AFTER UPDATE OF status,active_version ON source
WHEN NEW.status IS NOT OLD.status OR NEW.active_version IS NOT OLD.active_version
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER physical_principal_change AFTER UPDATE ON auth_principal
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER physical_principal_delete AFTER DELETE ON auth_principal
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER physical_grant_change AFTER UPDATE ON auth_grant
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER physical_grant_delete AFTER DELETE ON auth_grant
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER legacy_pin_disabled BEFORE INSERT ON snapshot_pin
BEGIN SELECT RAISE(ABORT,'use SnapshotSet lease'); END;
CREATE TRIGGER legacy_pin_update_disabled BEFORE UPDATE ON snapshot_pin
BEGIN SELECT RAISE(ABORT,'legacy pin migration required'); END;
CREATE TRIGGER physical_hold_insert BEFORE INSERT ON physical_retention_hold
WHEN NEW.state<>'active' OR NOT EXISTS(SELECT 1 FROM physical_file WHERE hash=NEW.file_hash AND state IN ('verified','quarantined'))
BEGIN SELECT RAISE(ABORT,'invalid retention hold'); END;
CREATE TRIGGER physical_hold_release BEFORE UPDATE ON physical_retention_hold
WHEN OLD.state<>'active' OR NEW.state<>'released' OR NEW.hold_id<>OLD.hold_id OR NEW.file_hash<>OLD.file_hash OR NEW.kind<>OLD.kind OR NEW.owner_id<>OLD.owner_id OR NEW.created_at<>OLD.created_at
BEGIN SELECT RAISE(ABORT,'invalid hold transition'); END;
CREATE TRIGGER physical_hold_no_delete BEFORE DELETE ON physical_retention_hold
BEGIN SELECT RAISE(ABORT,'immutable hold history'); END;
CREATE TRIGGER physical_hold_delete_guard BEFORE UPDATE OF state ON physical_file
WHEN NEW.state IN ('deleting','deleted') AND NEW.state<>OLD.state AND (EXISTS(SELECT 1 FROM physical_retention_hold WHERE file_hash=OLD.hash AND state='active') OR EXISTS(SELECT 1 FROM snapshot_pin))
BEGIN SELECT RAISE(ABORT,'retention or legacy pin hold'); END;
CREATE TRIGGER physical_entitlement_insert BEFORE INSERT ON physical_file_entitlement
WHEN NOT EXISTS(SELECT 1 FROM manifest_storage_state WHERE manifest_id=NEW.manifest_id AND state='building') OR EXISTS(SELECT 1 FROM physical_manifest_seal WHERE manifest_id=NEW.manifest_id)
BEGIN SELECT RAISE(ABORT,'sealed entitlement set'); END;
CREATE TRIGGER physical_entitlement_no_update BEFORE UPDATE ON physical_file_entitlement
BEGIN SELECT RAISE(ABORT,'immutable entitlement history'); END;
CREATE TRIGGER physical_entitlement_no_delete BEFORE DELETE ON physical_file_entitlement
BEGIN SELECT RAISE(ABORT,'immutable entitlement history'); END;
CREATE TRIGGER physical_seal_insert BEFORE INSERT ON physical_manifest_seal
WHEN NOT EXISTS(SELECT 1 FROM manifest m JOIN manifest_storage_state s ON s.manifest_id=m.id WHERE m.id=NEW.manifest_id AND m.descriptor_hash=NEW.descriptor_hash AND s.state='building')
 OR NEW.file_count<>(SELECT count(*) FROM manifest_file WHERE manifest_id=NEW.manifest_id)
 OR EXISTS(SELECT 1 FROM manifest_file f WHERE f.manifest_id=NEW.manifest_id AND NOT EXISTS(SELECT 1 FROM physical_file_entitlement e WHERE e.manifest_id=f.manifest_id AND e.file_hash=f.file_hash))
BEGIN SELECT RAISE(ABORT,'invalid manifest seal'); END;
CREATE TRIGGER physical_seal_no_update BEFORE UPDATE ON physical_manifest_seal
BEGIN SELECT RAISE(ABORT,'immutable manifest seal'); END;
CREATE TRIGGER physical_seal_no_delete BEFORE DELETE ON physical_manifest_seal
BEGIN SELECT RAISE(ABORT,'immutable manifest seal'); END;
CREATE TRIGGER physical_sealed_file_set BEFORE INSERT ON manifest_file
WHEN EXISTS(SELECT 1 FROM physical_manifest_seal WHERE manifest_id=NEW.manifest_id)
BEGIN SELECT RAISE(ABORT,'sealed file set'); END;
CREATE TRIGGER physical_available_seal BEFORE UPDATE OF state ON manifest_storage_state
WHEN NEW.state='available' AND NOT EXISTS(SELECT 1 FROM physical_manifest_seal WHERE manifest_id=NEW.manifest_id)
BEGIN SELECT RAISE(ABORT,'missing manifest seal'); END;
CREATE TRIGGER physical_retire_current BEFORE UPDATE OF state ON manifest_storage_state
WHEN NEW.state='retired' AND EXISTS(SELECT 1 FROM dataset WHERE active_manifest_id=OLD.manifest_id)
BEGIN SELECT RAISE(ABORT,'current manifest cannot retire'); END;
-- Recovery authorizations are one-shot typed-command evidence, not user capabilities.
CREATE TABLE physical_recovery(
 recovery_id TEXT PRIMARY KEY NOT NULL,
 file_hash TEXT REFERENCES physical_file(hash),manifest_id TEXT REFERENCES manifest(id),
 prior_state TEXT NOT NULL CHECK(prior_state IN ('quarantined','deleted','unavailable')),
 evidence_hash TEXT NOT NULL CHECK(length(evidence_hash)=64 AND evidence_hash NOT GLOB '*[^0-9a-f]*'),
 event_id TEXT NOT NULL UNIQUE REFERENCES outbox(event_id),
 state TEXT NOT NULL CHECK(state IN ('issued','consumed')),
 CHECK((file_hash IS NOT NULL AND manifest_id IS NULL AND prior_state IN ('quarantined','deleted')) OR (file_hash IS NULL AND manifest_id IS NOT NULL AND prior_state='unavailable'))
) STRICT;
CREATE UNIQUE INDEX physical_recovery_file_once ON physical_recovery(file_hash) WHERE state='issued' AND file_hash IS NOT NULL;
CREATE UNIQUE INDEX physical_recovery_manifest_once ON physical_recovery(manifest_id) WHERE state='issued' AND manifest_id IS NOT NULL;
CREATE TRIGGER physical_recovery_insert BEFORE INSERT ON physical_recovery
WHEN NEW.state<>'issued' OR (NEW.file_hash IS NOT NULL AND NOT EXISTS(SELECT 1 FROM physical_file WHERE hash=NEW.file_hash AND state=NEW.prior_state)) OR (NEW.manifest_id IS NOT NULL AND NOT EXISTS(SELECT 1 FROM manifest_storage_state WHERE manifest_id=NEW.manifest_id AND state=NEW.prior_state))
BEGIN SELECT RAISE(ABORT,'invalid recovery evidence'); END;
CREATE TRIGGER physical_recovery_transition BEFORE UPDATE ON physical_recovery
WHEN OLD.state<>'issued' OR NEW.state<>'consumed' OR NEW.recovery_id<>OLD.recovery_id OR NEW.file_hash IS NOT OLD.file_hash OR NEW.manifest_id IS NOT OLD.manifest_id OR NEW.prior_state<>OLD.prior_state OR NEW.evidence_hash<>OLD.evidence_hash OR NEW.event_id<>OLD.event_id
BEGIN SELECT RAISE(ABORT,'invalid recovery transition'); END;
CREATE TRIGGER physical_recovery_no_delete BEFORE DELETE ON physical_recovery
BEGIN SELECT RAISE(ABORT,'immutable recovery history'); END;
DROP TRIGGER file_transition;
CREATE TRIGGER file_transition BEFORE UPDATE OF state ON physical_file WHEN NOT ((OLD.state='verified' AND NEW.state IN ('quarantined','deleting')) OR (OLD.state='quarantined' AND NEW.state='deleting') OR (OLD.state='deleting' AND NEW.state IN ('deleted','quarantined')) OR (OLD.state IN ('quarantined','deleted') AND NEW.state='verified' AND EXISTS(SELECT 1 FROM physical_recovery WHERE file_hash=OLD.hash AND prior_state=OLD.state AND state='issued'))) BEGIN SELECT RAISE(ABORT,'invalid file transition'); END;
CREATE TRIGGER physical_file_recovery_consume AFTER UPDATE OF state ON physical_file
WHEN OLD.state IN ('quarantined','deleted') AND NEW.state='verified'
BEGIN UPDATE physical_recovery SET state='consumed' WHERE file_hash=OLD.hash AND prior_state=OLD.state AND state='issued'; END;
DROP TRIGGER storage_transition;
CREATE TRIGGER storage_transition BEFORE UPDATE ON manifest_storage_state WHEN NEW.manifest_id<>OLD.manifest_id OR NEW.generation<>OLD.generation+1 OR NOT ((OLD.state='building' AND NEW.state IN ('available','unavailable')) OR (OLD.state='available' AND NEW.state IN ('retired','unavailable')) OR (OLD.state='unavailable' AND NEW.state='retired') OR (OLD.state='unavailable' AND NEW.state='available' AND EXISTS(SELECT 1 FROM physical_recovery WHERE manifest_id=OLD.manifest_id AND prior_state=OLD.state AND state='issued'))) BEGIN SELECT RAISE(ABORT,'invalid storage transition'); END;
CREATE TRIGGER physical_manifest_recovery_consume AFTER UPDATE OF state ON manifest_storage_state
WHEN OLD.state='unavailable' AND NEW.state='available'
BEGIN UPDATE physical_recovery SET state='consumed' WHERE manifest_id=OLD.manifest_id AND prior_state=OLD.state AND state='issued'; END;
CREATE TRIGGER physical_principal_insert AFTER INSERT ON auth_principal
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
CREATE TRIGGER physical_grant_insert AFTER INSERT ON auth_grant
BEGIN UPDATE physical_rights_epoch SET epoch=epoch+1 WHERE singleton=1; END;
