# Generated Mechanics — Batch 01

[Mechanics lab](README.md) · [Prototype cards](prototype_cards.md) · [Design space](design_space.md)

> 36 independently formulated mechanic hypotheses, not finished games. Source IDs identify abstract input mechanisms from the existing research inventory; they are not targets to copy. Names are working labels, not proposed commercial brands. No uniqueness, market-demand or implementation claim is made.

![Original schematic for six selected mechanics](../assets/generated_mechanics_batch01.svg)

**Later review:** [Internet comparison](mechanic_review.md) and [refined experiments](refined_experiments.md) supersede the earlier priorities while preserving the batch below.

## Rating and mode legend

- Primary mode: first human-player configuration worth testing. Optional modes are separate rule-design hypotheses, **not** supported features. 1 = solo, 2 = two humans, 3+ = multiple humans. No AI or networking assumed in the first solo prototype.
- S = small logical or simplified physical prototype, M = more involved simulation or multi-view interaction (independent of production effort).
- F/R/C/E (each 1–5) = input/feedback fit, repeatable decision depth, low prototyping cost, meaningful digital enhancement. Total /20. P1 ≥19; P2 =17–18; P3 ≤16. These are heuristic judgments, not empirical measurements; ties deliberately remain ties.
- Every row changes the state, constraints or information through a player action. The last column is the minimal experiment, not a full product plan.

| ID | Mechanic | Inputs | Category | State / action / consequence | Primary | Optional | Effort | F/R/C/E | Score | Priority | Minimal test |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G01 | Elastic Exit | F01+B08 | Physics / extraction | A stack of connected pieces has tension values; pull one piece along a chosen vector, spending action points. Disturbing neighboring pieces raises tension; leaving the target intact wins. | 1 | 2 | S | 5/5/5/4 | 19 | P1 | Three tethered pieces and two pulls; test whether the safe route is readable. |
| G02 | Witness Chain | F06+B32 | Information / deduction | A token is passed through hidden containers. Each observer sees one transition or its absence; ask limited yes/no questions and identify final location. | 2 | 3+ | M | 4/5/4/5 | 18 | P2 | Four containers, three transfers, two observations; test deductions without guessing. |
| G03 | Rail Split | F18+B10 | Physics / programming | Program two rail angles for successive time windows. A ball rolls until a widening gap releases it into a target; edits cost a limited rewind. | 1 | 2 | M | 5/5/4/5 | 19 | P1 | Two rails, three program slots, three landing gates. |
| G04 | Counterweight Drift | F18+B22 | Physics / risk | Move a counterweight on a seesaw; each move increases the score multiplier but narrows its stability envelope. Bank score before the payload falls. | 1 | 2,3+ | S | 5/4/5/4 | 18 | P2 | A beam with two weights and three optional scoring moves. |
| G05 | Borrowed Friction | F19+B11 | Physics / drafting | Draft temporary friction patches before sliding a disk; each patch also affects the next player's slide. Score precise landing while deciding which surfaces to leave. | 2 | 1,3+ | M | 4/5/4/5 | 18 | P2 | Three patch types, one disk each, two target zones. |
| G06 | Afterimage Route | F03+B10 | Movement / memory | Draw a route, then execute it after the path disappears. Wrong turns leave permanent obstacles; the next attempt can reuse only two remembered checkpoints. | 1 | 2 | S | 5/4/5/4 | 18 | P2 | A small unseen route and a limited checkpoint budget. |
| G07 | Delayed Footprint | B07+B10 | Space / temporal planning | Every move places a tile that turns into an obstacle exactly two turns later. Visit ordered checkpoints and reach a target before one's own earlier movement closes access. | 1 | 2 | S | 5/5/5/5 | 20 | P1 | 4×4 board, fixed delay, obstacle countdowns, exit. |
| G08 | Gate Debt | F19+B40 | Physics / obligations | Landing in a gate awards points and assigns a constraint for the next shot. A high-value gate may prohibit the most useful angle or surface later. | 1 | 2,3+ | S | 5/4/5/4 | 18 | P2 | Three gates with clearly visible next-shot constraints. |
| G09 | Inverted Capture | B02+F01 | Space / removal | Capture by removing a support rather than an opposing piece. Both sides may occupy exposed spaces, but the removed support reappears as a neutral blocker one turn later. | 2 | 1 | M | 4/5/4/5 | 18 | P2 | Small abstract graph with supports and neutral blockers. |
| G10 | Signal Budget | B30+F12 | Information / cooperation | Each partner sees different constraints on a shared construction. Spend a finite budget on structured signals that reveal only a relation, never an exact location; build a valid joint structure. | 2 | 3+ | S | 5/5/4/5 | 19 | P1 | Two views of a 3×3 grid, six symbolic signals. |
| G11 | Shared Blind Clock | B30+B34 | Timing / cooperation | Each player sees a different subset of a shared repeating timing cycle. Commit action windows without seeing the other's clock; synchronized overlaps advance a shared objective. | 2 | 3+ | M | 4/5/4/5 | 18 | P2 | Two hidden phase offsets, tap windows, asynchronous variant only if separately designed. |
| G12 | Constraint Auction | B25+F23 | Arithmetic / bargaining | Bid action restrictions instead of points. The lowest-cost valid restriction wins a tile but limits one's subsequent move set; future targets reward compatible restrictions. | 2 | 3+ | M | 4/5/4/5 | 18 | P2 | Three public restrictions, three rounds; no money or staking. |
| G13 | Rule Grafting | B07+B24 | Space / rule editing | Every placed tile adds a local rule affecting adjacent legal placements. Reach a target pattern without mutually blocking its vacant cells. | 1 | 2 | S | 5/5/4/5 | 19 | P1 | Four tile types with simple adjacency rules; verify solvability. |
| G14 | Shadow Budget | B28+B32 | Space / hidden state | Markers project influence through obstacles; a player can see contested cells but not hidden marker locations. Probe cells by moving a limited number of blockers. | 1 | 2 | M | 4/5/4/5 | 18 | P2 | Grid with one hidden source and known propagation rule. |
| G15 | Chain of Permission | B01+B08 | Graph / access | Activate one edge by spending a symbol granted by a neighboring node. Activation changes which symbols the node produces, so earlier routes can become unaffordable. | 1 | 2 | S | 5/5/5/4 | 19 | P1 | Six nodes, two symbols, one target activation. |
| G16 | Rotating Contract | B40+B10 | Logic / adaptation | Choose an objective, then program actions while its success condition rotates through a predictable sequence. Finish before the chosen condition rotates out. | 1 | 2,3+ | S | 4/4/5/4 | 17 | P2 | Three conditions, five actions, short deterministic countdown. |
| G17 | Impulse Exchange | F20+B39 | Physics / interaction | Transfer a limited impulse resource between objects before launching them. The receiver can exchange some impulse back only on a clean landing; choose shot now versus future control. | 2 | 1,3+ | M | 4/4/4/4 | 16 | P3 | Two disks and three impulse tokens, abstract exchange. |
| G18 | Rebound Ledger | F21+B15 | Physics / collection | Each rebound records the surface's symbol; the final target is valid only if the collected sequence satisfies a visible set constraint. A banked sequence cannot be changed. | 1 | 2 | M | 5/4/4/5 | 18 | P2 | Two moving objects, four surfaces, one required symbol pattern. |
| G19 | Reverse Trail | M06+B27 | Movement / retrieval | Deliver an object through checkpoints; the return trip must visit checkpoints in reverse order, but each delivery step changes one edge's direction. | 1 | 2 | S | 5/5/5/4 | 19 | P1 | Six-node graph with reversible one-way edges. |
| G20 | Moving Border | T03+B34 | Space / simultaneous action | Both players draw a boundary extension simultaneously. Intersections cancel only the overlapping portions, while disconnected enclosed regions become neutral rather than owned. | 2 | 3+ | M | 4/5/4/4 | 17 | P2 | Alternating preview with simultaneous commit on a grid. |
| G21 | Loaned Moves | B08+B39 | Negotiation / temporal | A player may lend a future move to another player, gaining an immediate action. Repayment must use a distinct action type, so accepting a loan changes both players' options. | 3+ | 2 | M | 3/5/4/4 | 16 | P3 | Three players, five turns, no money; test kingmaking. |
| G22 | Shape Echo | F15+B05 | Spatial / transformation | Fold or rotate a shape; the previous outline remains as a forbidden ghost for one turn. Place the new shape into a target without colliding with the ghost. | 1 | 2 | S | 5/4/4/4 | 17 | P2 | Five polyomino-like pieces on a 5×5 grid. |
| G23 | Quiet Majority | B28+B30 | Cooperation / hidden objective | Players cannot communicate target preferences directly. Place markers whose revealed majority creates a shared bridge; minority symbols become resources for the next round. | 3+ | 2 | S | 4/4/5/4 | 17 | P2 | Two rounds, three symbols, fixed public bridge rules. |
| G24 | Number Relay | F08+F13+B10 | Arithmetic / programming | Simultaneous arithmetic operators act on a number stream in position order. Reach a target using limited operators; earlier edits change later operators' legality. | 1 | 2,3+ | S | 5/4/5/4 | 18 | P2 | Three operator slots, four numbers, clear legal previews. |
| G25 | Single-Sided Memory | F07+B36 | Logic / memory | Slide covered tiles into adjacent spaces; only the tile entering a designated viewing cell reveals its symbol. Restore a target configuration with limited peeks. | 1 | 2 | S | 5/4/5/4 | 18 | P2 | 3×3 board, one window, exact target. |
| G26 | Charge Cascade | B04+F21 | Graph / redistribution | Distribute charge from one node along outgoing edges; any full node discharges simultaneously and changes the next edge it can use. End in a stable target configuration. | 1 | 2 | S | 5/5/4/4 | 18 | P2 | Five nodes, capacity three, deterministic cascade ordering. |
| G27 | Draft the Obstacle | B11+F03 | Race / adaptation | Before a precision traversal, draft one obstacle for your own route and one for a rival; each obstacle carries a bonus condition, so harder routes can score more. | 2 | 1,3+ | M | 4/4/4/4 | 16 | P3 | Short course, three obstacles with optional bonuses. |
| G28 | Finite Reversal | B22+B36 | Logic / risk | Actions alternate normal and inverse effects when a reversal token is spent. Each reversal also removes one future legal direction; solve before the available control collapses. | 1 | 2 | S | 5/5/5/4 | 19 | P1 | 3×3 state grid, two reversal tokens, one goal. |
| G29 | Partial Blueprint | F12+B05 | Creation / cooperation | Each participant places only pieces described by their partial blueprint. Once combined, conflicting line segments cancel; surviving segments must form the shared target. | 2 | 3+ | S | 5/4/4/5 | 18 | P2 | Two 4×4 partial drawings; no copyrighted assets. |
| G30 | Orbit Relay | M12+F16 | Physics / positional | Maintain a marker inside a moving target ring; each successful orbit changes the next ring direction and optionally passes control to the next player. | 1 | 2,3+ | M | 5/4/4/4 | 17 | P2 | One ring, one marker, three direction changes. |
| G31 | Safe Landing Contract | F14+B40 | Dexterity / precision | Choose a landing target that specifies how much of an object must cross an edge. Overshoot invalidates it; completing a contract moves the edge for the next target. | 1 | 2,3+ | S | 5/4/5/4 | 18 | P2 | Three target overlap percentages and one launch input. |
| G32 | Hidden Cost Map | B32+B26 | Deduction / path planning | Edges have hidden costs constrained by visible summaries. Paying to reveal an edge consumes route budget, so select enough evidence to guarantee an affordable path. | 1 | 2 | S | 5/5/5/5 | 20 | P1 | Six-node weighted graph, two summary clues, budget. |
| G33 | Pressure Hand-off | B29+B38 | Cooperation / role switching | A shared system accumulates pressure in different zones. Passing a role changes which mitigation actions are available; every hand-off advances pressure once. | 2 | 3+ | M | 4/5/4/4 | 17 | P2 | Three zones, two roles, fixed pressure schedule. |
| G34 | Hollow Set | B15+F01 | Collection / negative constraints | Collect symbols by extracting items, but the score depends on the pattern remaining behind rather than the collection itself. Extracted items limit future extraction paths. | 1 | 2 | S | 5/5/5/5 | 20 | P1 | 3×3 symbol field, four removals, target remaining pattern. |
| G35 | Anchor Swap | M11+B07 | Physics / placement | A target anchor can be relocated only by hitting an existing marker; every relocation changes the safe region. Aim for stable arrangements rather than removing rivals. | 2 | 1,3+ | M | 4/4/4/4 | 16 | P3 | One anchor, four markers, safe area preview. |
| G36 | Echo Vote | B31+B34 | Social / deduction | Players pick a public action and separately predict the group's action. Only predictions made before the previous outcome are scored; hidden objectives define which collective transitions help. | 3+ | — | M | 3/4/4/5 | 16 | P3 | Three players, three actions, five rounds; test incentives and collusion. |

## Prioritized index

| ID | Mechanic | Score | Primary mode | Effort |
| --- | --- | --- | --- | --- |
| G07 | Delayed Footprint | 20 | 1 | S |
| G32 | Hidden Cost Map | 20 | 1 | S |
| G34 | Hollow Set | 20 | 1 | S |
| G01 | Elastic Exit | 19 | 1 | S |
| G03 | Rail Split | 19 | 1 | M |
| G10 | Signal Budget | 19 | 2 | S |
| G13 | Rule Grafting | 19 | 1 | S |
| G15 | Chain of Permission | 19 | 1 | S |
| G19 | Reverse Trail | 19 | 1 | S |
| G28 | Finite Reversal | 19 | 1 | S |
| G02 | Witness Chain | 18 | 2 | M |
| G04 | Counterweight Drift | 18 | 1 | S |
| G05 | Borrowed Friction | 18 | 2 | M |
| G06 | Afterimage Route | 18 | 1 | S |
| G08 | Gate Debt | 18 | 1 | S |
| G09 | Inverted Capture | 18 | 2 | M |
| G11 | Shared Blind Clock | 18 | 2 | M |
| G12 | Constraint Auction | 18 | 2 | M |
| G14 | Shadow Budget | 18 | 1 | M |
| G18 | Rebound Ledger | 18 | 1 | M |
| G24 | Number Relay | 18 | 1 | S |
| G25 | Single-Sided Memory | 18 | 1 | S |
| G26 | Charge Cascade | 18 | 1 | S |
| G29 | Partial Blueprint | 18 | 2 | S |
| G31 | Safe Landing Contract | 18 | 1 | S |
| G16 | Rotating Contract | 17 | 1 | S |
| G20 | Moving Border | 17 | 2 | M |
| G22 | Shape Echo | 17 | 1 | S |
| G23 | Quiet Majority | 17 | 3+ | S |
| G30 | Orbit Relay | 17 | 1 | M |
| G33 | Pressure Hand-off | 17 | 2 | M |
| G17 | Impulse Exchange | 16 | 2 | M |
| G21 | Loaned Moves | 16 | 3+ | M |
| G27 | Draft the Obstacle | 16 | 2 | M |
| G35 | Anchor Swap | 16 | 2 | M |
| G36 | Echo Vote | 16 | 3+ | M |

## Player-mode views

| Human players | Primary candidates | Primary + optional | P1 primary |
| --- | --- | --- | --- |
| 1 | 21 | 26 | 9 |
| 2 | 12 | 35 | 1 |
| 3+ | 3 | 20 | 0 |

### Solo

Primary: G07 Delayed Footprint · G32 Hidden Cost Map · G34 Hollow Set · G01 Elastic Exit · G03 Rail Split · G13 Rule Grafting · G15 Chain of Permission · G19 Reverse Trail · G28 Finite Reversal · G04 Counterweight Drift · G06 Afterimage Route · G08 Gate Debt · G14 Shadow Budget · G18 Rebound Ledger · G24 Number Relay · G25 Single-Sided Memory · G26 Charge Cascade · G31 Safe Landing Contract · G16 Rotating Contract · G22 Shape Echo · G30 Orbit Relay.

Optional: G05 Borrowed Friction · G09 Inverted Capture · G17 Impulse Exchange · G27 Draft the Obstacle · G35 Anchor Swap.

### Two humans

Primary: G10 Signal Budget · G02 Witness Chain · G05 Borrowed Friction · G09 Inverted Capture · G11 Shared Blind Clock · G12 Constraint Auction · G29 Partial Blueprint · G20 Moving Border · G33 Pressure Hand-off · G17 Impulse Exchange · G27 Draft the Obstacle · G35 Anchor Swap.

Optional: G07 Delayed Footprint · G32 Hidden Cost Map · G34 Hollow Set · G01 Elastic Exit · G03 Rail Split · G13 Rule Grafting · G15 Chain of Permission · G19 Reverse Trail · G28 Finite Reversal · G04 Counterweight Drift · G06 Afterimage Route · G08 Gate Debt · G14 Shadow Budget · G18 Rebound Ledger · G24 Number Relay · G25 Single-Sided Memory · G26 Charge Cascade · G31 Safe Landing Contract · G16 Rotating Contract · G22 Shape Echo · G23 Quiet Majority · G30 Orbit Relay · G21 Loaned Moves.

### Three or more humans

Primary: G23 Quiet Majority · G21 Loaned Moves · G36 Echo Vote.

Optional: G10 Signal Budget · G02 Witness Chain · G04 Counterweight Drift · G05 Borrowed Friction · G08 Gate Debt · G11 Shared Blind Clock · G12 Constraint Auction · G24 Number Relay · G29 Partial Blueprint · G31 Safe Landing Contract · G16 Rotating Contract · G20 Moving Border · G30 Orbit Relay · G33 Pressure Hand-off · G17 Impulse Exchange · G27 Draft the Obstacle · G35 Anchor Swap.


## Provenance

- F-series: [traditional and adjacent family discovery](../traditional_games/family_discovery.md).
- B-series: [boxed and tabletop mechanics](../board_games/mechanics_catalog.md).
- M-series: [marbles](../traditional_games/marbles/README.md).
- T-series: [territory games](../traditional_games/territory_games/README.md).

The combination uses general actions and relationships only. None of these is an instruction to reproduce a published game's board, exact rules, art, text or level design. Before investing in a full game, verify competitors by equivalent interactions (not by working label), build a minimal prototype, and reject ideas that are not fun or distinct.
