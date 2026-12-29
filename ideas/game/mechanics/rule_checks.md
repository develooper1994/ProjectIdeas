# Bounded Rule Checks

[Refined experiments](refined_experiments.md) · [Evidence review](mechanic_review.md)

> Executed four independent bounded state searches and a four-world information check during the review. These are toy instances, not production engines, playtests, random samples, or proof of global novelty.

| Model | Search | Result |
| --- | --- | --- |
| A07 | 3×3 augmented-state BFS, limit 10 moves | 6 / 8 / 10 moves for no gate / delayed / immediate. |
| A32 | All 6 route-cost permutations and finite query trees | Direct worst-case 7; reveal-only, comparison-only and combined minimum worst-case 5. |
| A34 | 16 legal extraction orders for a prescribed 4-cell set | 6 final patterns; 5 meet selected target. |
| A03 | 3^3 = 27 schedules | Exactly one succeeds: NMW. |
| A10 | 4 combinations of two private binary rules | 4 unique boards; one bit is sufficient to guarantee first placement. |

## A07 — Exact instance and witness paths

Cells 0–8 row-major, wall 0, start 1, ordered checkpoints 4, 2, exit 3. Orthogonal steps. Store the first departure's direction and age 0; increment existing ages each subsequent move, capped at delay. Active departure gate permits only stored direction. Never reset. No-gate control clears memory after each move; immediate uses delay 0, delayed delay 2. Visited keys include cell, checkpoint index, directions and ages. BFS stops at the first ordered goal.

| Case | Path | Moves |
| --- | --- | --- |
| No gates | 1 → 4 → 1 → 2 → 5 → 4 → 3 | 6 |
| Delay 2 | 1 → 4 → 1 → 2 → 5 → 8 → 7 → 6 → 3 | 8 |
| Immediate | 1 → 4 → 3 → 6 → 7 → 8 → 5 → 2 → 1 → 4 → 3 | 10 |

## A32 — Exact instance and recurrence

Route A/B/C costs are permutations of (3,5,7): (3,5,7), (3,7,5), (5,3,7), (5,7,3), (7,3,5), (7,5,3). Each previously unused exact reveal or pairwise comparison costs 1. Partition possible worlds using response, skip queries without information gain.

```text
V(worlds, queries, spent) =
  min(
    min_route(spent + max_world(route_cost)),
    min_query(max_answer(V(consistent_worlds, unused_queries, spent + cost)))
  )
```

Policy: inspect A; if 3, take A (total 4); otherwise inspect B, take B if cost 3, else C (total 5). Pairwise comparisons use at most two questions to find the cheapest route. Both strategies have worst-case 5; no claim that one dominates.

## A34 — Exact instance

Index 0–8 row-major. Initial binary string `101001100`; dark=1, light=0. Removal set {1,4,5,8}; target `1-01--10-` (dash empty). Enumerate each permitted next removal, applying toggle to all still-occupied orthogonal neighbors only if the removed tile is dark. Target shape fixes the removal set; the comparison isolates order.

| Final string | Sequences |
| --- | --- |
| 1-01--10- | 5 |
| 1-00--10- | 3 |
| 1-01--11- | 3 |
| 0-11--10- | 3 |
| 1-00--11- | 1 |
| 0-11--11- | 1 |

Winning 0-based sequence 1 → 5 → 4 → 8: `101001100` → `1-1001100` → `1-001-101` → `1-01--111` → `1-01--10-`.

Alternative 1 → 4 → 5 → 8: `101001100` → `1-1001100` → `1-10-1100` → `1-00--101` → `1-00--11-`. Exact same set, different color result. Illustration uses 1-based numbering.

## A03 — Exact instance

Enumerate all 3-symbol N/M/W strings of length 3. Live tokens initially at 0 in separate lanes: drop small at M/W, large at W; drop records current position and removes it from future updates. Other live tokens advance 1. Target small 1 and large 2. Unique sequence NMW. No drag, collisions, gravity or forces are simulated.

## A10 — Information check

| A orientation | B bit | Unique row-major board |
| --- | --- | --- |
| H | 0 | 0011 |
| H | 1 | 1100 |
| V | 0 | 0101 |
| V | 1 | 1010 |

A must commit top-left. Without B's bit either color remains possible for either orientation. A signal resolves it. This does not prove minimum communication under all possible public action channels or satisfying collaboration.

All inputs, transitions and results are provided for independent reproduction. No runnable prototype included. A test of structure is not a test of fun.
