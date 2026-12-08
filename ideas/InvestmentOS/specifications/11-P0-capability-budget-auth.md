# P0/P1 — Capability, budget and authentication closure draft

Status: proposed D0-B design evidence, 2026-12-08. Independent security review, dependency pilot and runtime acceptance remain open. No application code. Read S00, H01–H10, DEP-002, SRC-001 and the P0 schema/fixtures.

## SEC-01 — identity and authority

Principal types: local_user, service, worker, model (untrusted proposer), reviewer. Authenticate before resolving resource existence. A model is never an authentication authority or holder of an admin credential. Worker credentials are short-lived, task-bound and revocable; task results cannot extend credentials. Local Unix socket authenticates peer OS UID and applies application scope; local HTTP loopback still requires an application session. No trust merely because traffic originates on localhost. Remote mode disabled by default; separately reviewed OAuth/tunnel and scopes in P6-D. No credentials in URLs, prompts, subprocess args, repository or logs.

Opaque random session/worker tokens: 32 bytes cryptographic randomness, base64url without padding; server stores SHA-256 of high-entropy token, not token plaintext; constant-time digest comparison. Token grant ID is not bearer credential. Default user session absolute lifetime 8h, inactivity 30min, worker lifetime bounded by job deadline and at most 15min; renewal requires authenticated principal and fresh policy check, never model self-issuance. These are proposed configuration defaults subject to independent review. Scope binds tenant, user, classification, principal, task, operation and exact resource. No wildcard. A service principal can act only within the user's delegated scope. Reject unknown principal/disabled session/revoked grant. Use UTC wall time for durable timestamps and monotonic time for in-process timeouts; after clock rollback/synchronization uncertainty block new privileged actions until clock is trusted. On restart re-evaluate expiry and rights, not stale cached grants.

Secret/key storage via OS keyring or encrypted local key store, private directory 0700, secret file 0600; no plaintext fallback. Separate keys for session, cursor, private encryption and backup. Cursor token cannot grant authorization. Key rotation: issue with active key, retain previous verification key only until outstanding token TTL, revoke compromised key immediately; record key ID/version, never secret. Encryption implementation and recovery procedure must be selected and reviewed before P5-D. No private ledger created without approved encrypted storage.

## SEC-02 — operation matrix

All actions require matching resource, current policy, scope, live grant and budget; rights checks intersect all upstream rights. "Propose" is not perform; no right implied by another.

| Action | Authorized executor | Additional check |
|---|---|---|
| read_public/internal/personal | scoped user/service | artifact access, classification, current lineage rights; personal model export denied default |
| collect | source worker | approved source/dataset and collect rights, host allowlist, limiter, transient processing permission |
| persist_raw / persist_normalized | storage worker | operation-specific retention rights BEFORE staging; lineage, quota |
| derive | deterministic tool / approved worker | derive rights on each input, versioned formula/method |
| model_input / train | separately scoped worker | distinct rights; training not implied by inference; external transfer/third-party rights when applicable |
| export | Edge user/service | publish/redistribute/cross-border/third-party rights as applicable; private export explicit authorization |
| manage_source | authorized user/governance service | source approval/terms change audit; model cannot approve own source |
| manage_policy | authorized user/security service | hard invariants and effective version; no model authority |
| promote_candidate | independent authorized reviewer | sealed evidence, review and capability gate, not candidate author |
| run_worker | scoped scheduler | approved tool/version, sandbox, resource and data rights |

Rights unknown/expired/revoked -> RIGHTS_DENIED before corresponding side effect. Any denial has safe error and trace ID, no secret-bearing diagnostic; no network, staging or external call for denied operation. A read right must be resolved explicitly: current schema requires follow-up D1-A to define local retrieval vs transient processing, cache and export rights; until then deny when not proven. Do not reinterpret source copyright as grant.

## SEC-03 — transactional budget

Dimensions: calls, bytes, runtime_ms, cost_minor, tokens, independently capped nonnegative safe integers <= 9007199254740991. Cost currency must be explicit on budget account, default USD minor units (cents), no conversion or cross-currency aggregation without approved rate. Enforce checked arithmetic; no rounding down actual usage. Each root budget has limit L, consumed C, outstanding reservations R, delegated outstanding D, free F = L-C-R-D. All dimensions must satisfy F>=0 under normal execution. Child delegation is allocation, not actual usage; parent D increases by child cap and child owns its own L. Child settle/close returns unused cap and transfers actual consumed to parent exactly once; no double-count of child work. Maximum task depth/count separately controlled by runtime. All state changes are serialized in one metadata DB writer transaction; no network inside transaction. SQLite BEGIN IMMEDIATE may return BUSY; retry bounded under existing H08/queue limits, never execute before reservation commit (SQLite transaction docs https://www.sqlite.org/lang_transaction.html, checked 2026-12-08).

Tables (design; exact migration pending D1-B): budget_account(id, parent_id?, grant_id, currency, limit_vector, consumed_vector, reserved_vector, delegated_vector, state, generation); budget_reservation(id, account_id, request_id UNIQUE, request_hash, reserved_vector, actual_vector?, state, expires_at, dispatch_state, fencing_token); budget_event(id, account_id, reservation_id?, event_kind, vector, trace_id, occurred_at, prior_generation, generation). Vectors are five checked integer columns each, not floating JSON counters. State and event write atomically. Unique request ID and immutable request hash provide replay idempotency.

Reserve transaction: load account/grant/policy/rights, validate action, compute F in each dimension, compare request <=F, add reservation vector, insert reservation and event, CAS generation, commit; return receipt. Duplicate same hash returns original receipt, changed hash -> CONFLICT. If insufficient any dimension -> BUDGET_EXHAUSTED, no mutation except denial audit. Dispatch after commit via durable lease/fencing and provider idempotency where supported. Mark dispatch_started before external side effect; unknown provider status never blindly retry. Cancel/expire an undispatched reservation releases full amount once. A dispatched reservation is not released merely because lease expires: retain its maximum exposure, reconcile provider actual usage/status; if unknown and non-recoverable, conservatively charge reserved amount and mark uncertain. Never convert unknown spend into free balance. Settlement: atomically subtract reserved from R, add actual <= reserved to C, release difference, record actual and terminal state. Repeat exact settlement idempotent; divergent repeat conflict and incident. If actual exceeds reserved, record actual untruncated, freeze account and ancestors, record overrun incident and stop new dispatch; negative free is explicitly exceptional, not normal. Reconcile actual usage before reopening by independent authorized review; no auto expansion. Child account close with outstanding R/D denied; close transfers C once and removes allocated D. A late actual correction after conservative charge is a compensating audited event, not history rewrite; no increase in available budget without authorized reconciliation.

## SEC-04 — acceptance vector additions

Independent synthetic scenarios with all other dimensions zero and a fixed currency:
- BUD-04: root limit 10, delegate child cap 6 -> root free 4; child reserves 4, settles 3 -> child free 3; close child -> root consumed 3, free 7, delegated 0. Root actual 3, not 6 or 9.
- BUD-05: root limit 2, reserve 2, dispatched then lease expires, outcome unknown -> free 0; second request denied; reconcile conservatively to consumed 2, free 0. No repeat external call.
- BUD-06: root limit 2, reserve 2, never dispatched, expire -> free 2; repeat expiry no change.
- BUD-07: root limit 2, reserve 2, actual 3 -> consumed 3, state FROZEN, overrun 1, no further calls; actual not truncated to 2.
- BUD-08: root limit 2, reserve request A for 1 twice same hash -> outstanding 1, free 1; changed hash conflict; settle 1 twice exact -> consumed 1, outstanding 0.
- SEC-01: valid grant ID without bearer authentication -> UNAUTHENTICATED; no resource lookup leakage.
- SEC-02: same token/task but different tenant or resource -> FORBIDDEN; unknown source rights -> RIGHTS_DENIED, zero side effects.
- SEC-03: cancellation races dispatch: if cancellation commits first, dispatch denied; if dispatch commits first, reserve held until reconciliation. Never both release and dispatch.
- SEC-04: old worker fencing token after replacement -> cannot publish result or dispatch; known external effects still reconciled against original reservation.
- SEC-05: revoked upstream source with previously cached derived report -> deny export/read as required by current rights; do not mutate immutable historical audit.
- SEC-06: expired/rotated token, clock uncertainty, unavailable private key, missing authorization all fail closed.

Run cargo test --locked -p investmentos-policy after dependency and design freeze. Require concurrent reservation fixture using actual approved engine, crash/replay/dispatch mock, independent security review, and threat-model evidence. Oracle-only arithmetic checks do not prove transaction isolation or network behavior. D0-B remains PARTIAL.
