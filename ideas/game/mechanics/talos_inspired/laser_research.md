# Laser and signal puzzle specialization

[Spatial puzzle catalog](README.md) · [Full-series audit plan](coverage_and_ip.md)

The user's strong interest in the laser puzzles merits a dedicated branch, with substantially more than turning a beam toward a receiver. The developer's [editor reference](https://taloseditor.croteam.com/device_reference/) documents relays, signal state, combiners and area effects. [Orpheus Ascending](https://taloswiki.org/wiki/Orpheus_Ascending) pushes beam mechanics and interaction complexity; [crossing/interruption reference](https://taloswiki.org/wiki/Destructive_Interference), [moving-state reference](https://taloswiki.org/wiki/Hysteresis) and [alternating timing reference](https://taloswiki.org/wiki/Clockwork) expose broad principles, not templates to reproduce. Do not replicate any named puzzle's layout or solution.

![Original beam, crossing, conversion, inversion, storage and radius concepts](../../assets/talos_mechanic_families_2.svg)

## Visual references

The [reference gallery in the spatial puzzle catalog](README.md#third-party-reference-gallery) preserves the four examples shown in discussion, including laser networks and color transformations. The original diagram above illustrates our independent candidates; externally hosted reference screenshots are not game assets.

## Subfamilies and independent game hypotheses

| Abstract principle | Original candidate or extension | Mobile interaction | Depth / progression |
| --- | --- | --- | --- |
| Connectivity / limited nodes | TP07 Firefly Thread | Drag nodes; tap connections | Branching tree, several goals, scarce relays |
| Crossings and visibility | TP08 Thread Weave | Draw routes, tap layer stitches | Blockers; mixed levels; rare bridges |
| Combination | TP09 Chroma Quilt | Drag patterns | Incompatible recipes, several outputs |
| Transformation | TP10 Mirror Notes | Tap flip stations | Sequences, parity, reversible vs nonreversible |
| Persistent stored state | TP11 Lantern Pocket | Drag charge token | Capacity, depletion, modes, two endpoints |
| Area influence | TP12 Bloom Rings | Move ring | Coverage, cancellation, exclusions |
| Selective passage | TP19 Shape Window | Place a window | Size/type per connection; compare signal-only vs object transfer |
| Multi-board dependency | TP34 Linked Gardens | Swipe between boards | Shared parts, several simultaneous conditions |
| Pulse arrival order | L01 **Rhythm Loom** | Drag delay tiles on two short tracks and replay | Equal arrival or prescribed offset; discrete ticks; no forced input timer |
| Priority / shared channel | L02 **Signal Roundabout** | Rotate symbol wheels to assign limited ticks to several flows | All clients must be served; changing capacities, queue order |
| Feedback / stable state | L03 **Glow Garden** | Tap a toggle and preview the next tick | Rules cause neighboring signals to evolve; reach a stable desired pattern rather than merely connect endpoints |
| Moving target / dynamic light | L04 **Travelling Lanterns** | Place relays on a flat diorama; preview a small cycle | Illuminate moving flowers in different windows using stationary and moving relays; no source room reconstruction |
| Flow allocation | L05 **Lantern Split** | Drag splitter ratios in discrete units | Fixed token flow budget; meet demand at multiple endpoints simultaneously, with loss on each split |
| Cascading dependencies | L06 **Unfolding Circuit** | Drag reusable connector tiles; step through visible state changes | Solving one region grants/reassigns a part elsewhere; guarantee valid transitions, avoid soft locks |

L01–L06 are additional variants for research, **not validated independent market gaps**; compare them to TP27/TP29, prior G05 Cascade, S07 optics, S09 transport and G04 Reuse rather than counting duplicates. Abstract logic signals may borrow visual language from light, colored threads, flowers, constellations or sound-symbol patterns. They need not simulate actual optics; clearly teach the game's fictitious rule. Original visual/auditory content only.

## Suggested mobile prototypes and progression

1. Minimal 2D board: drag or tap nodes; connection preview; no free camera, movement avatar or required timer; use shape plus color. Test 4–6 hand-designed original examples: one straight connection, shared node, competing goal, interference, simple alternate route and combination.
2. A separate 2.5D layered board for crossings and occlusion. Drag up/down layers with large readable indicators and optional tap-to-cycle elevation. A perspective camera can be purely visual; avoid hiding information.
3. Consider a true 3D rotating diorama with rays between ports, tap-select/tap-target interactions and snap positions if depth supports a real insight. If orbiting the camera adds friction or occludes goals, revert. Do not add a joystick.
4. More advanced games can introduce time, relay movement, storage, repeated topology, cascades and alternate solutions. Progression optional, handcraft high-quality levels first. Use a bounded state solver to validate generated abstract levels for feasibility and move counts, not to reconstruct existing solutions. Difficulty is not level size alone; measure human solve rates, insight and voluntary replay.

No prototype, exhaustive per-room audit, legal clearance or game assets have been produced.
