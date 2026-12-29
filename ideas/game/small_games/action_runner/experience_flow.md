# Motion & Encounter — Experience Flow, Non-Monotony and Changing Locations

[Family design](README.md) · [World/grid/settings](world_and_settings.md) · [Encounter and pacing design](encounters_and_pacing.md)

> 2026-12-30. Core experience requirement: even when the player repeatedly uses the same simple swipes and optional tap, it must not feel like moving straight through a single location or performing the same emotional beat endlessly. Design hypotheses, not implemented or playtested.

## 1. Same input, evolving journey

The route must have genuine changing heading, elevation, curvature, openness and, when appropriate, branches. Keep the rolling local control grid and stable screen-relative swipe vocabulary. The world-relative route may curve in three dimensions, turn, climb, descend, enter cover and emerge into open air. Movement should be spatially coherent, not a camera shake masking a straight path. Change near/far parallax, horizon, visible landmarks, occlusion and lighting smoothly while maintaining logical collision alignment. Avoid forced extreme rolls, ambiguous up/down or invisible grid teleportation.

Also vary **where the player feels they are**. A run is a journey through connected locations, not merely a reskinned endless corridor. Minimal geometry and color can convey scale and identity; expensive photorealism is not required. Regions can have distinct spatial constraints and encounters in addition to palette changes.

| Theme | Example journey (not a fixed level) |
| --- | --- |
| Flight | Broad plateau → twisting valley → tunnel → high cliff opening → open sky |
| Winter sports | Open snowy plateau → winding slope among trees → narrow snow passage → broad valley panorama → gentle finish |
| Forest | Forest floor → dense trunks → canopy/branch route → waterfall or ravine → clearing |
| Aquatic | Shallow reef → channels → cavern → open water → rising toward surface |
| Ground traveler | Village outskirts → varied terrain → bridge/overpass → ruins → open plain |
| Space | Open space → drifting abstract formations → narrow passage → wide orbital vista |

Transitions must be readable and coherent, not random teleports or a single monotonous backdrop. A single theme can contain multiple locations; route variants may branch and rejoin. Do not copy named characters, routes, assets or locations from existing games.

![Original schematic of a curved journey through different locations and independent intensity/speed beats](../../assets/motion_experience_flow.svg)

## 2. Emotional rhythm and encounter transitions

Possible beats, not a mandatory repeated sequence:

| Beat | Experience | Spatial or sensory change | Input |
| --- | --- | --- | --- |
| Flow / wonder | Freedom, fluid motion | Open vista, long sightline, melodic background | Ordinary swipes |
| Compression | Anticipation | Route bends into a narrower passage; nearby forms move past quickly | Same swipes, visible safe path |
| Unexpected encounter | Alertness | A signposted fictional opponent or moving target appears | Avoid or optionally tap |
| Brief duel/chase peak | Excitement | Moderately higher speed if permitted, stronger motion and music, changing relative object motion | Same controls; bypass remains possible |
| Release / recovery | Relief | Opponent resolves or leaves, route opens, workload drops; optional gradual slowdown and quieter arrangement | Same swipes |
| Discovery | Curiosity | New location or branch, different elevation and landmark | Same controls |

A duel/chase should feel sudden at the level of surprise or anticipation, not introduce an unavoidable obstacle inside the input reaction window. Give distinct onset indicators and enough time for a legal response. No realistic combat operations. Avoidance remains independently satisfying.

Speed, encounter intensity, spatial constriction, audio intensity and type of motion are **separate axes**. They can reinforce each other but need not always move together. In standard mode, real speed including acceleration is always clamped to the difficulty-specific maximum; during a duel increase from a lower cruise only if headroom exists. At the cap increase sensed speed or encounter intensity rather than violate the maximum. After a peak, a smooth temporary slowdown and lower density can express relief if recovery is enabled; recovery can also leave the speed unchanged. With recovery off, no dedicated rest sequence; natural transitions, event completion and optional scene variation remain. All player runs remain finitely capped. The previously proposed endless acceleration is a bounded internal performance test only and does not drive encounter or emotional pacing. Pause and short sessions remain available.

Music should be original, with a memorable core and optional calm/intense layers; blend on musical boundaries as feasible. Shape changes, reveals and restraint may be more effective than constantly adding visual effects. Provide audio/motion controls; no manipulative compulsion or forced long sessions.

## 3. Anti-monotony by composition, not feature count

An authored segment can declare region, entry/exit state, route curvature/elevation, openness, visible landmarks, encounter type/relative motion, intensity range, speed range, recovery eligibility and audiovisual cue. Recombine a small library only after the manual prototype proves enjoyable. Use transition compatibility: no abrupt teleport, inconsistent collision frame, unreadable camera turn or impossible input; guarantee a valid continuation and readable preview over the permitted speed range.

Avoid a predictable repeated loop of identical narrow → duel → rest sequences. Prefer several valid experience arcs and deterministic seed variation: e.g. peaceful exploration that leads directly to a new area, uphill passage followed by open descent, a short encounter in a wide area, curved traversal with no opponent. Repetition of a high-intensity beat should be limited by a cooldown / variety rule; do not force a new mechanic solely to generate novelty. Introduce rare transitions with sufficient signaling. Fixed seeded challenges use the same schedule for score comparison; optional adaptation selects future compatible beats only, never changes committed encounters.

## 4. Initial tests

- Compare an identical swipe-only challenge in a straight same-place run against a coherent curved route with two or three locations; keep obstacle count and speed comparable.
- Compare a fixed-speed route with one containing a bounded encounter acceleration and optional post-event easing. Test recovery on/off and standard speed cap; optionally run a separate automated acceleration stress test to find practical hardware/engine limits.
- Compare visual-only transitions against integrated spatial and original audio transitions. Use minimal geometry, not finished scenery.
- Test awareness of location changes, perceived straightness, rhythm variety, gesture comprehension, avoidance fairness, motion comfort, feeling of anticipation/relief, voluntary replay and ability to stop comfortably. Human feedback matters more than adding content count. If variation feels distracting or repetitive, simplify and adjust sequence composition.

The first implementation should remain a very small prototype of a changing world and unchanged controls. No large engine, final soundtrack, fixed timing curve, levels or game assets have been produced.
