-- D1-B2b2a design-only additive accounting guards, applied before any budget data.
CREATE TRIGGER grant_dimension_identity BEFORE UPDATE OF grant_id,dimension,cap ON budget_grant_dim
WHEN NEW.grant_id<>OLD.grant_id OR NEW.dimension<>OLD.dimension OR NEW.cap<>OLD.cap
BEGIN SELECT RAISE(ABORT,'immutable grant dimension'); END;
CREATE TRIGGER grant_dimension_no_delete BEFORE DELETE ON budget_grant_dim
BEGIN SELECT RAISE(ABORT,'immutable grant dimension'); END;
CREATE TRIGGER reservation_dimension_identity BEFORE UPDATE OF reservation_id,dimension,reserved ON budget_reservation_dim
WHEN NEW.reservation_id<>OLD.reservation_id OR NEW.dimension<>OLD.dimension OR NEW.reserved<>OLD.reserved
BEGIN SELECT RAISE(ABORT,'immutable reservation dimension'); END;
CREATE TRIGGER reservation_dimension_no_delete BEFORE DELETE ON budget_reservation_dim
BEGIN SELECT RAISE(ABORT,'immutable reservation dimension'); END;
CREATE TRIGGER reservation_dimension_insert BEFORE INSERT ON budget_reservation_dim
WHEN NOT EXISTS (SELECT 1 FROM budget_reservation r WHERE r.id=NEW.reservation_id AND r.state='reserved' AND r.dispatch_started=0) OR NEW.actual IS NOT NULL
BEGIN SELECT RAISE(ABORT,'invalid initial reservation dimension'); END;
CREATE TRIGGER reservation_actual_write_once BEFORE UPDATE OF actual ON budget_reservation_dim
WHEN NEW.actual IS NOT OLD.actual AND (OLD.actual IS NOT NULL OR NOT EXISTS (SELECT 1 FROM budget_reservation r WHERE r.id=OLD.reservation_id AND r.state='reserved'))
BEGIN SELECT RAISE(ABORT,'immutable measured usage'); END;
CREATE TRIGGER budget_terminal_dimensions BEFORE UPDATE OF state ON budget_reservation
WHEN OLD.state='reserved' AND NEW.state<>'reserved'
BEGIN
  SELECT CASE WHEN (SELECT count(*) FROM budget_reservation_dim d WHERE d.reservation_id=OLD.id AND d.actual IS NOT NULL)<>5
  THEN RAISE(ABORT,'incomplete terminal dimensions') END;
  SELECT CASE WHEN NEW.usage_basis='none' AND EXISTS (SELECT 1 FROM budget_reservation_dim d WHERE d.reservation_id=OLD.id AND d.actual<>0)
  THEN RAISE(ABORT,'unused reservation charged') END;
  SELECT CASE WHEN NEW.usage_basis='conservative_expiry' AND EXISTS (SELECT 1 FROM budget_reservation_dim d WHERE d.reservation_id=OLD.id AND d.actual<>d.reserved)
  THEN RAISE(ABORT,'incorrect expiry charge') END;
  SELECT CASE WHEN NEW.kind='effect' AND NEW.state='settled' AND (NEW.dispatch_started<>1 OR NEW.usage_basis<>'measured')
  THEN RAISE(ABORT,'invalid effect settlement') END;
  SELECT CASE WHEN NEW.kind='effect' AND NEW.state='expired' AND NEW.usage_basis<>CASE WHEN NEW.dispatch_started=1 THEN 'conservative_expiry' ELSE 'none' END
  THEN RAISE(ABORT,'invalid effect expiry') END;
END;
CREATE TRIGGER budget_receipt_state BEFORE INSERT ON budget_receipt
BEGIN
  SELECT CASE WHEN NOT EXISTS (
    SELECT 1 FROM budget_reservation r WHERE r.id=NEW.reservation_id AND (
      (NEW.receipt_kind='terminal' AND r.state<>'reserved' AND r.terminal_hash=NEW.payload_hash) OR
      (NEW.receipt_kind='late_measured' AND r.kind='effect' AND r.state='expired' AND r.dispatch_started=1 AND r.usage_basis='conservative_expiry'
        AND EXISTS(SELECT 1 FROM budget_receipt t WHERE t.reservation_id=r.id AND t.receipt_kind='terminal' AND t.payload_hash=r.terminal_hash))
    )
  ) THEN RAISE(ABORT,'invalid receipt state or hash') END;
END;
