# Spatial puzzle lab — Talos Principle series research and independent mini-game candidates

[Mechanics lab](../README.md) · [Mobile-first design](../../mobile_first_design.md) · [Laser subfamilies](laser_research.md) · [Coverage workflow](coverage_and_ip.md)

> First mechanic-level audit, 2026-12-30. This is an independent concept archive, not a design of a Talos game, not a reproduction of any room or solution, and not an implementation. Names are provisional. There are 39 original candidate concepts derived from broad interaction classes; some intentionally build on existing ProjectIdeas ideas rather than count as new inventions. Solo first; local two-player and 3+ optional only if an independent fair co-op rule benefits the concept. Read the [coverage plan](coverage_and_ip.md) for the distinction between a mechanic inventory and an exhaustive per-room review.

## Shared design

- Direct touch, meaningful decisions, no required joystick. Use tap, swipe, drag, rotate or simple hold/release; tap-to-move, fixed/isometric views and inspectable 3D are alternatives, not features to implement together.
- Each candidate can be a standalone puzzle app or part of an optional collection. 2D is the cheapest baseline, 2.5D adds layered spatial feedback, 3D can be justified when depth is itself part of the problem. A fixed camera or orbitable diorama is preferable to mandatory dual control.
- Progressive difficulty preferred: introduce a rule, add one constraint, combine known rules, vary topology and goals, optional mastery. Handcraft the first handful of levels; for procedural challenges validate reachability/solution, detect trivial or duplicate states and test human insight. No puzzle must rely on copied level arrangements or require paid hints.
- Keep undo/restart, clear cause/effect animation, color-independent shape/pattern labels, readable large touch targets, 30–180s trial levels as hypotheses, no forced timer where timing is not the core. Challenge metrics are optional move count, clean routes, useful alternate solutions, logical insight.
- All illustrations below are original abstract sketches, not screens or source-level diagrams; no art, code, music or text from the referenced games is used.

## Third-party reference gallery

The externally hosted images below match the visual subjects shown during the design discussion. The original chat's automatically selected image URLs were not available to recover, so these are newly resolved, traceable references, not verified pixel-identical copies. They remain third-party research references, not game assets or a license grant. They are linked rather than copied into the repository; a remote host may change or block display. Original local diagrams remain available offline.

### Laser networks and connections

[![Laser networks and connections](https://cdn.mos.cms.futurecdn.net/uZkQAraA7yztNAjTEQe4s9.jpg)](https://www.pcgamer.com/if-you-like-metaphysical-nonsense-and-weird-architecture-the-talos-principle-2-should-be-right-up-your-alley/)

Source: [PC Gamer](https://www.pcgamer.com/if-you-like-metaphysical-nonsense-and-weird-architecture-the-talos-principle-2-should-be-right-up-your-alley/) · [Direct image](https://cdn.mos.cms.futurecdn.net/uZkQAraA7yztNAjTEQe4s9.jpg). Observe network readability, junctions and visual contrast; not a source layout to reproduce.

### Color transformations

[![Color transformations](https://estnn.com/app/uploads/2023/11/The-Talos-Principle-2-RGB-converter.webp)](https://estnn.com/the-talos-principle-2-rgb-converter-how-to-use-it/)

Source: [ESTNN](https://estnn.com/the-talos-principle-2-rgb-converter-how-to-use-it/) · [Direct image](https://estnn.com/app/uploads/2023/11/The-Talos-Principle-2-RGB-converter.webp). Observe the distinction between incoming and outgoing signals; create independent symbolic rules.

### Gravity and space

[![Gravity and space](https://cdn.staticneo.com/ew/4/43/Talos_Principle_2_Verdant_Canyon_21.jpg)](https://www.neoseeker.com/the-talos-principle-2/walkthrough/Verdant_Canyon)

Source: [Neoseeker](https://www.neoseeker.com/the-talos-principle-2/walkthrough/Verdant_Canyon) · [Direct image](https://cdn.staticneo.com/ew/4/43/Talos_Principle_2_Verdant_Canyon_21.jpg). Observe spatial orientation and depth; do not reconstruct the room.

### Geometric connections

[![Geometric connections](https://indiegameculture.com/wp-content/uploads/2023/11/the-talos-principle-2-tetromino-puzzles.jpg)](https://indiegameculture.com/guides/the-talos-principle-2-puzzle-design-guide/)

Source: [Indie Game Culture](https://indiegameculture.com/guides/the-talos-principle-2-puzzle-design-guide/) · [Direct image](https://indiegameculture.com/wp-content/uploads/2023/11/the-talos-principle-2-tetromino-puzzles.jpg). Observe the broad idea of shapes connecting routes; derive original geometry and goals.

## Candidate catalog

### State, constraints and selective access

![Original schematic examples for State, constraints and selective access](../../assets/talos_mechanic_families_1.svg)

| ID | Reference principle | Working title | Original touch loop and objective | Progressive variations |
| --- | --- | --- | --- | --- |
| TP01 | Pressure plate | Weighted Orchard | Drag fruit tokens with different weights onto garden pads. Keep two changing weight ranges satisfied while delivering a third fruit. | Exact/range weights, shared fruit, different pad shapes; fewest moves. |
| TP02 | Switch / persistent state | Flip Mosaic | Tap a tile; it changes its state and the state of a visibly linked neighbor. Match the target pattern with a limited number of flips. | Linked groups, irregular graphs, staged target patterns. |
| TP03 | Blue door / AND–OR activation | Gate Duet | Touch two marked controls to compose a rule governing colored seed routes. Deliver seeds to two pots without closing the others' path. | AND/OR and reversible conditions, shared controls, multiple exits. |
| TP04 | Keys / access order | Key Caravan | Drag symbol tokens to matching locks on a branching map. Each used token changes one other token's symbol, so order matters. | Symbol transformations, limited reusable keys, alternate routes. |
| TP05 | Jammer / temporary suppression | Quiet Circuit | Tap one noisy toy gear to pause it for one turn; neighboring gears keep turning. Align all marked symbols at once. | Multiple cycles, one shared pause budget, irregular links. |
| TP06 | Purple barrier / selective passage | Parcel Sieve | Slide packages across a network of visible filters. Each filter permits a different shape or tag; exchange one tag at marked stations. | Multiple attributes, constrained return paths, minimal transfers. |

### Connection, light and signal transformation

![Original schematic examples for Connection, light and signal transformation](../../assets/talos_mechanic_families_2.svg)

| ID | Reference principle | Working title | Original touch loop and objective | Progressive variations |
| --- | --- | --- | --- | --- |
| TP07 | Emitter, laser, receiver, connector | Firefly Thread | Drag a limited set of firefly relays between glowing gardens. Connect compatible single-shape signals without leaving a flower unserved. | Branching, distance limits, two incompatible signal families, efficient networks. |
| TP08 | Interruption and crossing of beams | Thread Weave | Draw two colored ribbons on a board. Crossings cancel both unless you place a limited raised stitch. Complete both woven patterns. | Multi-layer paths, scarce stitches, irregular outlines. |
| TP09 | RGB converter / combination | Chroma Quilt | Slide two patterned patches into a loom; the output follows a visible symbol-combination table. Fill a small quilt using every patch. | More symbols, asymmetric recipes, multiple valid orders; not a real RGB model. |
| TP10 | Inverter / transformation | Mirror Notes | Tap flip stations that reverse a short sequence of notes-as-symbols; route sequences to matching endpoints. | Composition of reversal and rotation, branching, fewest conversions. |
| TP11 | Accumulator / persistent portable state | Lantern Pocket | Pick up a finite charge token at a fountain, then drag it to a remote flower. Every use consumes one notch; use recharging stations wisely. | Several charge types, depletion, shared stations, least wasted charge. |
| TP12 | Activator / radius effect | Bloom Rings | Place limited magical rings on a flower board; inside a ring tiles bloom while overlapping rings cancel. Cover exactly the marked flowers. | Variable radius, exclusion tiles, count of rings, irregular shapes. |

### Space, elevation, force and transport

![Original schematic examples for Space, elevation, force and transport](../../assets/talos_mechanic_families_3.svg)

| ID | Reference principle | Working title | Original touch loop and objective | Progressive variations |
| --- | --- | --- | --- | --- |
| TP13 | Hexahedron / multifunctional object | Useful Pebbles | Drag a few differently shaped pebbles. Each can support a bridge, weigh down a pad or fill a gap, but never do two jobs at once. | Limited shapes, recovered pieces, alternate goal orders. |
| TP14 | Hexahedron stacking / elevation | Cloud Steps | Stack irregular soft blocks into a path between floating platforms; stairs must remain walkable and the used blocks are limited. | Different heights, asymmetric shapes, multiple routes. |
| TP15 | Fan / movement by field | Paper Breeze | Swipe to rotate painted wind arrows, then release paper boats on a tiny pond. Reach different docks while keeping the boats apart. | Two boats, currents, sequential gusts; no continuous aiming. |
| TP16 | Detachable fan / relocating scarce actuator | Borrowed Wind | Move a single wind token among fixed islands. Each island's wind points differently; send seeds through a multi-stop route. | Several launch pads, return choices and move budget. |
| TP17 | Platform / transport support | Tray Trip | Drag a tray along marked slots; rearrange its multi-shaped cargo without letting pieces overlap or lose a delivery slot. | Capacity, asymmetrical layouts, multiple stop orders. |
| TP18 | Ladder / levels | Upstairs Paths | Tap links joining colored floors on a layered map. Carry two differently sized tokens to destinations using limited vertical connectors. | One-way stairs, height limits, reversible routes. |
| TP19 | Driller / selective aperture | Shape Window | Slide patterned windows along a partition to pass small shapes but not large ones. Move the windows between rooms to deliver a set. | Size and shape filters, reusable openings, simultaneous tasks. |
| TP20 | Gravshifter / local gravity | Tilt Islands | Swipe individual floating islands to change the direction that only their tiles slide; adjacent islands keep their own direction. | Local gravity, transfers at boundaries, multiple zones and goals. |
| TP21 | Rail drone / powered moving carrier | Track Parade | Tap marked stops to queue a cargo cart on a looping toy track. Pickup and unloading occur automatically at the selected stops. | Two interlocking loops, limited capacity and arrival windows. |
| TP22 | Rotating platform / orientation changes adjacency | Turntable Terrace | Rotate round terraces with asymmetric openings to connect paths for colored tokens; a linked terrace can counter-rotate. | More terraces, partial links, alternate access orders. |
| TP23 | Teleporter / discontinuous travel | Skipstone | Tap distant marked stones to hop between them. Each jump changes which stones light up; collect all stars and finish on the right stone. | Finite jumps, changing destinations, split paths. |
| TP24 | Clone / control transfer | Many Hands | Tap one of several stationary garden caretakers to become active; their unique movement shapes and retained local inventories matter. | Different abilities, changing availability, reusable bodies; compare NX01 rather than count it twice. |
| TP25 | Swapper / item exchange | Trade Rack | Drag a tool token into a rack to exchange it for a different shaped token. Reach a desired configuration while retaining the tokens needed for future trades. | Exchange graph, nonreversible offers, limited storage and moves. |

### Time, scheduling and moving obstacles

![Original schematic examples for Time, scheduling and moving obstacles](../../assets/talos_mechanic_families_4.svg)

| ID | Reference principle | Working title | Original touch loop and objective | Progressive variations |
| --- | --- | --- | --- | --- |
| TP26 | Guard / cyclic moving obstacle | Clockwork Crossing | Tap stepping stones to move a toy through timed rolling obstacles. Turn-based preview makes safe timing a planning decision. | Several rhythms and route branches; optional no-timer mode. |
| TP27 | Buzzer / intermittent occlusion | Shadow Lanterns | Slide small shade discs across marked tracks. Illuminate plants during their required distinct phases without overlapping shadows. | Intermittent light, multiple phases, shared shades. |
| TP28 | Turret / directional periodic hazard (abstracted) | Spinning Light | Swipe a colored marble between safe pockets while sweeping abstract light sectors periodically change direction. Contact with light resets the marble; no weapons or realistic tactics. | Visible rhythm, safe forecast, different board geometries. |
| TP29 | Recorder / replay of past actions | Echo Courier | Draw one short delivery route; a ghost repeats it in discrete ticks while you tap a different courier's route. Synchronize two deliveries. | One echo first, shared timing, later offset and original levels; link existing NX04. |
| TP30 | Recorder pause points / synchronization | Hold the Beat | Place wait symbols on a tiny timeline of moving toys, then press play. All arrivals must meet visible windows. | Multiple cycles, limited holds, variable timing windows. |
| TP31 | Reawakened rewind / changed history | Second Seed | Solve a short turn puzzle with one optional rewind that keeps one harmless planted seed while reverting other moves. Discover the moment when rewinding creates a new opportunity. | State history branches, persistent marker, undo always available separately. |

### Shape, clues and metapuzzles

![Original schematic examples for Shape, clues and metapuzzles](../../assets/talos_mechanic_families_5.svg)

| ID | Reference principle | Working title | Original touch loop and objective | Progressive variations |
| --- | --- | --- | --- | --- |
| TP32 | Sigil arrangement / tetromino packing | Patch Cabinet | Drag and rotate irregular fabric patches to fill changing silhouettes; each patch has a marked edge that must face a matching neighbor. | Polyomino sizes and nonrectangular outlines, optional edge constraints. |
| TP33 | Tetromino bridges / connected path | Island Stitch | Drag irregular stepping platforms to connect several little islands. A bridge must touch the required ports and leave some water free. | Limited pieces, loops, branching targets; no copied shapes or bridge layouts. |
| TP34 | Pandora-like cross-area signal dependency | Linked Gardens | Swipe between three independent small garden boards; a shared relay token can belong to only one board. Make all three final states compatible. | More boards, transferable resource constraints and changing goals. |
| TP35 | Prometheus-like guided exploration | Lantern Chase | Observe a briefly appearing friendly light, infer its repeating route from landmarks, and tap its predicted next stop. | Different route shapes, information windows, optional untimed memory mode. |
| TP36 | Sphinx-like clue interpretation | Clue Atlas | Read short original symbolic clues and tap landmarks on a miniature map. The chosen subset must satisfy all clues. | Relative positions, patterns, deduction with incomplete clues; hint tiers. |
| TP37 | Continuous cluster / Hexahedron-style interdependent puzzles | Puzzle Courtyard | Complete short original rooms inside one connected toy garden. Each solution alters which shared tiles or objects the next room can use. | Two rooms first, branching dependencies, reuse and reverse order; avoid duplicating NX or TP34. |
| TP38 | Optional hidden stars / secrets discovered across areas | Pocket Constellation | Inspect a miniature diorama by tapping viewpoints; collect visible fragments that form a coherent new symbol. A clue always indicates where to look. | New mini scenes, changed viewpoint, optional no-hint achievement. |
| TP39 | Terminal text challenges / text adventure (ancillary) | Story Tiles | Arrange original short event cards into a coherent fictional story that meets several logic clues, then choose an ending. | Branching constraints, ambiguous clues with multiple valid endings; not Talos dialogue. |

## Recommended first tests (not a commitment)

| Priority | Candidates | Reason and dimensional hypothesis |
| --- | --- | --- |
| 1 | TP07, TP08, TP09, TP10 | Distinct signal, interference, combination and transformation reasoning; start 2D, compare layer-based 2.5D for intersections |
| 2 | TP11, TP12, TP19 | Stored state, influence zones and selective aperture; concise drag/tap prototypes, clear visual state |
| 3 | TP20, TP22, TP23, TP25 | Local gravity, rotating topology, discontinuous movement, resource exchange; 2.5D where orientation helps; compare simpler 2D |
| 4 | TP29, TP30, TP31 | Time and causal state; overlap with [Echo Relay](../families/echo_relay/README.md), use shared discrete test harness where relevant |
| 5 | Remaining families | Broader coverage, evaluate each on its own merit; some are combinations or exploratory meta-activities |

Cross-check [G02 Unknown Rules](../../small_games/README.md), [science/minigame inspiration](../inspiration_sources.md), [NX01 Contact Relay, NX02 Hold the World, NX03 Pulse Swarm, NX04 Echo Relay, NX05 Moving Boundaries](../next_prototype_families.md) and [scalable progression](../progression_and_topology.md) before adding duplicates. Keep old IDs authoritative for the same mechanic. No prototype was built and no claim of commercial novelty or proof of replayability is made.
