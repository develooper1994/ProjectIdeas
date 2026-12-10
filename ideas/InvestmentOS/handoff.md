# InvestmentOS — Engineering handoff

**Checkpoint:** 2026-12-10, interactive design author work. **Branch:** main. **Active layer:** P1 Data Layer. **Scope:** design, contracts, synthetic reference validation, planning only. No application code. Scheduled automation remains disabled per owner; no 13:00 deadline, do not restart automation.

## Start here

Read [AGENTS.md](AGENTS.md), [live design ledger](planning/09-design-closure-ledger.md), [author review](planning/10-P1-author-self-review.md), [development plan](DevelopmentPlan.md), [card register](planning/card-register.json), [P0](phases/P0-foundation/Cards.md) and [P1](phases/P1-evidence-data/Cards.md). Always inspect latest main. Ledger is authoritative; previous handoff's 0006 integration task is now closed. Latest ledger commit 4207ce10735700bba32a7734abd9ceba0dbde11b (blob 63b3ec6308b48f432cb7ad3901e8d6010df67800).

Owner intent: robust modular Rust-first Data Layer, SQLite reference control plane behind typed storage ports (not a universal ORM), Arrow/Parquet/DuckDB bulk evidence, free-first lawful sources, optional ConfigForge and other integrations. Work exactly one layer at a time; no P2 until actual P1 design exit. Global gates prohibit application implementation. Preserve all previous evidence, no fabricated test/agent or source approval. Commit coherent increments to main, use current SHA, no force.

## Status

| Task | Author status | Evidence |
|---|---|---|
| D1-A1 | DONE | Exact P0/P1/provider wire validation, source/export and PIT contracts |
| D1-B | DONE | Metadata, budget, publication and sealed coverage |
| D1-C1–C4 | DONE | Physical storage, SnapshotSet, fault, quality, backup and maintenance reference design |
| D1-C | DONE | Aggregate |
| SR-P1 | DONE | Nine concrete findings corrected and recorded, author-only |
| D-PLAN-03 (P0/P1 subset) | OPEN | Exact implementation leaves and planning-tool contract; all remain not READY |
| D0-A | BLOCKED | Native dependency/toolchain/lock/SBOM/engine compatibility |
| P0-D, P1-D independent gates | BLOCKED | Actual cold reviewer and required native design evidence |

[Migration reference manifest](specifications/sql/migration-reference-manifest.json), commit d9423c27c475eed16a6e9d88a2ab6eddb69ce1f4: **7 reference migrations, 55 user tables**, 11 SQL input blobs. First six fingerprints unchanged. Seventh SHA-256 6c79d4b31ed8df81f76368bed68fc7d501012388e6bd3ee8a60d59f5fa1d9384; fingerprint 61eeb986619ac714f1472402a485fdc604b17288cb31749f67bf5600656604c2. These are reference SQL designs, not deployed schemas.

## Actual recent evidence

- Previous maintenance integration 39/39 rerun successfully, exact six prefixes and pinned snapshot retirement protection. [spec 26](specifications/26-P1-recovery-and-capacity.md), [oracle](specifications/sql/maintenance_integration_reference.py).
- [Config registry/schema](contracts/v1/config.schema.json) and [spec 27](specifications/27-P1-effective-configuration.md): exact 24 keys, default offline, operator ceiling/task narrowing, independent rights and risk gates, no implicit backend change, immutable root/task config with distinct kind/base root hash, activation+outbox+epoch atomicity. Final resolver 28/28 with real Draft 2020-12, reduced activation 15/15, exact seven-prefix integration 34/34. All exact local tested/read-back blobs pinned in spec/manifest. No real authorization or native engine acceptance.
- [Author review](planning/10-P1-author-self-review.md): 9 findings corrected; 14/14 actual targeted document read-back checks. Old quality, retention/PIT, CAS/replay, pin, budget and config contradictions reconciled. Not independent review.
- Previous fault matrix FI-01–46; actual reduced SIGKILL 12/12, quality 27/27, backup 12/12, reduced maintenance 16/16, exact six-prefix maintenance 39/39; other exact physical/wire/digest checks in ledger. Do not sum repeated runs as new tests.

Reproduce from checkout:
```sh
python ideas/InvestmentOS/specifications/checks/config_reference.py
python ideas/InvestmentOS/specifications/sql/config_activation_reference.py
python ideas/InvestmentOS/specifications/sql/config_integration_reference.py
python ideas/InvestmentOS/specifications/sql/maintenance_integration_reference.py
```

Local environment Python 3.13.5 / SQLite 3.46.1, no cargo/rustc, pyarrow or DuckDB, GitHub DNS exit 2. The exact previous SQL and oracle were still cached in /tmp/investmentos-p1; newer complete reference checkout was constructed in /tmp/iosconfig (do not assume persists for another agent). GitHub connector works; normal authorized Claude checkout should use repo bytes. No credentials committed. Native linked SQLite requirement remains the documented >=3.53.4 profile pending D0-A, not the reference runtime.

## Next finite work

1. D-PLAN-03 P0/P1 subset: decompose existing parent cards into literal executable leaves using [planning model](planning/08-configforge-planning-model.md). Keep stable existing IDs; canonical card-register.json owns IDs, dependencies, parent-child edges, release/product version/status. Every child inherits parent prerequisites, never depends on own parent completion; parent completes after children. Specify exact files, ports, order, named future Rust tests and expected outputs, negative fixtures, rollback/stop conditions, immutable spec refs and reviewer evidence pending. Synchronize phase indexes, release roadmap, development plan and traceability. Validate full expanded DAG (including parent completion edges), version/conditional ordering, product ownership, requirements/tests, no duplicate IDs. D0-A exact dependency versions remain an explicit blocker; no READY. No implementation in ProjectIdeas.
2. Freeze design-only planning-tool input/output and acceptance vectors for index/readiness/brief/trace/release commands; actual code later. Close only P0/P1 subset, not global D-PLAN-03. Existing release scope unchanged. No new services/repos.
3. Native compatibility pilot D0-A: provision approved isolated Rust toolchain and actual library/engine/codec tests, pin exact lock/license/SBOM/advisory record, full canonical and Arrow/Parquet roundtrip. Never substitute Python SQLite for native approval. Separate design-pilot evidence from future release acceptance (full fault, power-loss, real backup, benchmark and permission-gated source tests). Obtain actual independent Data/Architecture/Security reviewer and record findings/evidence; no self-approval. If unavailable, report exact blocker and remain at P1.
4. Only after documented P1 exit advance to P2. D0-C-LIVE and alternate backends remain conditional. Global P0–P7 design gates still prohibit coding. Update this handoff on material checkpoints. No scheduled automation.
