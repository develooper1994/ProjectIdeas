# P7 — Controlled evolution and independent governance

Status: PLANNED — specifications only; implementation prohibited until global and phase design gates close. Read [baseline](../../planning/00-baseline.md), [contract book](../../planning/03-contract-book.md), [MasterPlan](../../MasterPlan.md), [AGENTS](../../AGENTS.md), [technical specification](../../specifications/06-operations-and-evolution.md).

Goal: Bounded improvement of models, tools, sources and strategies without self-issued permissions.

Traceability: R10,R12,R15; T08,T09,T15,T19; MasterPlan §12,§21; Research §15.

## Card index

| Card | Owner | Dependencies | Title |
|---|---|---|---|
| P7-D | AI + Security + independent verifier | P0-D,P2-D,P4-D | Design gate |
| P7-01 | AI + Security | P7-D,P4-04,P6-01 | Candidate sandbox and artifact registry |
| P7-02 | Independent verifier | P7-01 | Champion/challenger, promotion and rollback |
| P7-03 | Research + Quant | P7-02,P5-06 | Meta intelligence and postmortem |
| P7-04 | Architect + SRE | P1-07,P0-04,P1-05 | Scale-out activation and dependency replacement tests |

## P7-D — Design gate

**Owner:** AI + Security + independent verifier · **Depends on:** P0-D,P2-D,P4-D · **Status:** PLANNED

**Target paths / artifacts:** candidate/evaluation/promotion/rollback schemas; authority matrix; sealed test protocol (future implementation repository unless design artifact).

**Implementation sequence / contract:** Freeze artifact hashes, sandbox permissions, candidate version lifecycle, evaluator independence, budget, locked metrics, regression thresholds, authorization for promotions and rollback transaction. Define what may never be modified by RSI. Document negative knowledge and drift triggers.

**Acceptance fixtures / expected behavior:** Independent reviewer can reproduce test and reject unsafe candidate; author cannot grant own permissions or edit test suite; no missing authority decision.

**Failure handling / exclusions:** BLOCKED until independent review.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P7-01 — Candidate sandbox and artifact registry

**Owner:** AI + Security · **Depends on:** P7-D,P4-04,P6-01 · **Status:** PLANNED

**Target paths / artifacts:** crates/governance; workers/sandbox; registries/candidates; fixtures/P7-01 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Store candidate type/source/version/hash, provenance/license, requested capabilities, parent champion, experiment budget, known failure and code diff. Isolate filesystem/network/process limits, input/output schema, no secrets, no direct production write; run golden and adversarial tests; record negative result without deletion. SourceOps repair reuse.

**Acceptance fixtures / expected behavior:** Candidate attempting egress/private access denied; invalid schema fails; timeout terminates within configured bound; immutable result artifact; seeded failing candidate stays non-promotable.

**Failure handling / exclusions:** No arbitrary autonomous production code modification; no privilege expansion or test tampering.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P7-02 — Champion/challenger, promotion and rollback

**Owner:** Independent verifier · **Depends on:** P7-01 · **Status:** PLANNED

**Target paths / artifacts:** crates/governance/promotion; fixtures/P7-02 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Review frozen eval manifest, baseline, sample and resource cost; independent executor checks regressions and gates; eligible candidate shadow/canary only under approved policy; atomically switch active version pointer after acceptance; monitor drift, rollback to verified champion without altering historical records. Locked safety metrics cannot be changed by candidate.

**Acceptance fixtures / expected behavior:** Seeded regression rejected; synthetic passing challenger eligible under policy (not claimed live improved); rollback restores exact active version; pending jobs pin original version; audit links all artifacts.

**Failure handling / exclusions:** No automatic promotion from LLM self-rating, no real capital, no erased negative result.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P7-03 — Meta intelligence and postmortem

**Owner:** Research + Quant · **Depends on:** P7-02,P5-06 · **Status:** PLANNED

**Target paths / artifacts:** crates/governance/evaluation; fixtures/P7-03 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Classify error categories data/source/availability, method/calculation, causal, forecast calibration, timing, risk, execution assumptions and luck; distinguish decision quality ex ante from realized outcome. Aggregate per domain/regime/horizon accuracy/cost, dependence and sample size; candidate changes only via P7-01. Track coverage debt, expired knowledge and repeated failed hypotheses.

**Acceptance fixtures / expected behavior:** Synthetic data-error and timing-error distinguishable; profitable risk violation flagged; insufficient attribution unknown; no repeated failed trial without new hypothesis; new source triggers reevaluation of affected artifacts.

**Failure handling / exclusions:** No claim of causal attribution solely from outcome; no incentive to maximize raw return.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.

## P7-04 — Scale-out activation and dependency replacement tests

**Owner:** Architect + SRE · **Depends on:** P1-07,P0-04,P1-05 · **Status:** PARKED

**Target paths / artifacts:** crates/storage/adapters; ops/migration; benchmarks; fixtures/P7-04 (future implementation repository unless design artifact).

**Implementation sequence / contract:** Cross-phase exception: this parked card may activate as soon as its dependencies and Storage gate are satisfied, even during P1; it does not wait for P7. For any existing ledger, require its accounting acceptance tests as migration parity checks. When Storage gate fails after tuning or multi-host writes required, execute parked scale design: PostgreSQL control plane, object store/Iceberg, optional ClickHouse serving projection, distributed query or graph index only for measured bottleneck. Copy pinned snapshot and delta, verify canonical hashes/PIT/ledger, shadow read, bounded cutover, no split-brain, reversible recovery. Separately test replaceable model/source adapters.

**Acceptance fixtures / expected behavior:** Parity and restore tests across old/new adapters; simulated failure before cutover retains old; missing delta stops cutover; benchmark target improvement measured against cost; if no activation remain PARKED.

**Failure handling / exclusions:** PARKED implementation until measured trigger; no obligatory multi-node infrastructure.

**Before READY:** freeze exact signatures, schemas, dependencies/versions, input fixture and expected output files, test command, resource budget, threat/rights check and reviewer approval; no ambiguous design delegated. Design cards produce these artifacts, not application code. **Done:** acceptance evidence linked, docs updated, checkpoint committed and pushed.
