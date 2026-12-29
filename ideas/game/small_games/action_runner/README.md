# Simple Action Runners — Shared Design

[Small games](../README.md) · [Vector Rift / flight](../flight_action/README.md) · [Threadtrail / archer](../archer_runner/README.md)

> Consolidated design, 2026-12-29. This document supersedes earlier preferences for joystick-like control, mandatory targeting, large speed boosts and feature-heavy progression. Working concepts, not a development commitment or proof of originality.

## Design rules

- **Automatic movement, minimal input.** A player should understand movement and avoidance almost immediately. Use discrete swipes and at most one optional action (tap); no virtual joystick, twin-stick, manual crosshair, required throttle or complex combinations.
- **Avoidance is a complete skill, not merely failure prevention.** Surviving, clean runs, precise passages, alternative safe routes and optional near-miss challenges can score without any attacks. Do not force hits to earn speed, advance or compete. An avoidance-only run can finish and enjoy meaningful goals. Compare separate mastery records rather than making target-heavy play universally optimal.
- **Progressive baseline speed.** Both games auto-advance along a route whose cruise speed gradually increases, with a sustainable cap (or bounded mission ramps). Temporary effects change actual speed only slightly relative to the current baseline, or simply improve the sensation of speed. No mandatory manual boost, brake, energy economy or speed meter.
- **Depth without complexity.** Change route layouts, passable openings, timing and optional goals independently. Add mechanics only if they make the simple loop better. Keep camera readable while showing fluid character or aircraft animation.
- **Original games.** Draw inspiration from broad genre interactions, not named games' worlds, characters, UI, levels, music or art. The two games can share a design grammar, not an identical reskin.
- **Playable offline first**, single player. Optional same-seed score challenges for two or more players later. No mandatory network or progression grind.

![Original shared action-runner diagram: two movement models, avoidance and scoring, base-speed ramp and optional small speed effect](../../assets/action_runner_family.svg)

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

## Speed model

Let v_base(t) be a monotonically increasing, capped cruise-speed schedule during a run. Actual progress speed may be v(t) = v_base(t) × (1 + δ(t)), where a small, short-lived optional effect δ returns smoothly to zero. For example, use 5–10% as an initial test range, **not** a fixed tuning target. The baseline depends on active run time, not on target hits. A purely visual acceleration effect has δ = 0. Compare no boost, visual-only and small real effect. Avoid cumulative boosts or speed increases that punish a successful hit. The controller should stay learnable at higher speeds.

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
2. Test the baseline speed ramp and readable anticipation. If the avoidance loop is not fun alone, repair or discard the idea before adding actions.
3. Introduce one optional tap action and compare with no targets. The player should learn the action without a lengthy tutorial.
4. For flight, compare camera/animation and shapes before changing control complexity. For archer, test one clearly signposted automatic rope transfer, then an alternate elevated route.
5. Test small speed effects only if they add enjoyment. Compare the same encounter patterns and record collisions, misunderstood gestures, voluntary replays, comfort, target skips and perceived agency.
6. Only then consider procedural generation, missions, progression, more character/vehicle themes or shared reusable code. Share segment/score logic if useful; do not build a platform first.

## Status

Two discussion concepts, no gameplay code or playtest. Existing commercial references overlap both ideas; their exact combinations and fun have not been independently established. Prior brainstorming ideas are retained as optional experiments, not a feature backlog.
