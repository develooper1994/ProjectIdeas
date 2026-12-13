# InvestmentOS — Engineering handoff

[Tasarım rehberi](TASARIM.md)

**2026-12-13 · main · Design only.** [P0-D and P1-D approved](planning/20-design-acceptance.md) under owner delegation. [P2 design](phases/P2-research-runtime/Cards.md) is next. No application, live sources or release. Keep the joint lock for synthetic evidence only. Review the [native restrictions](research/32-joint-native-review.md) before selecting an application lock. Prefer standard facilities, reuse existing packages and justify additional dependencies.

## Historical checkpoints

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

## Earlier external gates (superseded)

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

## 2026-12-12 — COL-001 diagram review and native pilot retry

- [Collection diagrams](specifications/28a-P1-collection-diagrams.md) corrected at commit `86e3d7392dbc5bfd7211b1827cd7bab94c98f6aa`, Git blob `f4ce3fa3c231ecd4c4663441225cd780244c5535`. Author reviewed all seven diagrams against COL-001, 13/15/22/25/27 and separated reservation denial, stale fence/cancellation, rights revocation, repair eligibility, proof commit and metadata-only triggers/receipt feedback. Extracted all seven exact code blocks and matched local transfer FNV-1a checks (non-cryptographic transfer check): a8d1243a, 3a6473cc, 4d152ffd, bf5fa9f8, f138039d, 11167041, 09fe9891. Local actual render could not run: browser navigation returned ERR_BLOCKED_BY_ADMINISTRATOR; npm registry DNS unavailable. No claimed local render pass.
- Read the current corrected native pilot (blob `56067956a586ccbe5f5da1073be88cbd9b8873d3`); it now locates the unique transaction wrapper after the original SQL comment rather than requiring it at byte zero. Actual author-run independent JS SHA-1/SHA-256 reconstruction over all 11 exact GitHub source SQL texts: **11/11 Git blob hashes, 7/7 assembled migration SHA-256 values match** the existing manifest `7005b4b1a17ee673f6bcee48c609fd0b3e24964d`; SHA known-answer abc checks passed, old startswith condition confirmed false. This is byte-integrity verification, not native SQLite execution. No migration or manifest edit.
- One bounded retry/visual verification workflow dispatched on the existing isolated branch `investmentos/native-pilot-np03-20261212` only: workflow commit `72c1ef949393c3b18dca7c4d56635509e013f4ca`, blob `d2c815921a6eb2b9426f8f91ae1801be985e390c`. [Actual run 48974363766](https://github.com/develooper1994/ProjectIdeas/actions/runs/48974363766) has two jobs: NP03 150632241619 (in progress at last observation; exact checkout/assembly step succeeded), collection-diagrams 150632241770 (queued). Both fetch exact main review commit `86e3d7392dbc5bfd7211b1827cd7bab94c98f6aa`, verify file blobs, use free standard public runner, read-only contents and no secrets or deployment. Renderer is pinned official Mermaid CLI container digest `sha256:30a3ca1a8af8632e9aee021e6a39738ff876239c5307f03734e89c5364ff5f38` (documented image https://github.com/mermaid-js/mermaid-cli/pkgs/container/mermaid-cli), offline render network disabled. It must produce seven SVGs with valid XML/viewBox and emit actual hashes. Do not call either job passed until actual log confirms. Existing hourly task should inspect this exact run, preserve outcomes and fix only actual defects. Do not duplicate queued work; leave workflow isolated, no merge to main. Independent review and remaining NP tasks still required. No gate promotion or P2 entry.

## 2026-12-12 — Actual native and diagram verification results

[Verification evidence](research/16-native-and-diagram-verification.md) records both completed successful jobs from [run 48974363766](https://github.com/develooper1994/ProjectIdeas/actions/runs/48974363766). NP03_PARTIAL_PASS: Rust 1.100.1, rusqlite 0.43.0, libsqlite3-sys 0.40.0, linked SQLite 3.54.1; 7/7 native migration fingerprints, 55 user tables, WAL/FULL/FK, upgrade/rollback, reader snapshot, checkpoints and native online backup. Recovered exact [pilot lock](research/evidence/np03-Cargo.lock) rehashed to `6598dc95d246a911796242f8c5f263cf1c0f10e82e30b514f87a66da5a0f72d5`. Mermaid actual 7/7 valid SVG renders, source hashes matched, no visual layout inspection. These replace earlier queued/in-progress status. No rerun unless concrete new defect. Next: remaining NP03 stress and NP01/02/04–08, resolved dependency/security evidence and genuine independent review including COL-F01/F02 reconciliation; keep P1 active and D0-A/P0-D/P1-D blocked until full acceptance. No application implementation or P2 entry.

## Owner instruction — full staged design automation, 2026-12-12

[Execution plan](planning/15-autonomous-design-execution.md) and [live ledger](planning/09-design-closure-ledger.md) now reconcile successful NP03 partial evidence and diagram renders, and explicitly sequence per-phase independent reviews (D-REV-P0 through P7; no later-phase prerequisite for earlier acceptance). Current next task NP04/NP02 actual native Arrow/Parquet/DuckDB compatibility, remaining NP01/03/05–08 and COL-F01/F02 affected brief reconciliation. Existing design-only hourly automation is to continue through all eight verified gates without routine owner prompts. Do not repeat completed NP03 smoke or diagram tests, duplicate CI, fabricate review evidence or start application code. No gate promoted. Stop after verified coding readiness; external review or environment blockers remain explicit.

## 2026-12-12 — Native NP04 candidate dispatched

NP04/NP02 actual isolated candidate probe [run 48988495007](https://github.com/develooper1994/ProjectIdeas/actions/runs/48988495007), workflow commit `14082c683afa90902645a20cebc517d1a31ad6e9`, source commit `4750494768b7960e8d358d29e01b7fffed998a0c`, Cargo.toml blob `27782c50aaa6957264f2b7ecfef24201b01ddbeb`, Rust source blob `1a5e4c30e6f180771998ce681b19f759848be4c3`; frozen physical descriptor blob `fa7da6974f7f2c79054a2f0901c7a72efbf67d57`. Candidate Arrow/Parquet 56.2.1 and bundled DuckDB 1.4.5 (documented Arrow ^56 compatibility, exact resolved family still to verify), Rust 1.100.1. Three synthetic rows cover all 31 fields, nested nulls/lists, Unicode, exact integer/decimal strings and UTC micros; compare Arrow and DuckDB reads of ZSTD and reversed uncompressed files; corrupt footer negative; lock/feature/metadata and byte-digest evidence. Public free runner, 45-minute timeout, 2 build jobs, offline compilation and network-isolated probe. Actual status QUEUED on first inspection; no result or approval inferred. This is a physical compatibility probe, not complete NP04 logical canonical digest or production validation. No duplicate run while queued/in progress; read actual job/log and diagnose if failed.

## 2026-12-12 — COL-001 ownership candidate reconciled

COL-F01/F02 author ownership reconciliation integrated via staged branch `investmentos/col-ownership-reconcile-20261212`, fast-forward main commit `a5695af266c821f51cd9d73a505f4fc38f39fdd1`. Provider contract 13 blob `16da92fdd15bf222c59d45cafbdb00109c574cc7`, quality contract 25 blob `cfda523a5d34a898a884e7f81a5fb74f48a649d7`, brief blob `dfe9ff24df65b3f84435f5e887b982ee053e3df3`, manifest blob `29ea79c3ae8317c1e9b3fb7964a85ff7d476dfc2`. P1-02b/c canonical publication owned by EconData, P1-06c SourceOps request/receipt boundary, P1-06d core-owned evidence modules within current storage crate packaging, SourceOps health only; both root module registrations exclusive claims. No new crate, no dependency from publication to later grade, no storage->SourceOps dependency. Existing P1-06d delivery coordinator and card graph unchanged. Affected contract/brief pins synchronized; 7/7 manifest mutation checks, 8/8 exact staged readback/ownership checks passed; actual implementation tests not run. No gate promoted; independent review must include corrected exact candidate, including previous historical pins as prior evidence only. Native NP04 still subject to actual runner result.

## 2026-12-12 — Native NP04 actual result

Actual NP02/NP04 physical partial pass: [run 48988495007](https://github.com/develooper1994/ProjectIdeas/actions/runs/48988495007), job 150677392877 SUCCESS. Exact Arrow/Parquet 56.2.1, bundled/linked DuckDB 1.4.5; 31 fields x 3 rows, ZSTD and reversed uncompressed, Arrow and DuckDB roundtrip, corrupt footer rejection, byte digest difference; offline build exit 0. [Evidence](research/17-native-arrow-parquet-verification.md). Exact recovered lock SHA-256 `d93820c646f04711cc2887cb8d159c355f66883e21a59a51c43458e40bb0b375` verified. Replaces queued status. NP05 native canonicalization/primitive/schema test and NP04 logical digest/schema rejection remain next; integrated security/license, other NP and independent review still required. No gate promotion. Owner clarification: execute actual work directly rather than treating a reminder or scheduling a task as completion; preserve existing autonomous project mechanism unless explicitly changed by owner.

## 2026-12-12 — Owner-delegated design acceptance

Owner expressly authorized the organiser to perform control and acceptance itself. [ADR-REV-002](planning/16-owner-delegated-design-acceptance.md) and planning tool contract now permit owner-delegated design acceptance, not false independent approval, after complete actual technical evidence and separate skeptical pass. 14/14 abstract review-policy checks (including missing evidence, same-author false independence, no authority and out-of-scope rejection). Affected P0-01b contract and new fixture refs pinned. No gate status changed; NP05, NP04 logical checks and NP01/03/06/07/08 remain next. No human design reviewer wait after technical closure. Independent implementation/release reviews and runtime risk/scientific/security constraints unchanged.

## 2026-12-12 — NP05 native retry success

NP05 native partial pass: first run 48991550424 failed E0277 (digest LowerHex), fixed byte hex conversion; exact original lock verified, actual retry [48991705131](https://github.com/develooper1994/ProjectIdeas/actions/runs/48991705131) SUCCESS, 71/71 Draft 2020-12 cases, JCS/duplicate key/safe integers, decimal, UTC/UUID, three PIT row hashes, offline native build and network-isolated execution. No full NP05 or D0-A approval. [Evidence](research/18-native-canonical-schema-verification.md). Next: NP04 logical digest and remaining NP05 schemas/semantics, NP06, NP03 stress, integrated dependency/advisory/offline evidence. ADR-REV-002 permits actual owner-delegated design acceptance after technical closure. No gate promoted.

## 2026-12-12 — NP03 native stress complete; NP04 logical probe dispatched

NP03 native stress actual [run 48992448171](https://github.com/develooper1994/ProjectIdeas/actions/runs/48992448171) SUCCESS, 256 commits/4 writers, 32 rolled-back savepoints absent, forced busy 150ms, 34 checkpoints, snapshot pin 524 WAL frames, pre/post-commit process death, 258-row backup. Original locked SQLite 3.54.1, exact 11/7 inputs, FK/integrity pass. NP03 design pilot subchecks complete; no production FI or gate acceptance. [Evidence](research/19-native-sqlite-stress-verification.md).

NP04 logical probe actual [run 48992819030](https://github.com/develooper1994/ProjectIdeas/actions/runs/48992819030), isolated workflow commit `ddcbe986c980216f152f1e6b7257394436ea2c59`, source `ae7ad4ae6331ace7d63a341dad46807cd9fac409`, exact descriptor and PIT fixture blobs `fa7da6974f7f2c79054a2f0901c7a72efbf67d57` and `f102ad095be48249cdd6a4bbcda5b0204e88c886`. Probe uses actual fixture rows and full 31 fields, reconstructs canonical JSON from native Arrow/Parquet, verifies known H09 digest under reverse/uncompressed and ZSTD, checks nested list/decimal/micros, mismatched schema, persisted duplicate, invalid row hash, empty and corruption rejection. New lock to retain; actual state IN_PROGRESS at dispatch check, no pass asserted. Earlier physical DuckDB evidence reused. Do not duplicate running job. Review Parquet format version semantics and remaining NP05, NP06, NP01/02/07/08, then owner-delegated gate review. No application code or P2 until accepted.

## 2026-12-12 — NP04/NP06 results and platform portability

Actual NP04 logical [run 48992819030](https://github.com/develooper1994/ProjectIdeas/actions/runs/48992819030) SUCCESS, all 31 fields, canonical H09 digest, differing byte hashes, nested lists/micros/decimal, incompatible descriptor, duplicate and corrupt/empty rejection. [Evidence](research/20-native-parquet-logical-verification.md). Actual NP06 Linux [run 48993472427](https://github.com/develooper1994/ProjectIdeas/actions/runs/48993472427) SUCCESS, host credential authentication, LUKS2 private store/backup reopen, missing-key/plain-directory denial and kernel UID checks; [evidence](research/21-native-linux-security-verification.md). Linux platform probe used OS SQLite 3.45.1, not production candidate; no other OS security certification.

Owner-requested [ADR-PLAT-001](planning/17-rust-first-platform-portability.md) adds full 64-bit and portable-light 32-bit target profiles and OS adapters; no unsupported mandatory DuckDB, no silent fallback. Exact 9-target NP05 portable contract build/run matrix [run 48994267863](https://github.com/develooper1994/ProjectIdeas/actions/runs/48994267863), workflow commit 597e9cb138bad71c946e1a0ed382a92fe2a2deaf, blob 32676685b3e9501f6c992e7f67a617c3bd99447f, exact prior probe commit 4894270255ef00ae8cc9531ce11d6aa0a9d58263, lock SHA-256 324ea3f9e6f550919ccf45d5dc1253569c9074843cac050a2fbe0083aaf7e8d1, exact 6 fixture/schema inputs. Initial state QUEUED, no pass inferred. Native hosts x64/ARM64 Linux/Windows/macOS, Linux i686 multilib, Linux ARMv7 QEMU, Windows i686 WOW64. Portable schema/primitives only, no backend/OS-security or product certification. No duplicate run while pending; inspect actual jobs and fix concrete failures. Native device validation remains for emulated/compatibility paths. P0/P1 mandatory reference evidence, remaining NP05, NP01/02/07/08, and owner-delegated acceptance remain open.

## 2026-12-12 — All nine portable probes and extended NP05 passed; NP07 dispatched

Portable contract execution 9/9 targets, 71/71 per target (639 executions), exact original lock. [Evidence](research/22-portable-contract-verification.md). ARMv7 original matrix failed due host cpufeatures 0.3.2 absent from target-only fetch; complete locked fetch retry [48995099516](https://github.com/develooper1994/ProjectIdeas/actions/runs/48995099516) passed. Six native 64-bit targets, three compatibility/emulated paths; no full backend/platform certification. Extended NP05 [retry 48995201859](https://github.com/develooper1994/ProjectIdeas/actions/runs/48995201859) SUCCESS, capability 10/10, collector 11/11, 24 config keys and exact default hash, 12 explicit config rejection cases, PIT 8 positive/7 negative. Initial 48995022817 failed PIT series selector; corrected probe only, exact lock and fixture unchanged. [Evidence](research/23-extended-native-contract-verification.md).

Actual NP07 [run 48995641508](https://github.com/develooper1994/ProjectIdeas/actions/runs/48995641508), workflow commit 1971a60368e37999dcfcd50be5b8a9ee3b83744c, script commit 6134f13a1f094e9b57acae938908e4f9a652bb3e, script blob b5691659b44476cd97faee2b3c162f6f9de5f47d; review commit 4f2465cfa9278dddf60682e314480241237b832a. Two disjoint jobs: exact four pilot locks/manifest inventory (checksums, licenses, active features and dependency edges; lock-only entries explicit) and cargo-audit 0.23.0 locked against captured actual RustSec DB commit. No advisory ignore or stale DB override; warnings treated as review blockers; capture exact reports and exit codes. Tool installation pinned, public isolated runner, no app or live data. Initial state QUEUED; no audit or license approval inferred. Inventory is not yet complete SPDX/CycloneDX SBOM or native source license attestation. Inspect actual logs, fix concrete failures, then integrated dependency/NP08 reproducibility and delegated P0/P1 acceptance. Do not duplicate queued run or rerun completed portable probes.


**NP07 actual result (2026-12-12):** [run 48995641508](https://github.com/develooper1994/ProjectIdeas/actions/runs/48995641508): inventory job 150700050543 SUCCESS, audit job 150700050799 FAILURE, exit vector [0,1,1,0]. Exact four locks verified; 513 package records (12/257/123/121), RustSec DB `9af89d8dc6de67777f9d58b78106c8add835ea2b` dated 2026-12-11. [Raw structured evidence](research/evidence/np07-audit-inventory.json), commit `3bd4fd99c65738952e60651535d7177bf2ad85d5`, blob `228c0e037cafa156d95a9d4c7843b826bd630a1a`, exact readback. NP03 and NP05 audits clean in this snapshot only. NP04 physical and logical rejected: thrift 0.17.0 RUSTSEC-2026-0435 (patched >=0.23); arrow-data 56.2.1 RUSTSEC-2026-0442 and parquet 56.2.1 RUSTSEC-2026-0595 (common patched family >=57.3.3 within 57, or >=60.2.0); physical also seven zip 6.0.0 advisories (all patched >=9.0.5), both chrono and paste unmaintained warnings. No ignore or exception approved. Historical compatibility results retained, not security approval. Next: inspect official compatible Arrow/Parquet/DuckDB candidate manifests and thrift/zip dependency edges; prefer patched coherent family, or explicitly reviewed optional DuckDB isolation if necessary; rerun affected physical/logical and audit only. Native source license/SBOM and NP08 remain open. No P2 or gate promotion.

## 2026-12-12 · Collection first

Owner order is collection, remaining data layer, then subsequent layers after required acceptance. The [CPI journey](specifications/29-P1-cpi-journey.md) at bb14d90 received a separate agent defect review. Four findings corrected, eight synthetic tests passed. No live calls or gate promotion. See [live ledger](planning/09-design-closure-ledger.md) for remaining native evidence. Use ADR-REV-002 for a distinct delegated review only after prerequisites pass.

## 2026-12-12 · Candidate recheck

After collection corrections at f6228c2 and retry/SEC checks at 1d2700a, the [new four-lock inventory](research/25-candidate-audit.md) records all four audit exits 0, a remaining chrono warning on both storage probes and a matching logical digest. The historical rejected locks are unchanged. Physical verification, security disposition, native inventory, license/SBOM and NP08 remain required before review.

## Subsequent checkpoint · physical candidate executed

[Candidate report](research/25-candidate-audit.md) now includes a constrained physical and logical repeat, four validated Cargo SBOMs and 28 native input groups. The physical executable reported NP04_PHYSICAL_PARTIAL_PASS with DuckDB v2.0.1. Resolve remaining collection findings first if any, then review chrono, third-party source mappings, licensing and integrated dependency evidence and perform clean NP08. No redundant pilot rerun without a changed input or missing acceptance criterion. Collection tests now total 16 after second review at 423f209.

## Collection wire and native source review · 2026-12-12

D-COL-04 at 85b03cf added seven synthetic raw response checks. All 20 CPI and three SEC tests passed. [Native review](research/25-candidate-audit.md) traced 380 bundled third-party files to DuckDB v2.0.1 and identified 26 license/notice inputs. No license or maintenance waiver. Next resolve notice scope and maintenance disposition, and obtain clean NP08 evidence. No live collection or gate transition.

## Clean Linux pilot execution · 2026-12-12

[NP08 results](research/27-clean-offline.md) include all four harnesses and actual pilot executions. All ten Parquet files matched. A changed physical executable digest under a relocated target needs a controlled same-path comparison. Do not repeat all four pilots. See [NP07 notice review](research/26-native-notice-review.md) for the limited warning disposition.

## NP08 repeat · same-layout result

The clean repeat following 4a6b0a7 reproduced the original physical probe executable and three physical Parquet files. [Scope and evidence](research/27-clean-offline.md). The warning disposition expired with this experiment. No additional unreviewed chrono builds. Check D0-A integrated dependencies and affected advisory/license requirements before D-REV-P0. No design gate advanced.

## 2026-12-13 · Joint pilot

[Four pilots, one resolver-3 lock](research/28-combined-resolution.md) after handoff review 9c504a6. All four programs executed, 71 contract cases and ten Parquet hashes matched. No pilot maintenance exception remains active. Keep application handoff on hold. Resolve the missing transport dependency scope and native checks in the live ledger.

## 2026-12-13 · Bounded offline collection v1

Start with [collection handoff](specifications/30-P1-collection-handoff.md). D-COL-05 closes the author-side collection design pass only. SEC-01–12 and PER-01/02 are now explicit. Eligibility assessment follows publication. The test transport is offline and the five-member lock is resolution evidence only. All provider activation, application readiness and delegated gate decisions remain separate. Do not widen the provider list to delay closure.

## 2026-12-13 · Collection design and pilots only

Owner explicitly retained the global design-only rule. [D-COL-06](research/30-collection-decode.md) supplements the [v1 handoff](specifications/30-P1-collection-handoff.md). The bounded synthetic author pass is complete, including the failed generic-decoder controls and corrected pilot results. Distinguish the seven final Rust tests from the earlier three transport tests. The manifest now pins 86 distinct inputs. No source activation or coding authorization. Continue outstanding D0-A work in the ledger without rerunning closed cases absent a new defect.

## 2026-12-13 · D-COL-07 on work

[Corrected SEC and quality evidence](specifications/25-P1-quality-and-source-repair.md) supersedes the 27-case baseline for P1-06d. Reproduce from InvestmentOS with Python 3.11+ and IANA zone data using `python -B -m unittest discover -s fixtures/design/checks -p '*.py'` and `python -B specifications/checks/quality_reference.py` with assertions enabled. The Data owner retains D0-A dependency review, NP08 and subsequent P0/P1 design reviews. No application or source activation.

## 2026-12-13 · D-COL-08 on work

[Review of c9f7536](research/31-collection-acceptance.md) accepts the corrected offline pilot evidence only. COL-R11 remains open under D0-A. No change to P0-D, P1-D or live access.

## 2026-12-13 · D-COL-09 readiness review

[Review](research/33-collection-readiness-review.md) of ea7801f, merged with D-COL-08. COL-R12: Core stage 0/1 and baseline B11 (US-first multi-asset, early option archive) have no card or release mapping, and the v1 provider union has no US market price source; owner decision. COL-R14/R15 SEC size-cap and acceptance-zone rules added to the profile with vectors. The [Windows supplement](research/34-windows-native-supplement.md) adds D0A-L2 (prebuilt NASM objects) to the joint native review; chrono remains open. Remaining items: [closure list](planning/19-collection-design-closure.md).
