# NP03 native SQLite concurrency and process-death verification

Date: 2026-12-12. Actual isolated author-side design compatibility evidence; no product implementation or release approval. Extends [NP03 baseline evidence](16-native-and-diagram-verification.md).

## Execution and immutable inputs

[Run 48992448171](https://github.com/develooper1994/ProjectIdeas/actions/runs/48992448171), [job 150689882159](https://github.com/develooper1994/ProjectIdeas/actions/runs/48992448171/job/150689882159), SUCCESS. Isolated workflow commit `307af5823a856fb8b408a21e202afb120212915b`, blob `7e249a620fd6c4695220c91df63aeeaa2a244445`; probe commit `a8ec0006f57b2b0f24a8a487ef102ccfe400c376`; exact review commit `94c2e4e0650d65c709bb688fa57ef84ad4d69a07`. Probe Cargo.toml blob `2bf1c6cf7c76f2c4e58ed2bb262d827599de0524`, source blob `ce02052315ca3af738e396cc4cc2770905409660`, original [lock](evidence/np03-Cargo.lock) blob `4ace5f12b78572bd76937748e17af7e1fa50c675`, SHA-256 `6598dc95d246a911796242f8c5f263cf1c0f10e82e30b514f87a66da5a0f72d5` verified by runner before build. Exact original migration assembly checked all 11 source blobs and seven migration digests; all seven migration rows and 55 tables verified on actual linked SQLite. Rust 1.100.1, bundled SQLite 3.54.1, same source ID as baseline. Offline locked compilation; executable in a network-isolated namespace, timeout 120s. Build wall 18.28s; GNU time max RSS 343820 KiB (not combined process memory or production benchmark).

## Observed results

```text
NP03_STRESS_INPUT_VERIFIED 11 blobs 7 migrations
NP03_STRESS_LINKED 3.54.1 2026-10-16 14:45:20 555e07ef33f69a0957d24d8e555b702464a131d6f1607f4c3c1e4551e8e6ca76
NP03_BUSY_TIMEOUT_PASS elapsed_ms=150
NP03_CONCURRENT_WAL_PASS committed=256 rollback_absent=32 checkpoint_attempts=34 busy_retries=0 pinned_wal_frames=524
NP03_PROCESS_DEATH_PASS precommit_absent postcommit_present
NP03_STRESS_BACKUP_PASS rows=258
NP03_NATIVE_STRESS_PASS
```

- Forced competing writer held a real lock; actual SQLITE_BUSY after 150 ms, no leaked transaction, successful admission after rollback.
- Four threads each committed 64 distinct rows using bounded admission; 32 speculative savepoint writes rolled back, no leaked speculative row. No busy retry was needed in this concurrent loop (forced busy test separate). Active reader retained original snapshot throughout. 34 passive checkpoints observed, reader pinned 524 WAL frames at final passive check, truncate succeeded after reader ended.
- Separate child processes killed after explicit pre-commit and post-commit barriers; uncommitted insert absent, committed insert present after reopening. Full migrated schema, FK and integrity checks passed at each cut.
- Quiescent native online backup matched exact sorted source IDs (258 rows) and integrity/schema checks.

## Acceptance limits and next action

NP03 design-time native compatibility/stress subchecks pass for this selected lock and single Linux reference environment together with earlier exact 7/7 migration fingerprint/upgrade/rollback evidence. Mark NP03 pilot complete at author technical-check level only; not D0-A approval, full application fault injection (FI-01–46), arbitrary power-loss, exhaustive concurrency, backup rights/encryption workflow, or production capacity benchmark. Writer admission stress was multi-threaded, while process-death cases used separate processes. All later implementation acceptance requirements remain. Remaining NP04 logical digest and schema rejection, NP05 additional schemas/semantic fixtures, NP06, NP01/02 integrated review, NP07 and NP08 still require evidence. ADR-REV-002 governs eventual owner-delegated design gate acceptance. No gate promoted.
