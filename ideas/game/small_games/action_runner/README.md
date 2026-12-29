# Motion & Encounter — Shared Arcade Mechanic Family

[Small games](../README.md) · [Vector Rift / flight](../flight_action/README.md) · [Threadtrail / archer](../archer_runner/README.md)

> Consolidated design, 2026-12-29. This document defines a theme-independent movement/encounter family, superseding earlier preferences for joystick-like control, mandatory targeting, monotonically increasing speed, large boosts and feature-heavy progression. Aircraft and archer are examples rather than the definition. Working concepts, not a development commitment or proof of originality.

## Design rules

- **Automatic movement, minimal input.** A player should understand movement and avoidance almost immediately. Use discrete swipes and at most one optional action (tap); no virtual joystick, twin-stick, manual crosshair, required throttle or complex combinations.
- **Avoidance is a complete skill, not merely failure prevention.** Surviving, clean runs, precise passages, alternative safe routes and optional near-miss challenges can score without any attacks. Do not force hits to earn speed, advance or compete. An avoidance-only run can finish and enjoy meaningful goals. Compare separate mastery records rather than making target-heavy play universally optimal.
- **Variable baseline tempo.** Progression may grow in skill and challenge over time, but instantaneous baseline speed and encounter intensity may rise, plateau or fall. Insert genuine low-pressure moving stretches and allow pause/stop. Temporary speed effects are small relative to the current baseline (or presentation only). No mandatory throttle, energy economy or speed meter.
- **Relative-motion encounters.** A moving, stationary or withdrawing fictional object can be an obstacle, an optional target, or both. Avoidance and optional hit interactions must be distinct satisfying choices. A short stylized duel/chase encounter is a candidate in any theme; no realistic weapon or combat simulation.
- **Depth without complexity.** Change route layouts, passable openings, timing and optional goals independently. Add mechanics only if they make the simple loop better. Keep camera readable while showing fluid character or aircraft animation.
- **Original games.** Draw inspiration from broad genre interactions, not named games' worlds, characters, UI, levels, music or art. Derived games can share a design grammar without becoming identical reskins.
- **Playable offline first**, single player. Optional same-seed score challenges for two or more players later. No mandatory network or progression grind.

![Original schematic of example motion models and changing tempo](../../assets/action_runner_family.svg)

See [encounters, pace and sensory design](encounters_and_pacing.md) for the expanded design grammar and prototype sequence.

## Derivation across environments

| Environment / locomotion | Meaningful distinct motion or encounter |
| --- | --- |
| Ground runner, animal or wheeled craft | Lanes, jumps, elevation, intersections and route branches |
| Air / fictional aircraft or flying creature | Altitude, corridor cross-sections, banking and brief arcade chases |
| Underwater / diver or submersible | Depth, currents, narrow passages and floating/drifting objects |
| Surface water / boat or aquatic creature | Lateral routes, wave timing, floating obstacles and currents |
| Space / fictional craft | Relative motion, freely shaped passages, drifting targets and a restrained inertia effect |

Themes are examples, not new implementation commitments. Make a new game only when its movement or decisions change the experience; do not merely swap scenery.

## Core decision loop

Read the upcoming route → choose a passage using a swipe → pass cleanly, optionally tap a marked interaction → receive immediate readable feedback → encounter the next obstacle. Every new mechanic should fit this loop without requiring a second stick or holding multiple controls.

| Aspect | Vector Rift (flight) | Threadtrail (running archer) |
| --- | --- | --- |
| Auto-progress | Fictional craft follows a curved route | Runner follows a path |
| Direction | Left/right and up/down, nine hidden positions initially | Left/right, up to jump or take clearly indicated ascent, down to slide/drop where legal |
| Optional tap | Contextual target pulse, easy alignment in highlighted zone | Fire an abstract arrow at a clearly marked scoring target |
| Avoidance | Terrain, moving gaps, alternate corridors | Ground obstacles, overhead obstacles, gaps, route changes |
| Verticality | Altitude and shapes of air corridor | Ground path, elevated path and transitions |
| Optional special action | Very short forward surge or contextual gate | Rope transfer to a visible anchor, across obstacles/gaps or onto higher route |
| First prototype | Hidden 3×3, no steering stick | Three ground lanes, jump/slide; add one optional target |
| Deferred | Full free flight, throttle, energy, focus meter | Manual aim, rope physics, open world, elaborate abilities |

Gesture semantics must stay predictable. For the archer, prefer a dedicated upward swipe at a marked ascent (preserving ordinary jump if no anchor is active), or compare an explicit marked tap interaction in a separate prototype. Do not let the same gesture trigger shoot and grapple ambiguously. For the aircraft, if a vertical swipe already changes altitude, tap is the optional target action. Start at one finger on portrait and compare landscape only if readability justifies it.

## Speed and pacing model

Let v_base(t) be a bounded speed schedule that can rise, hold or fall as the encounter rhythm changes. Actual progress speed may be v(t) = v_base(t) × (1 + δ(t)), where a small, short-lived optional effect δ returns smoothly to zero. For example, 5–10% is an initial test range, **not** a fixed tuning target. A purely visual acceleration effect has δ = 0. Keep speed and encounter density independent: fast open travel can be relaxing, slow densely packed navigation can be demanding. Start with authored low/medium/high and recovery sequences; optionally test a bounded pace director using in-game events (not biometric data), with predictable previews and clear difficulty choice. Avoid cumulative boosts or forced acceleration on success.

At higher speed, reveal hazards farther ahead, preserve time-to-react and validate that every challenge has a feasible swipe sequence. No surprise obstacles, no unavoidable failures. Tune lane transition times, readable previews and encounter density together. Speed alone is not enough to sustain progression.

## Goals, difficulty and replayability

| Skill | Example goal |
| --- | --- |
| Avoidance | Clean passage streak, distance survived, finish without collision |
| Precision | Pass through optional narrow marked openings with sufficient warning |
| Target interaction | Complete optional target opportunities, accuracy challenge |
| Route exploration | Try different branches or levels of the route |
| Timing | Reach a marked window, complete a short mission |
| Mastery | Personal bests, fixed-seed challenge, no-target mode |

Reward completed challenges and survival; do not make aggression, raw speed or repetitive grinding the only way to score. Use a small pool of authored segments first; expand into seeded combinations with reachability checks, alternative layouts and bounded speed ranges only after the loop is fun. Goals and achievements should be optional and legible. Progression changes challenge geometry and combinations instead of merely requiring more finger inputs.

## Prototype order and decision gate

1. Create **two independent tiny prototypes**, each using auto-progress and swipe-only avoidance, fixed low speed first.
2. Test bounded varying speed and readable anticipation, including low-pressure recovery stretches. If the avoidance loop is not fun alone, repair or discard the idea before adding actions.
3. Introduce one optional tap action and compare with no targets. Add stationary, approaching and retreating fictional objects one at a time with a visible bypass. The player should learn the action without a lengthy tutorial.
4. For flight, compare camera/animation and shapes before changing control complexity. For archer, test one clearly signposted automatic rope transfer, then an alternate elevated route.
5. Test small speed effects only if they add enjoyment. Compare the same encounter patterns and record collisions, misunderstood gestures, voluntary replays, comfort, target skips and perceived agency.
6. Test minimal original music with optional calm/intense layers and readable minimal visuals. Add a short abstract duel only if the same inputs remain clear. Then consider procedural generation, missions, progression, additional environments or shared reusable code. Share segment/score logic if useful; do not build a platform first.

## Status

One generic design family, two documented example concepts and several candidate environments; no gameplay code, soundtrack or playtest. Existing commercial references overlap both ideas; their exact combinations and fun have not been independently established. Prior brainstorming ideas are retained as optional experiments, not a feature backlog.
