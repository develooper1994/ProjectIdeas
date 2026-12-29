# Mechanic Design Space

[Mechanics lab](README.md) · [Batch 01](catalog.md)

## Representation

Represent a mechanic as a tuple, not a game genre:

`(state, action, constraint, transition, information, timing, interaction, objective, feedback)`

| Axis | Values to explore |
| --- | --- |
| State | Grid, graph, continuous physical state, sequence, pool, hidden state, shared state |
| Action | Place, remove, move, rotate, fold, reveal, exchange, program, allocate, commit, wait |
| Constraint | Capacity, action budget, adjacency, direction, order, visibility, timing, conservation, delayed effect |
| Transition | Immediate, delayed, propagation, reversible, irreversible, conditional, simultaneous |
| Information | Full, partially visible, hidden, asymmetric, inferred, remembered |
| Timing | Turn-based, simultaneous commit, real-time, timed windows, event-triggered |
| Interaction | Solo system, duel, shared objective, team, competing individual goals |
| Objective | Reach, retain, balance, pattern, close, infer, coordinate, survive, optimize |
| Feedback | Physical trajectory, spatial preview, countdown, state delta, hint, uncertainty range |

These are labeled categorical dimensions, not a measured learned embedding. A future numerical representation may use multi-hot features or similarity over rule descriptions, but do not interpret blank regions as verified commercial gaps.

## Generation operators

1. **Add temporal coupling:** current action modifies future legality (G07, G08, G16).
2. **Invert the payoff:** optimize what remains rather than what is collected (G34).
3. **Separate observation and control:** one action reveals information while another changes state (G02, G25, G32).
4. **Transfer a constraint:** a completed action changes what another participant or turn may do (G05, G12, G21).
5. **Compose physical action and discrete logic:** use momentum or trajectory to satisfy symbolic conditions (G03, G18, G31).
6. **Replace fixed geometry with evolving geometry:** alter topology as play progresses (G13, G19, G20).
7. **Limit communication as a resource:** make sharing information an actual decision (G10, G11).
8. **Delay or reverse consequences:** explicitly attach expiry, countdown or inversion to actions (G07, G22, G28).

## Cross-axis coverage matrix (qualitative)

A cell contains illustrative IDs, not a count of possible games. Blank = not explored in this batch; not evidence that nobody has made it.

| Core state | Temporal coupling | Hidden information | Constraint transfer | Payoff inversion | Physical or symbolic coupling |
| --- | --- | --- | --- | --- | --- |
| Continuous physics | G03, G08 | — | G05, G17 | G35 | G18, G31 |
| Grid / shape | G07, G22 | G25 | G13 | G34 | G22 |
| Graph / network | G19, G26 | G14, G32 | G15 | — | G26 |
| Sequence / arithmetic | G16, G24, G28 | — | G12 | — | G24 |
| Shared / social | G11, G33, G36 | G02, G10 | G21 | G23 | G29 |

## Selection and rejection

Generate a pair of source abstractions, change at least one consequential axis, state what the player does, define success/failure, and show one decision with a meaningful opportunity cost. Reject cosmetic recombinations, tautological objectives, hidden state with no means of inference, unbounded physical simulation, and multiplayer modes that exist only to inflate coverage.

Examples rejected or deferred before cataloging:

- Add a fantasy skin to a conventional stacking game: presentation only.
- Add random delays to precision aiming without a tell: obscures skill, not meaningful uncertainty.
- Add hidden goals to a solo game with no hidden-state inference: arbitrary guessing.
- Combine auctions with real-time aiming in the first prototype: competing input demands and excessive complexity.
- Add multiplayer to every solo puzzle automatically: no distinct interpersonal decision or interaction.

## Repeatable generation process

Select two or more mechanics from the existing references, apply one deliberate operator from above, then produce a bounded experiment. Normalize its tuple and compare to existing G-series records; merge near-duplicates and retain variants only when their dominant decision differs. Rank by feedback clarity, strategic tradeoff, low effort and digital advantage. Run a competitor scan and a playtest separately before labeling a candidate successful. The batch is generated once and committed; there is no scheduled task or continuously executing generator.

## Decision fingerprints

Represent a mechanic by what is spent, which state changes, who sees the information, which future choices change, and when a different action is preferable. Compare close precedents by this decision fingerprint rather than graphics or genre. Remove the proposed new rule as an ablation and check whether the solution/behavior changes. See [research comparison](mechanic_review.md) and [bounded rule checks](rule_checks.md). Solvability is not fun.

## Test coupling and diversity

Separate a rule pair from its coupled transition. Test the bases and the coupled model against identical objectives, preserve both action costs and observations, and check an adaptive policy rather than a fixed sequence for hidden-state problems. Deduplicate exact state symmetries; measure outcome diversity, viable-action differences and solution properties as screening signals, not human difficulty. [Depth study](depth_study.md) and [combination experiments](mechanic_combinations.md) record bounded examples.
