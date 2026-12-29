# Mechanic Depth, Level Yield and Replayability

[Mechanics Lab](README.md) · [Previous rule checks](rule_checks.md) · [Combinations](mechanic_combinations.md) · [Research harness](experiments/README.md)

> Deterministic research run, 2026-12-29. The sizes below are bounded instance counts and rule-level properties, not numbers of enjoyable levels, product-market evidence, difficulty ratings, or independent statistical samples. We did not playtest these games.

![Results of bounded depth study](../assets/mechanic_depth_study.svg)

## What we tested

- **Structural depth:** does a rule change the achievable outcome or feasible/optimal solution, when removed as a control?
- **Level yield:** can we generate many distinct valid input/target pairs rather than repeat a single trick?
- **Decision variety:** does changing a target/context make different choices worthwhile?
- **Replay hypothesis:** can the same decision afford new situations? This is not observed retention. Solving different deterministic puzzles is variety, not necessarily replaying the same one.
- **Stop conditions:** discard trivial or redundant constraints instead of accumulating mechanics.

## Summary

| Model | Bounded space | Observed signal | Decision |
| --- | --- | --- | --- |
| A34 Reactive Extraction | 62,464 initial-board/removal-geometry pairs | 50,816 order-sensitive; 4,576 geometric-symmetry-deduplicated screened target instances | Advance first |
| A32 Paid Certainty | 342 belief/price cases | 226 strictly improved by information; no case with mixed queries strictly beating the better single family | Advance; simplify query UI |
| A07 Echo Gates | 210 ordered checkpoint/exit scenarios | 13 longer shortest delayed routes than no-gate control; 2 beyond search bound | Selective generation only; lower priority |
| A03 Shared Aperture | 4 start pairs × 25 target window pairs | 53 feasible but fewer programs under charge; 7 newly infeasible | Keep charge as experimental variant |
| A05 Inherited Surface | 5 surface states × 3 impulses | Positions collapse to identical reachable target sets | Hold until meaningful surface choices |
| C01 Paid Extraction | One exact binary-hidden instance | No guarantee without query even with free adaptive observation; reveal sufficient | Strong combination experiment |
| C02 Dissent Protocol | 8 private-bit worlds; 64 and 1,024 deterministic strategy profiles | Best no-message 4/8; one reveal 6/8; two reveals guarantee 8/8 | Paper test, not a finished social game |

## A34 — Reactive Extraction: strong level-generation candidate

Enumerate all 512 binary 3×3 starting boards and all 126 choices of four geometrically removed cells. Exposed-removal legality leaves 122 geometries. For each reachable geometry and starting board, enumerate each legal removal order (at most 24), recording final survivor colors.

- 62,464 starting-board/geometry pairs; 50,816 (81.4%) admit more than one final color pattern.
- 167,168 distinct final patterns summed over the pairs, **not** globally unique puzzles.
- A heuristic screening rule retains target instances with at least 8 legal orders, at least 3 distinct outcomes and 1–3 winning orders. This leaves 36,096 raw instances, 4,576 after canonicalizing rotations/reflections (the 8 square symmetries).
- Other redundancies remain (different initial board bits may be strategically irrelevant). Winning-order count is not human difficulty. Easy examples can be better teaching puzzles.

Example (0-based, row-major): initial dark mask 1 (only cell 0 dark), remove {0,1,2,3}. Twenty-four legal orders give 6 outcomes. Final dark mask 48 (cells 4,5) has one winning order. Mask 96 (cells 5,6) has three. Same starting layout, distinct target decisions. Preserve readable color previews and start with hand-picked teaching cases.

**Priority:** strongest cheap prototype in the current small solo batch, based on structural rather than market evidence.

## A32 — Paid Certainty: choice of information matters

Three route costs (3,5,7), unknown permutation. For each of 57 subsets of two or more possible worlds, test exact-reveal cost 1/2/3 and pairwise-comparison cost 1/2 (342 cases). A minimax solver considers direct route commitment or any informative query; each answer partitions the belief state. Worst-case travel plus query cost is minimized.

| Result | Cases |
| --- | --- |
| Any information strictly beats direct commitment | 226 |
| Reveal-only strictly beats comparison-only | 81 |
| Comparison-only strictly beats reveal-only | 91 |
| Mixed queries strictly beat both single-family policies | 0 |

The categories are not disjoint. A useful comparison can be cheaper than a full reveal, but adding both query classes produced no strict improvement over the better single-family optimum inside this tiny family.

- Example where reveal wins: worlds (3,5,7), (5,3,7), (5,7,3), both query costs 1. Direct 5; reveal 4; comparison 5.
- Example where comparison wins: worlds (3,5,7), (5,3,7), exact price 2 and comparison price 1. Direct 5; reveal 5; comparison 4.
- Progression: choose a query type per early puzzle, not a crowded UI. Explore correlated overlapping routes only after the first levels work.

**Priority:** advance together with A34, but teach information price first. Challenge must arise from different evidence and policies, not hidden random punishment.

## A07 — Echo Gates: filter rather than generate indiscriminately

Fixed 3×3 grid, wall cell 0, start cell 1. Exhaust all ordered triples of distinct remaining cells as checkpoint 1, checkpoint 2 and exit: 210 cases. Breadth-first search over augmented gate state, capped at 10 moves, with no gates, delay-two gates, and immediate gates.

- Delayed solved within limit: 208; immediate: 201.
- Delayed shortest path is longer than baseline in only 13 of 208 solved cases (all +2 moves); 195 have the same shortest length. Two cases are censored by the search limit, not proven impossible.
- Delay beats immediate (shorter, or immediate not found within limit) in 47 cases. This captures the value of pending gates, but not proof of interesting decisions.
- Same shortest length can still mean different feasible paths; length is only a conservative screening feature.
- Provisional level filter: include cases that witness a needed revisit, distinguish delayed vs immediate, and present genuine alternatives to the player. Explore 4×4 only if 3×3 teaching cases work.

**Priority:** below A34/A32; do not promote every checkpoint placement.

## A03 — Shared Aperture: avoid forced programming

The base model's exact landing positions mostly force which tick a token must drop. Therefore a single successful 3-step program did not imply much depth. Experiment: add one shared charge (initial 1, maximum 2; N recharges 1, M spends 1, W spends 2) and flexible two-position target windows. All 243 five-slot N/M/W programs are evaluated per start pair (0 or 1 independently); equivalent suffix after both land is discarded.

| Metric | Base | With charge |
| --- | --- | --- |
| Exact landing-pair counts summed over 4 starts | 60 | 36 |
| Feasible window cases out of 100 | 75 | 68 |
| Feasible windows where charge prunes programs | — | 53 |

Seven previously feasible windows become infeasible. For starts (0,0), small target {0,1}, large target {2,3}, base has 9 distinct successful prefixes; charge leaves MNNW and NMNW. More constraints are not inherently better. Need choose between different successful schedules with different later consequences, not simply solve one forced sequence.

**Priority:** retain as optional rule variant, prototype in discrete logic only.

## A05 — Inherited Surface: an important negative check

One lane of five cells; impulses 2,3,4; normal crossing costs 1 and rough costs 2. Stop just before the first unaffordable crossing. No continuous friction is simulated.

| Rough patch (position) | Stop with impulse 2 | 3 | 4 | Reachable target set |
| --- | --- | --- | --- | --- |
| 1 | 1 | 2 | 3 | 1, 2, 3 |
| 2 | 1 | 2 | 3 | 1, 2, 3 |
| 3 | 2 | 2 | 3 | 2, 3 |
| 4 | 2 | 3 | 3 | 2, 3 |
| None | 2 | 3 | 4 | 2, 3, 4 |

Positions 1 and 2 are mechanically equivalent in this simplified setup. Positions 3 and 4 have different impulse mappings but identical reachable target sets. Since impulse value itself has no utility cost in this model, choosing between them can be meaningless. This is **not** a full duel/payoff analysis. First fix patch overwrite/retention and removal-token economy; then test multi-turn cases with two lanes or scored residual impulse. No reason to invest in continuous physics yet.

## Research connections and test process

- [Procedural Puzzle Generation: A Survey](https://www.tara.tcd.ie/items/58270d70-f98a-462e-bdf3-5a21672dd3ba): helps frame generation, solving and quality as distinct tasks.
- [Procedurally Puzzling: algorithmic difficulty and player experience](https://ojs.aaai.org/index.php/AIIDE/article/download/31873/34040/35942): motivates comparing computed measures against player perception, not equating them.
- [Generating and Adapting Game Mechanics](https://faculty.cc.gatech.edu/~riedl/pubs/pcg14.pdf): formal composable representations are an established research direction. Our small model combinations are independent experiments, not a claim that the approach is new.
- [Jonathan Blow interview, NYU Game Center](https://gamecenter.nyu.edu/game-designers-in-detail-jonathan-blow/): playtesting as a reality check between intended and observed experience.

Continue with a small hand-curated tutorial set (3 teaching, 3 tradeoff, 3 transfer levels per promising rule). Counterbalance baseline vs modified rules in actual human sessions; measure attempts, hint use, explained failure, next-level voluntary choice and completion time. Do not derive a difficulty score from order count alone. For repeat play, distinguish fresh generated puzzles, mastering a repeatable scoring challenge and human competition. Each needs its own evidence.

The [companion standard-library Python script](experiments/depth_checks.py) reproduces these counts and small witnesses. Its self-check verifies earlier exact cases; collection is intentionally bounded and deterministic.
