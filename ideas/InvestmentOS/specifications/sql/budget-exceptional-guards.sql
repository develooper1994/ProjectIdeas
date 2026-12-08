-- Design-only additive DDL, reference backend. Empty pre-release schema only.
CREATE TABLE budget_accounting_state(
 grant_id TEXT PRIMARY KEY NOT NULL REFERENCES auth_grant(id),
 status TEXT NOT NULL CHECK(status IN ('valid','blocked','invalid')),
 generation INTEGER NOT NULL CHECK(generation>0),
 reason_code TEXT,
 last_receipt_id TEXT REFERENCES budget_receipt(id),
 CHECK((status='valid' AND reason_code IS NULL) OR (status<>'valid' AND reason_code IS NOT NULL))
) STRICT;
CREATE TABLE budget_late_dim(
 receipt_id TEXT NOT NULL REFERENCES budget_receipt(id),
 dimension TEXT NOT NULL CHECK(dimension IN ('calls','bytes','runtime_ms','cost_minor','tokens')),
 measured INTEGER NOT NULL CHECK(measured BETWEEN 0 AND 9007199254740991),
 excess INTEGER NOT NULL CHECK(excess BETWEEN 0 AND measured),
 PRIMARY KEY(receipt_id,dimension)
) STRICT;
CREATE TABLE budget_overflow_evidence(
 receipt_id TEXT NOT NULL REFERENCES budget_receipt(id),
 grant_id TEXT NOT NULL REFERENCES auth_grant(id),
 dimension TEXT NOT NULL CHECK(dimension IN ('calls','bytes','runtime_ms','cost_minor','tokens')),
 exact_total TEXT NOT NULL CHECK(length(exact_total)>=16 AND exact_total NOT GLOB '*[^0-9]*' AND substr(exact_total,1,1)<>'0' AND (length(exact_total)>16 OR exact_total>'9007199254740991')),
 PRIMARY KEY(receipt_id,grant_id,dimension)
) STRICT;
CREATE TRIGGER accounting_state_forward BEFORE UPDATE ON budget_accounting_state
WHEN NEW.grant_id<>OLD.grant_id OR NEW.generation<>OLD.generation+1
 OR (OLD.status='invalid' AND NEW.status<>'invalid') OR (OLD.status='blocked' AND NEW.status='valid')
BEGIN SELECT RAISE(ABORT,'invalid accounting transition'); END;
CREATE TRIGGER accounting_state_no_delete BEFORE DELETE ON budget_accounting_state
BEGIN SELECT RAISE(ABORT,'accounting history'); END;
CREATE TRIGGER late_dim_insert BEFORE INSERT ON budget_late_dim
WHEN NOT EXISTS (
 SELECT 1 FROM budget_receipt r JOIN budget_reservation_dim d ON d.reservation_id=r.reservation_id AND d.dimension=NEW.dimension
 WHERE r.id=NEW.receipt_id AND r.receipt_kind='late_measured' AND d.actual IS NOT NULL AND NEW.excess=max(0,NEW.measured-d.actual)
)
BEGIN SELECT RAISE(ABORT,'invalid late excess'); END;
CREATE TRIGGER late_dim_no_update BEFORE UPDATE ON budget_late_dim BEGIN SELECT RAISE(ABORT,'immutable late dimension'); END;
CREATE TRIGGER late_dim_no_delete BEFORE DELETE ON budget_late_dim BEGIN SELECT RAISE(ABORT,'immutable late dimension'); END;
CREATE TRIGGER overflow_no_update BEFORE UPDATE ON budget_overflow_evidence BEGIN SELECT RAISE(ABORT,'immutable overflow evidence'); END;
CREATE TRIGGER overflow_no_delete BEFORE DELETE ON budget_overflow_evidence BEGIN SELECT RAISE(ABORT,'immutable overflow evidence'); END;
