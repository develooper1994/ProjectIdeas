-- D1-B2b1: additive reference-backend design DDL; runner owns transaction.
-- Apply to the empty pre-release budget schema only; existing rows require a separate verified migration.
CREATE TABLE budget_operation_binding (
  reservation_id TEXT PRIMARY KEY NOT NULL REFERENCES budget_reservation(id),
  descriptor_hash TEXT NOT NULL CHECK(length(descriptor_hash)=64 AND descriptor_hash NOT GLOB '*[^0-9a-f]*'),
  descriptor_json TEXT NOT NULL CHECK(json_valid(descriptor_json) AND json_type(descriptor_json)='object')
) STRICT;
CREATE TABLE budget_grant_clock (
  grant_id TEXT PRIMARY KEY NOT NULL REFERENCES auth_grant(id),
  last_transition_at TEXT NOT NULL
) STRICT;
CREATE TRIGGER budget_binding_insert BEFORE INSERT ON budget_operation_binding
BEGIN
  SELECT CASE WHEN NOT EXISTS (
    SELECT 1 FROM budget_reservation r WHERE r.id=NEW.reservation_id
      AND r.request_hash=NEW.descriptor_hash AND r.state='reserved' AND r.dispatch_started=0
  ) THEN RAISE(ABORT,'binding mismatch') END;
END;
CREATE TRIGGER budget_binding_no_update BEFORE UPDATE ON budget_operation_binding
BEGIN SELECT RAISE(ABORT,'immutable operation binding'); END;
CREATE TRIGGER budget_binding_no_delete BEFORE DELETE ON budget_operation_binding
BEGIN SELECT RAISE(ABORT,'immutable operation binding'); END;
CREATE TRIGGER budget_clock_insert BEFORE INSERT ON budget_grant_clock
BEGIN
  SELECT CASE WHEN NOT EXISTS (
    SELECT 1 FROM auth_grant g WHERE g.id=NEW.grant_id AND NEW.last_transition_at>=g.issued_at
  ) THEN RAISE(ABORT,'invalid initial clock') END;
END;
CREATE TRIGGER budget_clock_forward BEFORE UPDATE ON budget_grant_clock
WHEN NEW.grant_id<>OLD.grant_id OR NEW.last_transition_at<OLD.last_transition_at
BEGIN SELECT RAISE(ABORT,'clock regression'); END;
CREATE TRIGGER budget_clock_no_delete BEFORE DELETE ON budget_grant_clock
BEGIN SELECT RAISE(ABORT,'immutable clock identity'); END;
CREATE TRIGGER budget_reservation_initial BEFORE INSERT ON budget_reservation
WHEN NEW.state<>'reserved' OR NEW.dispatch_started<>0
BEGIN SELECT RAISE(ABORT,'invalid initial reservation'); END;
CREATE TRIGGER budget_reservation_identity BEFORE UPDATE OF id,grant_id,request_id,request_hash,kind,created_at,expires_at ON budget_reservation
BEGIN SELECT RAISE(ABORT,'immutable reservation identity'); END;
CREATE TRIGGER budget_reservation_terminal BEFORE UPDATE ON budget_reservation
WHEN OLD.state<>'reserved'
BEGIN SELECT RAISE(ABORT,'immutable terminal reservation'); END;
CREATE TRIGGER budget_reservation_no_delete BEFORE DELETE ON budget_reservation
BEGIN SELECT RAISE(ABORT,'immutable reservation history'); END;
CREATE TRIGGER budget_dispatch_once BEFORE UPDATE OF dispatch_started,dispatch_fence ON budget_reservation
WHEN OLD.dispatch_started=1 AND (NEW.dispatch_started<>1 OR NEW.dispatch_fence IS NOT OLD.dispatch_fence)
BEGIN SELECT RAISE(ABORT,'immutable dispatch fence'); END;
CREATE TRIGGER budget_dispatch_binding BEFORE UPDATE OF dispatch_started ON budget_reservation
WHEN OLD.dispatch_started=0 AND NEW.dispatch_started=1
BEGIN
  SELECT CASE WHEN OLD.kind<>'effect' OR OLD.state<>'reserved' OR NEW.state<>'reserved'
    OR NOT EXISTS (SELECT 1 FROM budget_operation_binding b WHERE b.reservation_id=OLD.id AND b.descriptor_hash=OLD.request_hash)
    OR NOT EXISTS (SELECT 1 FROM budget_grant_clock c WHERE c.grant_id=OLD.grant_id AND c.last_transition_at>=OLD.created_at AND c.last_transition_at<OLD.expires_at)
  THEN RAISE(ABORT,'invalid dispatch binding or clock') END;
END;
