# Prototype Cards — First Six Tests

[Mechanics lab](README.md) · [Full catalog](catalog.md)

![Six original mechanic sketches](../assets/generated_mechanics_batch01.svg)

These six cover three different design domains and two primary player-count modes. They are test plans, not implemented games. All rules below are deliberately small, independent designs. A deterministic puzzle must be verified with a solver or manual reachable-state check before publishing levels.

**Current model revisions:** [Refined mechanics](refined_experiments.md) and [bounded checks](rule_checks.md). The original drafts below remain traceable.

## G07 — Delayed Footprint (solo, grid)

- State: 4×4 grid, player, goal, pending blockers with timers.
- Action: move to an orthogonally adjacent free cell. After each move, leave a pending blocker on the *departure* cell. It activates after two subsequent moves; it stays blocked thereafter.
- If a blocker activates under the player, that move is illegal (preview this before commit).
- Win by visiting two marked checkpoints in order and then reaching the goal; fail when no legal move remains or the action budget expires. A goal-only shortest path would often bypass the mechanic.
- Example: A → B → C → D makes A blocked at D; choosing whether to revisit A before activation is the key tradeoff.
- Test: place checkpoints around a chokepoint so revisiting earlier cells matters. Compare against no delay and instant blocking; retain delay only if it adds meaningful planning.

## G32 — Hidden Cost Map (solo, deduction)

- State: six nodes, positive integer edge costs in {1,2,3}, two public arithmetic or relation clues, a budget of 8.
- Action: reveal an unknown edge for one budget unit or commit to a path. Before committing, show all cost possibilities consistent with observed evidence.
- Win if the chosen path cost plus reveals is at most 8; success must be **guaranteed** by the evidence, not a lucky hidden assignment.
- Example: two paths cost 2+x and 2+y; clues say x+y=4 and one of x or y is 1. With budget 4, neither path has a guaranteed cost within budget initially. Reveal x for 1, infer y, then select the path costing 3. This is a guaranteed solution for either assignment.
- Test: compare clue sets with and without multiple viable paths; use enumeration to reject ambiguous accidental wins.

## G34 — Hollow Set (solo, negative objective)

- State: 3×3 field of symbols. Target is a visible pattern of five surviving symbols and their positions.
- Action: remove one exposed item (a boundary item or adjacent to an empty cell). Removed cells stay empty. Four removals total.
- Win when exactly five survivors match the target; fail at fourth removal otherwise. For the first puzzle use distinct positions; later allow symmetry-based targets.
- Example: a center symbol must vanish but cannot be initially extracted. Remove an unwanted boundary neighbor first; removing a needed boundary symbol makes the target impossible.
- Test: compare against scoring the extracted symbols; does preserving the remaining arrangement create a different decision? Use puzzles with at least one dependency chain.

## G01 — Elastic Exit (solo, simplified physics)

- State: three nodes with rest lengths, fixed anchors, springs, target extractable along a selected direction. Begin with a discrete approximation rather than a full simulator.
- Action: choose one of eight pull directions; measure the largest induced extension of any spring. Two pulls are available.
- Win by moving the target beyond the exit boundary with every other spring below its displayed limit; fail when a spring exceeds the limit or pulls are exhausted.
- Example: an upward pull clears the target quickly but extends its neighbor by 3 units (limit 2); a diagonal pull extends it by 1 and prepares a second move.
- Test: provide a prediction overlay, compare against no overlay; reject if outcomes feel opaque or the same angle wins all layouts.

## G03 — Rail Split (solo, physical programming)

- State: two adjustable rails, rolling token, three target gates, three fixed-duration time slots. Deterministic physics, without jitter.
- Action: choose one of three opening angles for each time slot; run the sequence. One rewind allows editing a single slot.
- Win when the token drops into the selected target gate; fail on other gates or after slots expire.
- Example: a narrow opening holds the token, widening releases it, and changing when that happens changes which gate it reaches.
- Test: compare against direct manipulation; retain programming only if timing and prediction are more satisfying than direct dragging.

## G10 — Signal Budget (two humans, local two-view or private digital views)

- State: shared 3×3 placement board, three piece types; person A sees adjacency restrictions, person B sees row quotas. Six signals for the pair.
- Action: alternate placing a piece or sending one standardized structured signal about a constraint (e.g., "two of type A must be adjacent"). No exact coordinate or unrestricted chat in the formal mechanic.
- Win when the completed board obeys both constraint sets; fail on exhausted placement/signal budget without a valid completion. Reveal both rules afterward.
- Example: A needs two circles adjacent; B knows the top row cannot contain circles. Communicate the relation before spending the limited placement turns.
- Test: both views must have necessary information; reject puzzles where one player can solve alone. Verify signal vocabulary admits a solution. Local two-device implementation is not required: paper screens can test the interaction first.

## Shared test protocol

1. Implement only state, legal moves, objective and visible feedback; no story, art production, networking, monetization or account system.
2. Make 5–10 tiny hand-authored states and validate all deterministic goals.
3. Observe whether a new player can explain a tradeoff after two attempts. Track confusion, trivial strategy, replay choice, input friction and failed states.
4. Search for existing products by exact input/state/decision patterns; identify one substantive difference before promoting to a game idea.
5. Keep, revise or discard independently. Scores are initial hypotheses, not test results.
