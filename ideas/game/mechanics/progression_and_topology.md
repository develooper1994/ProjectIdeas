# Scalable, Progressive, Replayable Games

[Mechanics lab](README.md) · [Playable experiments](prototypes/README.md) · [Depth study](depth_study.md)

![Variable topology examples from the line-duel prototype](../assets/graph_progression.svg)

## Nine stones as a motivating example

[Nine Men's Morris traditional rules](https://gamescrafters.berkeley.edu/games.php?game=ninemensmorris) describe a 24-intersection board; [Ludii Twelve Men's Morris](https://ludii.games/details.php?keyword=Twelve+Men%27s+Morris) documents a related alignment game. Variant boards are not a new claim. The opportunity is to treat the map as data instead of hard-coding three concentric squares.

Classic rules and evolved mechanics must be distinguished. A traditional verified classic implementation can be faithful (independent assets); a variant can keep placement/movement/line alignment but use distinct scoring and progression. The current original **Graph Line Relay** prototype uses three-piece lines, scores each line only once, no capture, fixed movement limit and local two-player play. It is not the classic ruleset.

## General representation

- Nodes V: legal cells/intersections, occupancy, coordinates for rendering only.
- Edges E: legal movement connections; a drawing alone must not silently imply a move.
- Scoring hyperedges H: explicitly listed groups of nodes that count as a line or pattern. Only the configured patterns count.
- Rule configuration: pieces per player, placement/movement phases, adjacency constraints, scoring, claims, time/move cap, tie rule.
- Generation: choose connected symmetric graphs, node/edge/hyperedge count, board shape, initial state and objective separately. Check node adjacency, shape boundaries, legal placement and repeat-scoring guard before release; test first-move advantage, draw/stalemate rates and accessibility manually.
- Scaling: 2 or 3 rings, more rings, hexagonal rings, lattices, irregular connected graphs, possibly multiple boards or custom shapes. More nodes alone can make a game longer or dull.

Prototype configurations: 2 squares (16 nodes / 8 scoring triples), 3 squares (24 / 16), 4 squares (32 / 24), 3 hexagonal rings (36 / 24), 4×4 lattice (16 / 16). Two/three/four ring variants are deliberately derived parameter sets, with new score rules. Shape need not imply higher difficulty. Players choose maps directly without forced unlock.

## Progression is multidimensional

| Axis | Gentle introduction | Later challenge | Validation |
| --- | --- | --- | --- |
| Geometry | Small rectangular or ring topology | Different graph, gaps, nonrectangular board, branching | Connectivity and playable cell count; readable on phone |
| Rule complexity | One action and consequence | One additional rule or interaction at a time | Ablation: does rule change the decision? |
| Prediction | Visible state and short lookahead | Delayed force, hidden state with available evidence | Guaranteed solvability if logical puzzle |
| Objectives | One clear target | Alternative targets, optional move/score goals, changing constraints | Each goal achievable, no trivial or dominated choice |
| Skill | Generous pace and hints | Precision or timing optionally tightened | No unavoidable input precision; alternative modes |
| Social | Two alternating roles | Different roles, communication/collaboration and 3+ | Avoid kingmaking, downtime, one dominant role |
| Strategic depth | Few pieces/resources | Tradeoff across later turns, changing feasible moves | Compare state/action policies, balance and human test |

## Challenge and achievement structure

1. **Teach:** a short worked/example state; success condition and legal actions immediately visible.
2. **Learn:** one rule per level; fast retry, hints optional.
3. **Apply:** change layout, starting state or goals without introducing new rules.
4. **Master:** additional objectives (few actions, no hints, guaranteed result, accuracy, coordination) when meaningful.
5. **Replay:** generated seed challenges, optional score attack, rematches, new topologies, player-selected variants. Keep all modes freely selectable.

Achievements track distinct verified goals, not repetitions: first successful level, three differing shapes, unique seed/level completions, no-hint clears, optional hard context, different role/strategy. No grinding, compulsory streak or monetization. Offline local storage is optional; browser support varies.

### What is implemented now

- Reactive Extraction: seven level configurations with increasing removals and changing shape (pocket, square, wide, cross, hollow ring, open square, diamond); optional eighth masked piece experiment. Seed changes starting colors/removal geometry and goal. Solver checks legal winning outcomes.
- Paid Certainty: seven level configurations, three/four route candidates, different prior worlds and query prices. Minimax verifies a guaranteed path within budget.
- Claim Market: eight-round alternating role match with three inspections per player, point payoff and round history. Fresh seed changes hidden symbols/demand.
- Graph Line Relay: selectable 5 graph configurations, local two-player placement and movement, one-time line scores and 20 movement-turn cap.
- Solo unique goal and no-hint counts, three-shape milestone; two-player game match result. All levels are selectable. No accounts or mandatory network.

## Replayability and enjoyment evaluation

Research on [procedural difficulty adjustment](https://www.pcgworkshop.com/archive/jennings-teats2010polymorph.pdf), [difficulty curves and generation](https://ieeexplore.ieee.org/abstract/document/6633640), and [game motivation](https://selfdeterminationtheory.org/SDT/documents/2010_PrzybylskiRigbyRyan_ROGP.pdf) informs experiments, not claims of guaranteed fun.

Measure actual players: time to understand the rule, completion/abort, hints, retries, perceived fairness, frustration, voluntary next level/rematch, and whether later play requires a different decision. Start with 3 teaching, 3 application, 3 mastery levels per strong mechanic. Compare shorter and harder maps; keep variants with distinct decisions, reject repetitive content. Strong expected replayability does not establish retention without a human playtest. Avoid adaptive opacity: display rule changes; player chooses difficulty and mode.
