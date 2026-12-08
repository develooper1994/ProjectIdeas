-- Design-only schema prototype for D0-B2b. Not an application migration.
-- Writer must enable foreign_keys and validate all five dimension rows atomically.
PRAGMA foreign_keys = ON;
BEGIN IMMEDIATE;
CREATE TABLE auth_principal (
  id TEXT PRIMARY KEY NOT NULL,
  role TEXT NOT NULL CHECK (role IN ('owner','organiser','collector','research_worker','model_gateway','governance_reviewer','ledger_service','model')),
  tenant_id TEXT NOT NULL, user_id TEXT,
  state TEXT NOT NULL CHECK (state IN ('active','revoked')),
  created_at TEXT NOT NULL
) STRICT;
CREATE TABLE auth_grant (
  id TEXT PRIMARY KEY NOT NULL,
  principal_id TEXT NOT NULL REFERENCES auth_principal(id),
  task_id TEXT, tenant_id TEXT NOT NULL, user_id TEXT,
  classification TEXT NOT NULL CHECK (classification IN ('public','internal','personal','restricted')),
  action TEXT NOT NULL CHECK (action IN ('read_public','read_internal','read_personal','collect','persist_raw','persist_normalized','derive','model_input','train','export','manage_source','manage_policy','promote_candidate','run_worker')),
  resource_kind TEXT NOT NULL CHECK (resource_kind IN ('source','dataset','artifact','book','job','tool','model','configuration','candidate')),
  resource_id TEXT NOT NULL, policy_hash TEXT NOT NULL,
  issued_at TEXT NOT NULL, expires_at TEXT NOT NULL CHECK (expires_at > issued_at), revoked_at TEXT,
  parent_allocation_id TEXT UNIQUE REFERENCES budget_reservation(id) DEFERRABLE INITIALLY DEFERRED,
  depth INTEGER NOT NULL CHECK (depth BETWEEN 0 AND 8),
  state TEXT NOT NULL CHECK (state IN ('active','suspended','closed')),
  billing_currency TEXT NOT NULL CHECK (billing_currency GLOB '[A-Z][A-Z][A-Z]'),
  CHECK ((depth=0 AND parent_allocation_id IS NULL) OR (depth>0 AND parent_allocation_id IS NOT NULL))
) STRICT;
CREATE TABLE budget_grant_dim (
  grant_id TEXT NOT NULL REFERENCES auth_grant(id),
  dimension TEXT NOT NULL CHECK (dimension IN ('calls','bytes','runtime_ms','cost_minor','tokens')),
  cap INTEGER NOT NULL CHECK (cap BETWEEN 0 AND 9007199254740991),
  held INTEGER NOT NULL CHECK (held BETWEEN 0 AND cap),
  charged INTEGER NOT NULL CHECK (charged BETWEEN 0 AND 9007199254740991),
  PRIMARY KEY(grant_id, dimension)
) STRICT;
CREATE TABLE budget_reservation (
  id TEXT PRIMARY KEY NOT NULL,
  grant_id TEXT NOT NULL REFERENCES auth_grant(id),
  request_id TEXT NOT NULL, request_hash TEXT NOT NULL,
  kind TEXT NOT NULL CHECK (kind IN ('effect','allocation')),
  state TEXT NOT NULL CHECK (state IN ('reserved','settled','released','expired')),
  created_at TEXT NOT NULL, expires_at TEXT NOT NULL CHECK (expires_at > created_at),
  dispatch_started INTEGER NOT NULL CHECK (dispatch_started IN (0,1)),
  dispatch_fence TEXT, terminal_hash TEXT,
  usage_basis TEXT CHECK (usage_basis IN ('measured','none','conservative_expiry','aggregate_child')),
  UNIQUE(grant_id,request_id),
  CHECK ((dispatch_started=0 AND dispatch_fence IS NULL) OR (dispatch_started=1 AND dispatch_fence IS NOT NULL)),
  CHECK (kind='effect' OR dispatch_started=0),
  CHECK ((state='reserved' AND terminal_hash IS NULL AND usage_basis IS NULL) OR (state<>'reserved' AND terminal_hash IS NOT NULL AND usage_basis IS NOT NULL)),
  CHECK (state<>'released' OR (dispatch_started=0 AND usage_basis='none')),
  CHECK (usage_basis IS NULL OR (kind='allocation' AND usage_basis IN ('none','aggregate_child')) OR (kind='effect' AND usage_basis<>'aggregate_child'))
) STRICT;
CREATE INDEX budget_reservation_due ON budget_reservation(state,expires_at,id);
CREATE TABLE budget_reservation_dim (
  reservation_id TEXT NOT NULL REFERENCES budget_reservation(id),
  dimension TEXT NOT NULL CHECK (dimension IN ('calls','bytes','runtime_ms','cost_minor','tokens')),
  reserved INTEGER NOT NULL CHECK (reserved BETWEEN 0 AND 9007199254740991),
  actual INTEGER CHECK (actual BETWEEN 0 AND 9007199254740991),
  PRIMARY KEY(reservation_id,dimension)
) STRICT;
CREATE TABLE budget_receipt (
  id TEXT PRIMARY KEY NOT NULL, reservation_id TEXT NOT NULL REFERENCES budget_reservation(id),
  receipt_kind TEXT NOT NULL CHECK (receipt_kind IN ('terminal','late_measured')),
  payload_hash TEXT NOT NULL, payload_json TEXT NOT NULL CHECK (json_valid(payload_json)),
  created_at TEXT NOT NULL, UNIQUE(reservation_id,receipt_kind)
) STRICT;
CREATE TABLE budget_incident (
  id TEXT PRIMARY KEY NOT NULL, reservation_id TEXT NOT NULL REFERENCES budget_reservation(id),
  incident_kind TEXT NOT NULL, detail_hash TEXT NOT NULL,
  safe_details TEXT NOT NULL, created_at TEXT NOT NULL, UNIQUE(reservation_id,incident_kind)
) STRICT;
CREATE TABLE budget_late_propagation (
  receipt_id TEXT NOT NULL REFERENCES budget_receipt(id),
  ancestor_grant_id TEXT NOT NULL REFERENCES auth_grant(id),
  dimension TEXT NOT NULL CHECK (dimension IN ('calls','bytes','runtime_ms','cost_minor','tokens')),
  excess INTEGER NOT NULL CHECK (excess BETWEEN 1 AND 9007199254740991),
  PRIMARY KEY(receipt_id,ancestor_grant_id,dimension)
) STRICT;
CREATE TRIGGER auth_grant_parent_insert BEFORE INSERT ON auth_grant
WHEN NEW.parent_allocation_id IS NOT NULL
BEGIN
  SELECT CASE WHEN NOT EXISTS (
    SELECT 1 FROM budget_reservation r JOIN auth_grant g ON g.id=r.grant_id
    WHERE r.id=NEW.parent_allocation_id AND r.kind='allocation' AND r.state='reserved'
      AND g.state='active' AND NEW.depth=g.depth+1 AND NEW.expires_at<=r.expires_at
      AND NEW.issued_at>=r.created_at AND NEW.billing_currency=g.billing_currency
      AND NEW.tenant_id=g.tenant_id AND NEW.user_id IS g.user_id
      AND NEW.classification=g.classification AND NEW.action=g.action
      AND NEW.resource_kind=g.resource_kind AND NEW.resource_id=g.resource_id
      AND NEW.policy_hash=g.policy_hash
  ) THEN RAISE(ABORT,'invalid parent allocation') END;
END;
CREATE TRIGGER auth_grant_identity_immutable BEFORE UPDATE OF id,principal_id,task_id,tenant_id,user_id,classification,action,resource_kind,resource_id,policy_hash,issued_at,expires_at,parent_allocation_id,depth,billing_currency ON auth_grant
BEGIN SELECT RAISE(ABORT,'immutable grant identity'); END;
CREATE TRIGGER budget_receipt_no_update BEFORE UPDATE ON budget_receipt BEGIN SELECT RAISE(ABORT,'immutable receipt'); END;
CREATE TRIGGER budget_receipt_no_delete BEFORE DELETE ON budget_receipt BEGIN SELECT RAISE(ABORT,'immutable receipt'); END;
CREATE TRIGGER budget_incident_no_update BEFORE UPDATE ON budget_incident BEGIN SELECT RAISE(ABORT,'immutable incident'); END;
CREATE TRIGGER budget_incident_no_delete BEFORE DELETE ON budget_incident BEGIN SELECT RAISE(ABORT,'immutable incident'); END;
CREATE TRIGGER budget_late_no_update BEFORE UPDATE ON budget_late_propagation BEGIN SELECT RAISE(ABORT,'immutable propagation'); END;
CREATE TRIGGER budget_late_no_delete BEFORE DELETE ON budget_late_propagation BEGIN SELECT RAISE(ABORT,'immutable propagation'); END;
COMMIT;
