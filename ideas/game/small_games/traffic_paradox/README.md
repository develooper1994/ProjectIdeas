# Traffic Paradox — Network Traffic Puzzle

[Small games](../README.md) · [Research and bounded calculation](research.md) · [Player modes](../../player_modes.md)

> Concept only; working name. 2026-12-30. Do not build a large city simulator before testing the small enjoyable decision. No existing traffic game's interface, layouts, assets, code or specific levels are reproduced.

## Core experience

Traffic seems simple: build a shortcut and save time. But independently routing vehicles can move congestion to a different bottleneck or make overall travel slower. The player reshapes a small transport network rather than controls individual cars. The fun should come from prediction, surprising consequences, observation and the satisfaction of discovering a better arrangement, not a civil-engineering workload.

![Original shortcut and congestion illustration shown in discussion](../../assets/traffic_paradox.svg)

*Original conceptual illustration, not a traffic engineering diagram. Orange route depicts a candidate shortcut, cars indicate demand shifting to shared links.*

## Mobile-first loop

1. Inspect a compact top-down network, destinations, animated traffic, queues and a clear objective.
2. Tap an edge to open/close it. Later rules permit a swipe for changing allowed direction, or one contextual tap for a capacity/signal change. No persistent joystick or individual vehicle steering.
3. Preview the consequences of a change (optional, progressively unlocked or available from the start); run a short deterministic traffic wave with visible autonomous route choice.
4. Compare arrivals, average journey time, excessive waiting and fairness. Undo or replay quickly to find a better answer. Reward improvement and elegant alternative solutions, not repeated busywork.

First prototype: one or two fixed maps with 4–8 nodes, deterministic demand, one origin/destination pair, two road types, one optional link, one action to toggle it, and a step/run/undo interaction. Independently designed maps; no freehand road drawing needed. A small abstract graph and stylized cars suffice. Aim for brief levels; no required countdown or continual escalation.

## Candidate subgames

| Candidate | Main decision | Example progression |
| --- | --- | --- |
| Shortcut Trap | Open/close optional links; drivers choose their own route. | Split demand, tempting shortcuts, several bottlenecks, then two destinations |
| Green Rhythm | Coordinate abstract intersection phases rather than manually steer cars. | One intersection, adjacent signals, asymmetric demand |
| Flow Split | Allocate limited capacity across branching paths. | Mixed demand, narrow bottleneck, several destinations, budget |
| One-Way Town | Change directions on selected edges while preserving connectivity. | Irregular layouts, alternating arrival patterns |
| Rush and Release | Adapt a few network controls to alternating traffic waves. | Predictable event, scheduled peak, recovery, then multiple waves |

These are different rule hypotheses, not separate shipping commitments. Prioritize Shortcut Trap — it tests the user's original insight. Other games in the market already cover road construction and signals; see research.

## Progressive puzzles and replayability

- Tutorial: one queue and one choice, immediate visual feedback.
- Introduce independent shortest perceived-time route choice, then a shortcut with unexpected result, then capacities, directionality, several origins/destinations, and optional intersection timing. Add one rule at a time and return to earlier rules in new combinations.
- Goals can be getting all traffic to destinations, reducing mean time, bounding the longest wait, preserving access, or working within a limited intervention budget. Do not allow closing every route to inflate a metric. Compare completed trips against the same demand and allow finishing without perfect score.
- Use hand-designed original maps first; seeded variants only after validating feasible goals, nontrivial decisions and repeatable outcomes. Increase challenge through interactions/topology and demand patterns, not solely denser or faster vehicles.
- Optional sandbox mode and no-timer thinking mode; optional mastery, clean runs and fewer changes. Color and animation explain consequences without forcing color-only recognition.
- Primary mode: **1 player**. Optional 2-player same-seed score challenge or co-op with separate abstract network regions. 3+ only if meaningful, later; no online requirement.

## Other network domains

See [Network Transfer](../../mechanics/optimization_lab/network_transfer.md) for toy rail, data packets, logistics, water-like flow, fictional space transport, and their distinct capacity/timing/route rules. See [Optimization & Paradox Lab](../../mechanics/optimization_lab/README.md) for related problem families. Do not treat an identical network reskin as a distinct mechanic.

## Possible larger simulator

A separate, later simulation branch could add district growth, commuters and freight, recurring rush periods, construction and public transit, road budgets and competing travel choices. No need for a full city builder or realistic traffic model in the first version. The mechanics might also generalize to pedestrian, ferry, or fictional parcel networks without treating those as the same released game.

## Scope and success gate

2D first, 2.5D only for a readable overpass or visual layer, 3D only if depth truly creates new gameplay. A prototype should establish whether players understand the effect of one decision, enjoy discovering the counterintuitive result, and want another puzzle. If opening/closing roads only feels like trial and error, improve the visibility of causes or reject the loop. Not a real traffic-control product or advice. No implementation or playtesting has occurred.

## Direct competitor and roadmap update

[Competitor scan](../../mechanics/optimization_lab/competitors.md) identifies Price of Anarchy and Traffic Trap as direct Braess-paradox precedents. The standalone theme is no longer a differentiation hypothesis. Prefer testing combinations in the [unified game](../../mechanics/optimization_lab/unified_game.md); keep the existing concept as evidence, not a product commitment.
