-- Design-only extension 0004; pre-release empty receipt history only.
CREATE TABLE ingest_receipt_seal(
 receipt_id TEXT PRIMARY KEY NOT NULL REFERENCES ingest_receipt(id),
 body_json TEXT NOT NULL CHECK(json_valid(body_json) AND json_type(body_json)='object' AND length(CAST(body_json AS BLOB))<=1048576),
 body_hash TEXT NOT NULL CHECK(length(body_hash)=64 AND body_hash NOT GLOB '*[^0-9a-f]*')
) STRICT;
CREATE TABLE publication_group_seal(
 group_id TEXT PRIMARY KEY NOT NULL REFERENCES publication_group(id),
 request_json TEXT NOT NULL CHECK(json_valid(request_json) AND json_type(request_json)='object' AND length(CAST(request_json AS BLOB))<=1048576),
 request_hash TEXT NOT NULL CHECK(length(request_hash)=64 AND request_hash NOT GLOB '*[^0-9a-f]*'),
 result_json TEXT NOT NULL CHECK(json_valid(result_json) AND json_type(result_json)='object' AND length(CAST(result_json AS BLOB))<=1048576),
 result_hash TEXT NOT NULL CHECK(length(result_hash)=64 AND result_hash NOT GLOB '*[^0-9a-f]*')
) STRICT;
CREATE TRIGGER receipt_seal_binding BEFORE INSERT ON ingest_receipt_seal
WHEN NOT EXISTS(SELECT 1 FROM ingest_receipt r WHERE r.id=NEW.receipt_id AND r.receipt_hash=NEW.body_hash)
BEGIN SELECT RAISE(ABORT,'receipt seal mismatch'); END;
CREATE TRIGGER group_seal_binding BEFORE INSERT ON publication_group_seal
WHEN NOT EXISTS(SELECT 1 FROM publication_group g WHERE g.id=NEW.group_id AND g.request_hash=NEW.request_hash AND g.member_count=(SELECT count(*) FROM ingest_receipt r JOIN ingest_receipt_seal s ON s.receipt_id=r.id WHERE r.group_id=g.id) AND g.member_count=(SELECT count(DISTINCT m.dataset_id) FROM ingest_receipt r JOIN manifest m ON m.id=r.manifest_id WHERE r.group_id=g.id))
BEGIN SELECT RAISE(ABORT,'group seal mismatch'); END;
CREATE TRIGGER receipt_seal_no_update BEFORE UPDATE ON ingest_receipt_seal BEGIN SELECT RAISE(ABORT,'immutable receipt seal'); END;
CREATE TRIGGER receipt_seal_no_delete BEFORE DELETE ON ingest_receipt_seal BEGIN SELECT RAISE(ABORT,'immutable receipt seal'); END;
CREATE TRIGGER group_seal_no_update BEFORE UPDATE ON publication_group_seal BEGIN SELECT RAISE(ABORT,'immutable group seal'); END;
CREATE TRIGGER group_seal_no_delete BEFORE DELETE ON publication_group_seal BEGIN SELECT RAISE(ABORT,'immutable group seal'); END;
CREATE TRIGGER ingest_terminal_seal BEFORE UPDATE OF state,result_ref ON ingest_request WHEN NEW.state IN ('committed','quarantined')
BEGIN
 SELECT CASE WHEN NOT EXISTS(SELECT 1 FROM ingest_receipt r JOIN ingest_receipt_seal s ON s.receipt_id=r.id WHERE r.id=NEW.result_ref AND r.request_key=NEW.key AND (r.group_id IS NULL OR EXISTS(SELECT 1 FROM publication_group_seal g WHERE g.group_id=r.group_id))) THEN RAISE(ABORT,'missing terminal seal') END;
END;
CREATE TRIGGER ingest_no_direct_terminal BEFORE INSERT ON ingest_request WHEN NEW.state IN ('committed','quarantined') BEGIN SELECT RAISE(ABORT,'direct terminal insertion'); END;
CREATE TRIGGER receipt_no_late_member BEFORE INSERT ON ingest_receipt WHEN NEW.group_id IS NOT NULL AND EXISTS(SELECT 1 FROM publication_group_seal g WHERE g.group_id=NEW.group_id) BEGIN SELECT RAISE(ABORT,'sealed group'); END;
CREATE TRIGGER proof_no_late_insert BEFORE INSERT ON coverage_proof WHEN EXISTS(SELECT 1 FROM ingest_receipt_seal s WHERE s.receipt_id=NEW.receipt_id) BEGIN SELECT RAISE(ABORT,'sealed proof set'); END;
