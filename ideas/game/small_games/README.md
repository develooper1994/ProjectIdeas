# Small Game Idea Catalog

> Brainstorming archive — 2026-12-28. Working titles, not implementation commitments or claims of originality.

## Scope

Independent, small games organized by core player activity rather than theme. Prefer one compelling loop, limited art requirements, 2D, optional simulation depth, and a short prototype. Existing larger simulator concepts remain separate.

## Mobile spatial puzzles

See [Spatial puzzle lab](../mechanics/talos_inspired/README.md), [laser and signal specialization](../mechanics/talos_inspired/laser_research.md) and [mobile-first design](../mobile_first_design.md) for 39 independent mini-game proposals, several additional signal variants and a staged research/testing plan. Progressive puzzles preferred, 2D/2.5D/3D alternatives allowed. These are designs, not completed prototypes.

## Discovery and deduction

| ID | Working title | Core loop | Minimal prototype |
| --- | --- | --- | --- |
| G01 | Black Box | Probe a hidden machine, observe inputs/outputs, infer its behavior, and predict unseen cases. | One input-output interface, a finite rule library, a test budget and prediction goals. |
| G02 | Unknown Rules | Discover unfamiliar rules of a fictional world by experimenting, then use them to solve spatial puzzles. | One grid, a few hidden interaction rules, goal tiles and reset. |
| G03 | Reverse Factory | Identify a manufactured object's unknown transformation sequence from examples and intermediate observations. | A handful of reversible and irreversible transforms, short pipelines and test samples. |

## Construction and systems

| ID | Working title | Core loop | Minimal prototype |
| --- | --- | --- | --- |
| G04 | Reuse | Dismantle a previous structure and reuse its limited components to fulfill a different objective; nothing is discarded by default. | Persistent inventory, a grid, connectors, successive goals. |
| G05 | Cascade | Intervene in a network of interacting systems before failures propagate; balance interventions and trade-offs. | Small graph, visible capacity and flow, limited actions, deterministic scenarios. |
| G06 | Self-Healing Systems | Design small autonomous networks that recover from random component failures without player repair. | A graph, configurable local response rules, seeded failures and performance scoring. |

## Decision and management

| ID | Working title | Core loop | Minimal prototype |
| --- | --- | --- | --- |
| G07 | Trading Under Uncertainty | Make trades with incomplete, imperfect information; decide how much to spend on evidence before acting. | Fictional goods, order cards, few agents, limited information budget and short rounds. |

## Traffic and network puzzles

- [Traffic Paradox](traffic_paradox/README.md) — G10, mobile-first traffic-flow/route-choice puzzle inspired by the conditional Braess paradox; optional larger simulation branch. [Initial research](traffic_paradox/research.md).

## Action and dexterity

| ID | Working title | Core loop | Initial experiment |
| --- | --- | --- | --- |
| G08 | [Vector Rift](flight_action/README.md) | Auto-progress fictional flight; swipe through changing airspace, reward avoidance and optional target scoring. | Hidden 3×3 sectors with smooth animation; [research](flight_action/research.md). |
| G09 | [Threadtrail](archer_runner/README.md) | Auto-running archer: swipe to dodge, optional tap scoring, optional rope transfer to another route level. | Three-lane ground runner, then one optional scoring target and upper route; [research](archer_runner/research.md). |

See the [shared action runner design](action_runner/README.md) for a theme-independent mechanic family, swipe controls, variable pacing, relative-motion encounters and prototype requirements. Both examples are discussion drafts, not implemented. Additional candidate settings: [winter slopes](action_runner/winter_sports.md) (skiing/snowboarding), forest canopy (original primate or vine traveler), underwater, water surface and space. See [moving world, grid and settings](action_runner/world_and_settings.md). See [encounters, pacing and sensory design](action_runner/encounters_and_pacing.md).

## Parked care / observation family

- [Passive Care](passive_care/README.md) — continuous fictional garden, companion or tiny habitat with occasional optional visits. Separate side idea, not prioritized or implemented.

## Relationships

- Production + inference → G03.
- Automation + random failure → G06.
- Trade + incomplete information → G07.
- Building + repeated dismantling → G04.
- Time management + cascading events → G05.
- Discovery + experimentation → G01 and G02 (distinct abstract machine vs spatial world).
- G05 and G06 share a failure model but differ in player agency: intervention versus advance design.
- These may remain separate even if some logic could be reused.

## Existing larger concepts (not replaced)

- [Engineering Simulator](../simulators/engineering/README.md): mixed-domain building and experimentation.
- [Cafe & Restaurant](../simulators/cafe_restaurant/README.md): service, management, automation and competition.
- [Economy Simulator](../simulators/economy/README.md): actors, economic policy and systemic feedback.

## Research

See [competitor and feasibility research](research.md) when available. The key question is not merely whether a concept has competitors, but whether its player loop offers an enjoyable, distinct experience at a realistically bounded scope.

## Concept illustrations

![Original schematic illustrations of all seven game concepts](../assets/small_game_concepts.svg)

Illustrative concepts, not screenshots of existing products or finished UI designs.
