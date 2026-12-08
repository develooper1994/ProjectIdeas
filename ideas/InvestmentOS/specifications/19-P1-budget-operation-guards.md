# D1-B2b1 — Reference SQLite operation binding and clock guards

Design-only subtask of D1-B2b, target InvestmentOS 0.1.0. Implements the physical schema design refinement requested by SR-P0-B, under STOR-001. This is isolated SQL/test evidence, not production application implementation.

## Exact reference layout

Use the previously tested p0-budget-schema.sql as the base of the reference adapter's planned migration 0002, omitting its outer PRAGMA and BEGIN/COMMIT in the packaged runner transaction. Append p0-budget-guards.sql inside the same migration transaction. This additive design assumes an empty pre-release budget schema. Never apply it to a populated existing database without a separate verified backfill and migration plan. Do not rewrite prior released migrations.

- budget_operation_binding(reservation_id PK FK, descriptor_hash, descriptor_json): one immutable row bound to the reservation's server-computed request_hash. The server recomputes the canonical descriptor hash from all authorization-relevant fields under SR02, not a user-supplied digest. Insert reservation, descriptor, all five dimensions and accounting projection in one transaction; verify canonical hash and equality at dispatch, with current grant ancestry, rights, authenticated principal and role conditions.
- budget_grant_clock(grant_id PK FK, last_transition_at): initialize at trusted issue time, update monotonically using trusted clock inside every applicable write transaction. Canonical UTC micros validated before SQL. Clock regression blocks new reserve/allocate/dispatch and is reconciled conservatively per SR03. On dispatch, update clock to actual trusted current time before claiming; SQL guard alone cannot establish clock authenticity or current time.
- reservation identity, terminal state and claimed fence become immutable. Late receipt is separate append-only record. Dispatch requires an effect reservation still reserved, immutable descriptor hash match and clock within [created_at,expires_at). No re-dispatch by fence mutation. Allocation never dispatches.

The service must still enforce complete canonical descriptor schema and hash recomputation, current ancestry, capability and rights, actual time, all five dimensions, state/terminal receipt consistency, usage provenance, atomic outbox and accounting reconciliation. The SQL constraints are defense in depth, not an authorization engine. For example, direct SQL can insert a reserved row without its descriptor or mark a terminal state without a receipt; service transactions and commit-time invariant checks must reject both. No raw SQL access from domain or external callers. D1-B2b2 retains this cross-row integration and exact metadata publication/coverage/receipt tests, including simultaneous transactions and native engine validation separately.

## Verified evidence

Python 3.13.5, SQLite 3.46.1 in-memory isolated database. Exact base SQL Git blob a3e51dd9727a49601d5686fe87eec3759ad1b1fb matched locally. Actual tests: 20/20 checks, including missing binding, descriptor mismatch, nonobject descriptor, immutable descriptor, missing/retrograde clock, dispatch before reservation time, valid dispatch, fence replacement/reset, request mutation, terminal mutation, history delete, exact expiry, invalid initial dispatch, integrity and FK checks. Test artifacts:

- [guard DDL](sql/p0-budget-guards.sql), commit bd6f01b27a1fe4c823ae19a5b1d3f6f71b270998, Git blob 415e9269e827e25d98d4f2ef5764e978939c0a4c, SHA-256 2a38de6805e240ca15a16b83f1c8f0285ae4a1ce9cda72fe4e3f6512184e0ca7.
- [isolated test](sql/test_budget_guards.py), commit e913757af0ab7d12fbe5789b7404524d1772a4e8, Git blob 7c74f977d12ed579c6301669bf8049f68eb83eb5, SHA-256 fcd8bccdd9e199ec3a41b9f7a9e505b4d39949000fc06a27e2367ae75bf6f4b8.

Both exact locally executed files matched GitHub read-back. Run from repository: python ideas/InvestmentOS/specifications/sql/test_budget_guards.py. Test uses symbolic IDs, simplified descriptor and synthetic timestamps, not full wire payloads. No claim of production migration integration, durable WAL concurrency or actual clock/ancestry enforcement; SQLite version is below DEP-002 minimum. No second backend tested. The contract-level behavior applies to all future adapters; SQL DDL is reference-specific.

D1-B2b1 DONE as finite author design evidence. D1-B2b2 remains open; independent security/engineering review and actual product implementation acceptance unchanged.
