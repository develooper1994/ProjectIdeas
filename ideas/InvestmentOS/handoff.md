# InvestmentOS — Engineering handoff

**Checkpoint:** 2026-12-10. **Branch:** main. **Active layer:** P1 Data Layer. **Scope:** design and reference verification only. **No application code or P2 entry before required gates.** Owner removed the 13:00 deadline and re-enabled autonomous hourly execution on 2026-12-12.

## Read first

[AGENTS.md](AGENTS.md), [live design ledger](planning/09-design-closure-ledger.md), [author review](planning/10-P1-author-self-review.md), [decision index](planning/13-P0-P1-decision-index.md), [development plan](DevelopmentPlan.md), [canonical card register](planning/card-register.json), [leaf briefs](planning/11-P0-P1-leaf-briefs.md), [pinned manifest](planning/p0-p1-brief-manifest.json) and [planning-tool contract](planning/12-planning-tool-contract.md). Always inspect latest main; ledger is authoritative. Current ledger commit 58a7f521f363041b002c2b6cbd87f4a5e7d3057b, blob 230888a7520b039b0212c4460bf9baf9c3f94fec.

Owner intent: modular robust Rust-first Data Layer; SQLite reference control plane behind typed storage ports, not universal ORM; immutable CAS/Arrow/Parquet/DuckDB bulk evidence; free-first lawful sources; optional ConfigForge and other integrations. One layer at a time. Do not repeat closed work without concrete defects. Do not invent tests, permissions, native versions or reviewers. Commit coherent increments to main, no force.

## Status at handoff

| Task | Author status | Evidence |
|---|---|---|
| D1-A1 | DONE | Exact P0/P1/provider wire validation, source/export and PIT contracts |
| D1-B | DONE | Metadata, budget, publication and sealed coverage |
| D1-C1–C4, D1-C | DONE | Physical storage, SnapshotSet, fault, quality, backup and maintenance reference design |
| SR-P1 | DONE | Nine concrete findings corrected, author-only |
| D-PLAN-03-P01 | DONE | P0/P1 candidate leaves, decision index, planning tools and synchronized graph |
| D0-A | BLOCKED | Native compatibility pilot, exact dependency lock/SBOM/advisories |
| P0-D/P1-D independent gate | BLOCKED | Genuine cold review and required native design evidence |
| D-PLAN-03 global, P2–P7 | OPEN backlog | Not active; do not advance before P1 exit |

All finite unblocked P0/P1 author tasks complete. No core design gate promoted to VERIFIED; 0 READY implementation cards. Actual source activation, alternate engines and parked P0-05 remain conditional.

## Verified evidence

- [Migration reference manifest](specifications/sql/migration-reference-manifest.json), commit d9423c27c475eed16a6e9d88a2ab6eddb69ce1f4: seven reference migrations, 55 user tables, eleven exact SQL input blobs. First six fingerprints unchanged. Seventh SHA-256 6c79d4b31ed8df81f76368bed68fc7d501012388e6bd3ee8a60d59f5fa1d9384; fingerprint 61eeb986619ac714f1472402a485fdc604b17288cb31749f67bf5600656604c2. Reference SQLite, not deployed schema.
- [Config contract](specifications/27-P1-effective-configuration.md): final resolver 28/28 actual standard-validator checks, 15/15 reduced activation checks, 34/34 exact full-schema integration checks. Distinct root/task identity even same scope/empty task; operator ceiling, task narrowing and atomic root/event/epoch. Previous six-prefix maintenance 39/39 rerun (regression, not new unique cases).
- [SR-P1](planning/10-P1-author-self-review.md): nine findings and 14/14 current document consistency checks. Earlier wire, publication, physical, fault, quality and recovery evidence retained in ledger.
- P0/P1 planning: 28 mandatory leaf briefs + parked P0-05, 90 IDs (62 parents + 28 subcards), 17/17 actual graph/abstract-readiness checks, 13/13 synchronized-view and pin checks. 61 unique input blobs pinned; 319 leaf-reference entries and 151 allowed-file entries. Graph has no cycles, missing edges, version or conditional dependency violation; 0 READY. Register blob 7978583741208cd9f0bbe497f60d8bdfac0ae98d; leaf brief blob e9746601dcbf6d96418aa2a8dc51a1bf34e14a48; manifest blob 88d30babc5cf05231165299d57ee9eedd7403694. Manifest brief_anchor is a logical lowercase card ID selector for the heading beginning with that card ID, not a generated HTML URL fragment. Future planning-tool commands are design specifications, not implemented tools. Native expected-output refs, lock and review refs are deliberately empty until actual evidence.

Reference commands from authorized checkout:

```sh
python ideas/InvestmentOS/specifications/checks/config_reference.py
python ideas/InvestmentOS/specifications/sql/config_activation_reference.py
python ideas/InvestmentOS/specifications/sql/config_integration_reference.py
python ideas/InvestmentOS/specifications/sql/maintenance_integration_reference.py
```

Current session environment verified Python 3.13.5/SQLite 3.46.1, no cargo/rustc, pyarrow or DuckDB; GitHub DNS lookup failed (exit 2). GitHub connector read/write works. Previously cached exact SQL was found in /tmp/investmentos-p1 and copied into /tmp/iosconfig; do not assume another agent has those files. A normal authorized checkout should use actual repository bytes.

## Next tasks — external gates only

1. **D0-A native compatibility pilot:** obtain an approved isolated Rust environment with dependency access. Read [DEP-001/002](research/03-dependency-security.md), S00, STOR-001, H01–H10 and exact physical schema. Test actual linked SQLite minimum specified in DEP-002, WAL/FULL/FK, native driver/Arrow/Parquet/DuckDB interoperability, exact canonicalization/decimal/UTC roundtrip and OS key/encryption compatibility. Pin actual compatible versions, feature matrix, dependency lock, license/SBOM and advisory evidence. This is a narrow isolated design pilot, not application implementation. Do not substitute Python SQLite or unverified candidate versions. Reconcile any actual incompatibility and update only affected specs/fixtures/pins.
2. **Independent cold review:** actual distinct Architecture/Data/Security reviewer(s) review P0/P1 contracts, source-rights/authority, storage/temporal invariants, fault/backup design, 28 candidate briefs, native pilot evidence and decision index. Record reviewer identity, exact immutable evidence, findings, disposition and actual decision. Author self-review is not independent approval. No fabricated subagent or signed-off status.
3. Record actual P0-D/P1-D acceptance only after required evidence. If either gate remains blocked, stay at P1. After documented P1 exit, next active layer is P2; global P0-D–P7-D design gates still prohibit app coding until all pass. Future native production fault/recovery, authority concurrency, encrypted backup, full benchmark and lawful source tests are separate implementation/release gates.

Do not reopen P1 merely to keep busy. Do not implement app, deploy, trade or buy data; use the owner-authorized hourly task. Continue only when concrete blocker evidence becomes available; update handoff on material changes.

## Latest native-pilot preflight checkpoint (2026-12-10)

[Native execution handoff](research/08-native-pilot-execution.md) adds the finite NP01–08 acceptance protocol and exact preflight evidence for D0-A; it does not introduce new design tasks. Run `python ideas/InvestmentOS/specifications/checks/native_preflight.py` on the authorized provisioned host. Actual current-session exit 2, Rust toolchain unavailable, failed DNS for package/GitHub endpoints, Python SQLite 3.46.1 only. Exact executed script Git blob dc00b9a84efc11ff728fe1ce4a2fa903ba53b84b, commit 54c1bfa42ffe3483b0a8fcdb513745ee1cd5a7d2. No native pilot or independent reviewer was available. Existing 28 briefs and seven migration prefixes unchanged. Do not rerun this preflight in the unchanged blocked environment. Next material work requires a provisioned isolated Rust host and genuine independent review; hourly autonomous task authorized, no P2 entry and no application code.

## 2026-12-12 — New native execution route

The local environment still has no Rust/Cargo or approved package cache; package endpoint DNS remains unavailable. Instead of repeating the same preflight, prepare and execute a bounded, disposable NP03 SQLite/Rust probe using the public repository's free standard GitHub-hosted Ubuntu runner. This is a narrow exception to the earlier no-new-CI execution aid, solely on an isolated test branch; do not merge the workflow to main or schedule it. No account data, secrets, external source acquisition, paid runner, application code or deployment. The user requested completion of missing work; the historical disabled-task instruction is superseded by the owner amendment below.

- [Pilot script](specifications/checks/native_sqlite_pilot.py), commit 9eda1a5d83003f987af741dabc86c3f3cc45e3a5, exact local/read-back Git blob b94da499e703c152bcf3aed918384526ff707bdf, SHA-256 edcf66b4c58e10d52883578ac3536ff1bdb6b074e873719d6e9c54bfe015fa02. Actual local Python syntax and synthetic fingerprint decoding passed. Native source and actual 11-blob assembly have not yet executed in this turn. The script verifies every input blob and seven assembled migration hashes before creating a disposable Rust workspace, resolves the candidate rusqlite 0.43.0 bundled/backup with provisional default-features=false, prints the actual resolved lock, builds with locked offline Cargo after fetch, checks runtime SQLite >=3.53.4, seven prefixes/55 tables, transactional upgrade/rollback, reader snapshot, WAL checkpoints and native online backup. Native fingerprints compared without changing the reference manifest. A result labeled NP03_PARTIAL_PASS is not full stress, security, dependency, or release conformance.
- Isolated branch `investmentos/native-pilot-np03-20261212`, workflow commit a49eec5c605b6484e2b0d9845893eae3db1d4280, workflow blob cd44e6a1f6128ac0014fe245a95761e3a9e9efbe. [Actual workflow run 48948522379](https://github.com/develooper1994/ProjectIdeas/actions/runs/48948522379), job 150549966826: queued at last observation. Exact candidate Rust 1.100.1, Ubuntu 24.04, 15-minute timeout, contents read-only, no secrets or third-party action. Trigger limited to workflow-file changes on this single branch, no schedule. Do not rerun blindly; inspect actual job result/log. On success preserve linked SQLite source ID, all prefix comparisons, actual lock and logs; on failure record exact error and make bounded fixes. Keep workflow isolated; do not leave it merged to main. Remaining NP01/02/04–08 and genuine independent review remain open.

The author-complete P1 checkpoint is unchanged. D0-A and P0/P1-D remain blocked pending actual native and review evidence. No gate promoted.

## Owner amendment — 2026-12-12

Full automation requested. The existing ChatGPT task was updated and independently read back as enabled/active, recurring hourly. Its next scheduled occurrence was reported as 2026-12-12 11:41:24 Europe/Istanbul. First new scheduled execution has not yet been verified. The isolated NP03 GitHub Actions run 48948522379 remains queued at last observation. Monitor and process the actual result; do not duplicate queued work. Preserve one active design layer, real native/independent review requirements, current SHA/commit read-back, coherent English artifacts, exact task/card acceptance and global coding-start gates. Continue all mandatory core design work autonomously, keep this handoff synchronized, and pause on verified coding readiness. No unnecessary status messages; report only material results or indispensable external action. No guarantee of an independent reviewer or runner availability; never falsify either.

## 2026-12-12 — Collection orchestration owner clarification

[COL-001](specifications/28-P1-collection-orchestration.md) (commit `20ed7b05991ec5204cc77812e9888fb856f41c3c`, exact read-back blob `584df4e498cf986a0c2dea6590aa2e2cc1b98298`) records the bounded P1 architecture refinement: discovery/profile filters vs authoritative binding, acquisition modes, deterministic eligible selection and fallback, request/receipt/recovery, ownership, fault controls and existing-leaf mapping. 31/31 reduced synthetic author-oracle cases matched; not production/network/native or independent review. COL-F01/F02 identify publication/quality ownership ambiguity in 13 and P1-06d against SRC-004 and the responsibility architecture; reconcile exact package/allowed-file/brief/pin changes only for affected leaves before READY. No new gate, implementation card, source activation, scheduler or P2+ entry. Existing card register and pinned manifest unchanged; independent review must include this delta.

Native NP03 status correction: [actual isolated run 48948522379](https://github.com/develooper1994/ProjectIdeas/actions/runs/48948522379), job 150549966826, completed FAILURE. Git checkout and Rust 1.100.1 installation succeeded; Python pilot stopped before native build at `native_sqlite_pilot.py`, line 108, `assert parts[0].startswith(p) and parts[0].endswith(b'COMMIT;\n')`, AssertionError, exit 1 (2026-12-12 08:07:30 UTC). This is a migration assembly precondition failure, not a native SQLite incompatibility finding. Inspect exact SQL bytes/prefix/suffix and pilot assembly against pinned migration manifest; correct only the pilot if warranted, verify exact assembly and all input digests before a bounded rerun on isolated branch. Do not weaken digest/compatibility checks or edit approved migration bytes to make the probe pass. No rerun started in this pass; do not duplicate existing automation. D0-A and P0/P1-D remain blocked.

Visual companion: [COL-001 collection diagrams](specifications/28a-P1-collection-diagrams.md) adds seven editable Mermaid projections of the existing design. Parent COL-001 blob, exact contracts and pinned briefs unchanged; diagrams are explanatory, not new gate evidence. Rendering not independently tested.
