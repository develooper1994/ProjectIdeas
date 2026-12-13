# D1-C2 — Fault injection and recovery reconciliation

[← Önceki](25-P1-quality-and-source-repair.md) · [Tasarım rehberi](../TASARIM.md) · [Sonraki →](26-P1-recovery-and-capacity.md)

Status: author design complete, production tests pending. P1-D; implementation target 0.1.0. Refines DL-I01–03/I05/I07–10, STOR-001, specifications 17, 21–23. No new service, native engine approval, application code or disaster-durability claim.

## Test protocol

Run fault cases only in an isolated disposable store with a synthetic source and a supervisor separate from the tested process. Each run starts with a verified committed generation G, request A, receipt A, event A, immutable bytes and an existing authorized snapshot. The candidate request B has a stable scoped idempotency key and digest, and proposes G+1 (or a vector of generations for a group). Freeze expected rows/digests, rights epoch, coverage, stage IDs and file inventory before injecting. Use fresh directories and distinct test IDs; never manipulate production data. For a group, include two datasets, at least one old and one new physical file, an old SnapshotSet and a concurrent capture; for empty/quarantined outcomes use their sealed receipts without a fake manifest. A no-op retry must not fetch a provider.

Instrument named test-only boundaries, no sleeps to infer execution order: each fault point reports reached to the supervisor, which acknowledges or kills the process; fail the test if the hook was not reached. Separate recoverer starts after verified death, acquires exclusive store ownership, performs boot checks, and exports a normalized invariant report. Bound each barrier to 10s and each scenario to 60s for the small fixture; timeout is failed, not skipped. In native acceptance repeat deterministic crash points at least three times, and a seeded 100 interleavings across publish/capture/revocation/GC with two readers, one writer and one GC worker. Record exact build, engine, filesystem, OS, seed, phase, hook, observed durable state, failure, elapsed and peak resources. For power-loss testing, use a separately isolated VM or block-device fault harness with actual storage-ordering failure; killing a process is not equivalent. No destructive operations on an ordinary user disk.

Normalize outcome:
- OLD: G/current vector unchanged; no B terminal receipt, B outbox or committed B coverage; no B published manifest visible; original A snapshot remains exactly readable if rights still allow. Durable unreferenced/staged B bytes may remain, but are not published.
- NEW: exactly G+1/current vector and sealed B receipt, one logical B outbox, B coverage as positively proven, consumed stages, verified durable bytes, original authorized pinned A still exact; replay B returns same historical result and no new fetch/event.
- ABSTAIN: affected snapshot unavailable or unauthorized, safe typed failure, no new output or silent replacement. Never erase an already committed receipt because current evidence becomes unavailable.
- BOTH: commit acknowledgement uncertainty permits only complete OLD or complete NEW, determined by actual durable ledger after restart; no partial or third result. If durable outcome cannot be read, deny further writes for affected domain and return UNAVAILABLE rather than guessing.

Check catalog fingerprints/history, FK/integrity, manifest and receipt seals, all physical references, counts, logical digest, coverage and exact outbox identities. The old/new assertions apply to all members and associated records, not just current pointer.

## Failure matrix (normative acceptance)

| ID | Injection / timing | Expected durable state and externally observable result |
|---|---|---|
| FI-01 | crash during temporary file write | OLD; partial temp is never discoverable as canonical data; reconcile after owner death |
| FI-02 | short write or write ENOSPC | OLD; bounded error UNAVAILABLE, no ack, no busy-loop |
| FI-03 | file fsync returns EIO | OLD; no final install/stage as verified; no ack |
| FI-04 | kill after file fsync, before immutable install | OLD; temp may survive; verify or discard, never trust filename |
| FI-05 | kill after install, before parent directory fsync | OLD; final candidate may or may not exist after actual power loss; no verified stage yet |
| FI-06 | directory fsync fails | OLD; mark candidate unverified until explicit verification/reconciliation |
| FI-07 | kill after successful parent fsync, before stage commit | OLD; orphan candidate protected by installer lock/grace; eventual checked reclamation |
| FI-08 | kill after committed stage before publication | OLD; stage active until fenced resume or proven abandoned; no duplicate receipt |
| FI-09 | stage lease expires or fence changes during staging | OLD; stale worker cannot publish or consume new owner's stage; STALE |
| FI-10 | kill after provisional manifest/file/entitlement links | OLD; all provisional catalog changes rolled back |
| FI-11 | kill after first pointer of two-member group | OLD vector; no partial group, receipt, coverage or event |
| FI-12 | second member CAS mismatch | OLD vector; CONFLICT, deterministic replan only under new authorized expected parent |
| FI-13 | kill after receipt header/proof/checkpoint | OLD; no watermark advance, no terminal receipt or event |
| FI-14 | kill after receipt/group seal or outbox | OLD; no sealed orphan, event or visible member |
| FI-15 | kill after stage consume/request finalize, before commit | OLD; stage restored active; no terminal publication |
| FI-16 | WAL commit returns disk/IO error or worker dies during commit | BOTH; reconcile exact key/digest from fresh connection; no success before certainty |
| FI-17 | kill after commit before ack | NEW; same receipt replays, no refetch |
| FI-18 | response lost and caller repeats key | NEW; exact receipt; one event; same scoped digest only |
| FI-19 | same key, changed payload | existing state unchanged; after authorization CONFLICT |
| FI-20 | outbox delivery succeeded, consumer acknowledgement lost | publication unchanged; retry same event ID; consumer receipt deduplicates atomically with effect |
| FI-21 | crash before consumer transaction commits | consumer effect absent and receipt absent; retry same event |
| FI-22 | source 429/503 or timeout after partial transport | no invented completion; bounded H08 retry; charge actual attempts; prior coverage not advanced |
| FI-23 | unknown retention or rights revoked before publication | OLD; RIGHTS_DENIED; no new persistence beyond previously permitted material; cleanup under current policy |
| FI-24 | corrupted/truncated staged candidate or invalid Parquet footer | OLD; INTEGRITY_FAILURE; quarantine only if permitted |
| FI-25 | digest mismatch on published file before/during read | ABSTAIN; all affected manifests unavailable; pointer unchanged; safe incident |
| FI-26 | manifest/receipt canonical hash or membership mismatch | ABSTAIN; INTEGRITY_FAILURE; no reconstructed or partial replay |
| FI-27 | source coverage hole, later success | new lawful receipt may commit, watermark stays at first missing boundary |
| FI-28 | stale coverage epoch | OLD; CONFLICT, old proof cannot advance current epoch |
| FI-29 | expired pin during query | STALE, no later output; active guard still prevents GC until drain/death |
| FI-30 | revoked rights during query, before output fence | RIGHTS_DENIED; no enqueued page/chunk after committed revocation |
| FI-31 | reader wins output fence before revoker | already enqueued bounded bytes allowed; revoker commits next; no later enqueue |
| FI-32 | concurrent capture between group members | old or new complete vector only; never mixed group |
| FI-33 | GC races active stage, pin, guard, backup hold or current pointer | delete claim denied; bytes retained |
| FI-34 | kill after delete claim before unlink | deletion remains fenced; resume only after reference/hold recheck |
| FI-35 | kill after unlink before directory fsync or before metadata deleted | deleting remains; repeat safe unlink/parent fsync, then commit deleted |
| FI-36 | unlink/fsync fails | unavailable/quarantined deletion incident; no deleted success claim; retry only after review |
| FI-37 | restart with old boot read guards | do not clear until prior process ownership/death established; retain holds on ambiguity |
| FI-38 | metadata schema drift, checksum/history mismatch | fail readiness, no migrations or writes; preserve verified backup/source |
| FI-39 | backup interrupted before completion marker | incomplete backup never eligible for restore; hold remains until terminal cleanup |
| FI-40 | restore has missing/wrong object, manifest or rights evidence | candidate stays offline; current live store untouched; INTEGRITY_FAILURE |
| FI-41 | restore success with pre-restore cursor/lease | old cursor/key/incarnation denied; new authorization and pin required |
| FI-42 | concurrent duplicate dispatch or budget receipt | one fenced claim, one charge, one logical event; actual late usage retained |
| FI-43 | permanent parser failure with raw retention denied | no raw/staging/quarantine bytes; safe bounded diagnostic only |
| FI-44 | process death while migrating 0001–0005 or later | complete prior prefix or complete verified target, exact history/fingerprint; no partial DDL/history |
| FI-45 | disk full during incident/revocation recording | fail affected output/admission closed before releasing authority fence; durable state reconciled before service resumes |
| FI-46 | crash after revocation commit before response | restart sees committed rights/epoch, cancels old eligibility; no old cursor acceptance |

All matrix rows must be implemented in the native adapter test suite before release; fixture-specific event counts, stage expiry and rights predicates derive from the exact current contracts, not a separate alternate state machine.

## Startup and uncertain commit reconciliation

Acquire exclusive process-lifetime owner lock for the local store (same host, service-controlled filesystem). If previous owner or read guards cannot be proven dead, refuse writable startup, do not clear its stages/guards. Check approved engine, profile, migration history/fingerprint and FK; stop for integrity failure. Establish new boot incarnation and load persistent authority/epoch. Never treat a restored authority snapshot as current permission. Boot gate prevents output and collection until required authority reconciliation completes. Expired/revoked capability dispatch is denied; existing measured effects are settled or conservatively expired under budget rules. No blind redispatch.

For uncertain publication, drop the failed connection, read via fresh verified connection under writer/ownership coordination. Verify scoped key + digest and sealed committed receipt/group plus exact manifest and durable event linkage. If committed, preserve and return only after current rights and bytes verification. If valid nonterminal, verify previous transaction did not commit, then claim a new fence and retry staged work only if authorized; re-fetch only if no durable valid staging and source/budget policy permits a new attempt. If catalog cannot determine outcome or evidence is inconsistent, retain all possibly referenced bytes, block affected publication and report safe integrity/availability incident. Never reuse a key with changed logical request.

Reconcile in bounded batches (default 1000 records per batch, no unbounded writer transaction). Active/expired stages with prior dead owner: adopt only through explicit validated new stage under new fence, never mutate historical fence. Verify bytes and authorization before reuse; expired stage is terminal. Unknown bytes are not registered as trusted content: enforce safe regular file, digest/path and provenance; quarantine only under rights. Initial orphan grace 24h from trusted observed install/first-discovery time; if time unknown or regressed, start a new conservative grace. GC under coordinated exclusive per-digest lock plus catalog check; no deletion while another installer can publish an active stage. Before each claim check references and holds; do not infer file rights from bytes or name. A live install retains ownership until stage is committed or explicitly abandoned, or uses a durable installation hold; no install can transition to stage from a deleting candidate. Safe stale temp cleanup uses process ownership and bounded traversal; unknown path/symlink is incident, never followed.

Reconcile deleting file: recheck reference/hold invariant, exclusive lock, idempotent unlink of only expected catalog path, fsync parent, then mark deleted. If expected path already absent, fsync parent and finish only after invariant verification. Any reference unexpectedly present, wrong path or failed fsync => block affected data and record incident; no automatic resurrection. Recovery of quarantined/deleted identity uses specification 23's explicit one-shot authorized operation. No global fallback to latest. If durable metadata cannot record the incident, service refuses new affected writes/outputs; process health reports bounded safe error without claiming persistence; after restart boot requires reconciliation before ready.

Disk guard: admission checks known configured free-space/write-temp budget plus reserved in-flight bytes; no exact threshold claim until D1-C4. Never consume emergency reserve for ordinary ingestion. On ENOSPC/EIO stop new affected writes, cancel staged work at safe boundary, preserve existing catalog/committed files, allow only independently verified, authorized reads if authority and integrity can still be enforced. If revocation or integrity state cannot be persisted, suspend output entirely for that domain. Do not bypass FULL or fsync to recover capacity.

## Actual local evidence and release handoff

[checks/fault_reference.py](checks/fault_reference.py), commit 93ab8b095370012e472b0b011be468dba0bfd7e5, exact locally executed and GitHub read-back blob 1f006050934469a59e208a7f7233e51103909f2d, SHA-256 f5e18b3be88578127c3655273fe4d2bc7f199708a445a79cbae2212f9bfc95f2. Python 3.13.5, SQLite 3.46.1, temporary local WAL/FULL/FK, real subprocess SIGKILL. **12/12** reduced-catalog scenarios passed: temp write, file fsync, install, directory fsync, committed stage, provisional manifest, pointer, receipt, outbox, stage consume, before commit, after commit. Each checked complete old/new rows, stage state, actual retained bytes and FK/integrity. Reproduce from repository root: python ideas/InvestmentOS/specifications/checks/fault_reference.py. Reduced five-table schema and synthetic payloads, not the exact 52-table schema; no group/coverage/rights/power-loss/native Parquet proof. The previously narrated exact-schema crash script was not present on main when checked; do not count it as durable test evidence. Existing exact-schema publication rollback/physical integration and two-thread cursor fence tests remain separate evidence; do not sum overlapping cases as native acceptance. Full FI-01–46 remains release acceptance work, not executed by this author design.

D1-C2 finite design matrix and reference evidence complete. D1-C4 freezes backup/scrub/disk and operational recovery protocols; SR-P1 reviews cross-contract consistency. Approved native engine, independent review, all native fault runs and physical disaster drill still required; no P1 READY.
