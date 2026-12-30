# Systems & Patterns — unified mobile-first game hypothesis

[33 problem families](README.md) · [Competitor scan](competitors.md) · [Real data](real_data.md) · [Pattern and compression](pattern_compression.md) · [Playable browser experiment](prototype/README.md)

Prefer one coherent title over many thin reskins, but never force a mechanic into it. The player repairs small evolving fictional systems (roads, rails, cargo, signal networks), observes consequences, then applies simple edits. An alternate theme is justified only when new constraints change decisions. The working name is unapproved and not trademark-checked.

![Original diagram of progressive mechanics combinations](../../assets/systems_combination_map.svg)

## Mechanics compatibility

| Integration | Catalog IDs | Rationale |
| --- | --- | --- |
| Core, 19 families | PO01–PO08, PO10–PO13, PO15–PO18, PO20, PO22, PO25 | Graph, capacity, timing, allocation, constraints and competing objectives share visible entities and edit actions. |
| Bridge, 9 families | PO09, PO14, PO19, PO21, PO23, PO24, PO29, PO32, PO33 | Uncertainty, matching, exact-cover/CSP, informative reveal, fairness and limited information; some are best as hidden generator/solver tools or occasional chapters rather than always-visible rules. |
| Optional/separate, 5 families | PO26, PO27, PO28, PO30, PO31 | Pairwise cycles, voting, social dilemma and probabilistic alternation/collisions require substantially different goals or input. Introduce as a small in-world event only if it fits; otherwise independent title. |
| New extension | PC01–PC08 | Pattern discovery, compression, prediction, anomaly repair and reconstruction can change data capacity, scheduling, and cost. |

## Common grammar

Tap/select, drag/connect or assign, choose order/priority, simulate, undo/inspect and retry. Same controls across domains; no joystick, no forced real-time action, no mandatory spreadsheet. The UI shows objective, capacity, due time and why an outcome occurs only when relevant. The environment can alternate movement, construction, information and problem solving; abstract diagrams first, real-data skins optional. Player needs to understand simple interactions before combining them.

### Progression and replay

- Introduce one decision with 2–4 short puzzles, then different contexts with the same rule. Introduce a second mechanic independently, combine only once both are understood. Reuse mastered primitives in new topology or goals. Rotate demanding levels with shorter satisfying ones.
- Start with one main win condition and optionally two mastery metrics (time, cost, throughput, size, action count). Different viable routes should produce meaningful tradeoffs. No arbitrary penalties or always-one-surprise rule.
- Generate levels from a versioned seed with a solution witness; check feasibility, meaningful diversity and bounded objective values. Harder is not merely more nodes: constraints interact, information changes, and alternatives compete. Offer optional undo and hints, replay, daily seed from static data, and unrestricted practice.
- Single-player is the primary MVP; asynchronous same-seed scores can come later, local/cooperative 2-player and 3+ if mechanics justify them. No mandatory accounts or live data.

### Genuinely combined examples (original toy models)

| Combo | Coupling and why it matters |
| --- | --- |
| Route + schedule | A and B choose a shared bridge (2 ticks, exclusive) or independent detour (3 ticks). A deadline 2, B deadline 3. Both on bridge miss B if A first, or A if B first. A bridge and B detour solves it. Removing capacity or deadlines trivializes the choice. |
| Packing + deadlines | Vehicles capacity 4; early arrival 2, late arrival 4. A size 3 deadline 2; B/C size 2 deadline 4. Fill early with B+C and A misses; choose A early, B+C late (capacity and order determine outcome). |
| Compression + routing | Original signal ABC repeated four times, 12 symbols. One dictionary entry costs length+1, four references cost 4; ABC totals 8. Fast link capacity 8 / 1 tick, wide link 12 / 2 ticks; deadline 1. Only a sufficiently compact lossless representation delivered fast works. |
| Forecast + compression + flow | Observed AB alternating for 10 symbols; under an explicit rule family, predict AB, then compress all 12 and deliver by 1 tick on a capacity-9 link. Predicting incorrectly fails regardless of encoding. |

Each combination must beat an ablation with one rule removed in human replay tests. If it takes longer to explain without improving choice, split or simplify. In the first prototype, restrict the active rule tags to at most two taught mechanics per ordinary level and three only in optional synthesis. Do not build a large simulator before short mechanics prove fun. 

## Decision gate

One title is the leading hypothesis, not a fixed commitment. Maintain module boundaries per mechanic; test individually, then combine, revise or remove without discarding the catalog. Compare timed/play-at-your-pace variants and test player confusion, retry willingness, voluntary mastery, and completion without hints. A few successful enumeration checks only show solvability, not fun. See [prototype experiments](prototype/README.md).
