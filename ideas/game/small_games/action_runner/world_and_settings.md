# Motion & Encounter — Moving World, Logical Grid and Settings

[Shared design](README.md) · [Encounters and pacing](encounters_and_pacing.md) · [Flight example](../flight_action/README.md)

> 2026-12-30. Current design decision: constrain the character to a small route-relative 3D grid and make the world change around it. Supersedes prior suggestions to use free steering. Design only, no implemented prototype.

## Control space vs. perceived world

Start with a rolling logical grid: x = lateral slot, y = vertical slot, z = longitudinal sequence of upcoming slices. Forward progress along z is automatic, not a third manual control. A 3×3 cross-section is a starting example, not a limit; unavailable slots may be masked for ground and water surface. Swipes move between legal adjacent slots; smooth interpolation and thematic animations render continuous movement. Ground jumps, canopy shifts and rope transfers are authored legal transitions.

Keep logical positions, collision shapes and the rendered route aligned when the reference frame bends or rotates. The visible environment and camera can move/recenter around the character, but the mapping must stay consistent and screen-relative swipes predictable. Do not show a checkerboard or imply unrestricted exploration. Branches may provide actual route choice using the same inputs.

![Original moving world and small logical grid schematic](../../assets/motion_world_grid.svg)

| Route segment | Sensation | Visual cues |
| --- | --- | --- |
| Straight narrow tunnel | Confinement and speed | Near walls, passing silhouettes |
| Curving valley | Gliding above the world, heading changes | Curved route, terrain, distant horizon |
| Ascent/descent | Rising or falling | Height cues, horizon, parallax |
| Opening into broad scenery | Freedom, scale, long view | Walls recede, open landmarks |
| Over empty space | Suspension, depth | Distant ground, shadows, restrained camera |
| Forest canopy | Branch-to-branch movement | Trunks, vines, levels, gaps and sky openings |

The user admired the sensation of ground-relative motion in Afterburner Alley ([focused precedent scan](../flight_action/research.md)). Use that as broad sensory inspiration, not a recreation of its content or interface. Same grid, changing world. Start with geometric terrain, silhouette markers and simple lighting; prioritize hazard legibility, stable gestures and optional reduced camera motion.

## World continuity beyond one location

Route geometry must actually change in 3D (curve, climb, descend, bank, branch), not simply translate textures forward. Build connected sets of locations with legible visual transitions: tunnel to valley to open plateau, forest floor to canopy to clearing, underwater cave to reef to deep open water. Preserve local grid and screen-relative swipes through the transition. Use landmarks, sightline changes and near/far parallax to make each region distinguishable. See [experience flow and scene transitions](experience_flow.md).

## Winter slope candidate

A skiing/snowboarding variant can use downhill automatic progress, swipe-based lateral lane changes, optional jump timing and varied slope geometry. The same grid persists across wide pistes, woods, narrow passes and open snowfields. See [winter sports](winter_sports.md) for the separate concept and research. No realistic skiing instructions or simulation commitment.

## Five difficulty levels and independent settings

Values below are proposals, not tuning specifications. All five levels are selectable; no forced unlock. Difficulty may change normal maximum speed, encounter density, timing and combinations, while preserving feasible swipe sequences.

| Level | Difficulty | Encounter profile | Recovery when enabled |
| --- | --- | --- | --- |
| 1 | Relaxed | Broad openings, isolated obstacles | Frequent, spacious |
| 2 | Easy | Gentle combinations | Regular |
| 3 | Normal | Mixed motion and routes | Balanced |
| 4 | Hard | More demanding timing | Less frequent |
| 5 | Expert | Challenging combinations | Shorter/rarer, still genuine |

- **Difficulty:** selectable 1–5. Each standard difficulty has a finite maximum actual speed, including any temporary effects. Cruise may ramp to that ceiling and hold it.
- **Recovery intervals:** independent On/Off. When on, the chosen difficulty influences duration, frequency and encounter density. When off, no deliberate low-pressure recovery schedule; natural route transitions and manual pause remain. Default On is a proposed UX choice, not a requirement.
- **Playable speed:** always finite and capped for each difficulty, including encounter-triggered acceleration. Recovery can slow down afterwards. A fixed maximum-speed-from-start preset may be tested at a finite playable cap. No public endless acceleration mode, option, leaderboard or requirement. The former endless-acceleration idea is a developer-only stress test: sweep requested speed over a bounded range and stop at measured device/engine limits. It may be abandoned if not informative. See [prototype validation](prototype_validation.md). Record normal scores by difficulty and recovery setting.
- **Comfort and audio:** independent controls, not a difficulty penalty.

Recovery primarily means less workload; a smooth post-event slowdown is an optional expressive beat, not a requirement: at maximum cruise speed, an obstacle-light open route, clear view and calmer original music can offer a respite. Keep intensity and speed independent. No hidden changes once the player commits to an encounter.

![Original player settings and separate internal stress-test schematic](../../assets/motion_settings.svg)

## Forest candidate

An original agile primate or vine-swinging traveler moves through trunks, undergrowth, branches, canopy and sky openings. The local grid represents legal positions or predefined transfer arcs. Swipe to avoid trees/roots, shift a layer, jump or follow a clearly marked vine transfer. A forest variant derives its distinct feel from vertical route topology, closeness of branches and alternating narrow/open canopies. Optional score objects need not involve attacks. Use an original character and world, not an existing named character or adaptation. No separate game commitment yet.

## Prototype gates

1. Primitive grid occupancy, automatic progress, swipes and collision validation.
2. Same inputs and equivalent encounter layout in straight tunnel, curved valley, ascent/descent and broad open vista; test whether the perceived movement and height differ without confusing controls.
3. Check reachable transitions, visual warning time, motion comfort and reduced-motion option.
4. Test five profiles, each with finite speed cap, and recovery on/off. Compare unchanged speed with optional easing; verify standard cap is never exceeded.
5. If useful, run an internal acceleration stress sweep, separate from human play. Bound it by tested hardware, timing, streaming, precision and stability limits; stop when thresholds fail. Do not tune normal encounters around unplayable speeds.
6. Specialize forest or flight only after the core is enjoyable. Add optional original audio and target/route actions afterward; do not build a universal engine first.

No final speed values, grid size beyond the initial example, forest character, implementation API or timings are prescribed. Playtests remain necessary.
