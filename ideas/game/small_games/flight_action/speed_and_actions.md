# Vector Rift — Longitudinal speed and action mechanics

[Concept](README.md) · [Precedents](research.md)

> 2026-12-29 follow-up. Optional design hypotheses, not playtested. All targets and actions are fictional arcade scoring interactions. The [shared runner design](../action_runner/README.md) governs current priorities: capped automatic base speed, five difficulty levels, independently optional recovery and an optional internal acceleration stress test (not a player mode), optional slight speed changes, swipe avoidance first, optional single tap. Earlier boost/throttle/charge proposals are not commitments.

## A third movement dimension

The original 3×3 model discretizes a corridor's horizontal and vertical cross-section (x, y). Add progress along the route (s) and a controllable rate of progress v = ds/dt. Speed is a state variable, not a fourth spatial coordinate. Render the aircraft in continuous 3D regardless of whether steering is discretized. For curved corridors, s follows the local route rather than a fixed world axis.

The extra player decision is **when to arrive**, not just **where to pass**. Timed or moving gates, route forks and optional scoring opportunities can make arrival timing matter. Do not require throttle control; test constant-speed baseline, capped speed ramp and optional low-density recovery at cruise speed, visual-only and slight temporary changes before considering any speed-control input.

![Three speed and action hypotheses](../../assets/vector_rift_speed.svg)

## Replace the jump with a contextual action

The role of a jump in a runner is a well-timed alternative to ordinary lateral movement. It need not become an identical physical movement in a flight game.

| Candidate | Player action | Benefit | Risk |
| --- | --- | --- | --- |
| Pulse | Tap to clear a marked fictional breakable obstacle or collect a target score using a stylized energy pulse. Ordinary hazards remain solid; safe bypass always exists. | Timing and a different obstacle interaction. | Becomes an obligatory action everywhere if overused. |
| Burst | Tap a dedicated button for a brief bounded forward speed burst. Return smoothly to cruise. | Arrival timing, meaningful momentum and a satisfying flight beat. | Increased reaction demand, accidental activation. |
| Pulse-to-charge (deferred hypothesis) | Successful optional pulse target fills a visible small charge; player spends it on a later burst, rather than being forced to speed up on hit. | Links aim, reward and chosen risk; avoids penalizing success. | Extra resource/UI complexity, possible hoarding. |
| Rhythm gates | Some marked gates open on a visible rhythm. Cruise, accelerate or bypass to choose an arrival window. | Speed has a purpose independently of firing and scoring. | Requires readable previews and deterministic state. |
| Flow chain | Traverse optional precision gates or achieve clean flying to build a short score chain. Charge can also come from non-shooting navigation. | Multiple viable playstyles; speed as mastery rather than mandatory fire. | Combo systems may dominate basic flight. |

Prototype swipe-only avoidance first, then optionally add a clearly signposted tap pulse. Compare visual-only speed and a slight temporary effect before experimenting with charge or extra inputs. No joystick-like drag, throttle or simultaneous gestures. Never silently infer a boost from a tap intended to score a target.

## Look fast versus actually move faster

Separate presentation from simulation. A moderate, steady progress rate can feel fast through parallax, ground motion, restrained field-of-view changes, a stylized wake, and banking animation. Visual intensity is adjustable and must not obscure hazards. A genuine progress-rate change is reserved for meaningful decisions.

For fixed preview distance D, time to encounter is approximately T = D/v. Doubling speed halves reaction time if D is unchanged. This is why boosts can make the game suddenly unfair. In boosted mode, expand the preview distance according to speed, reserve an intelligible safe passage, cap duration/acceleration and avoid late surprise obstacles. If the player would have no feasible recovery path at the transition, redesign the sequence or visibly disallow boost before the commitment. Do not move obstacles invisibly or give blanket invulnerability to disguise poor design.

Example optional effect tuning, not specifications: current base speed 1.0×; short burst 1.05×–1.10×. Normal mode always has a finite cap including temporary effects. Base speed may ramp to and hold it; recovery is optional and can lower encounter density without slowing down. Acceleration beyond the playable range is an internal hardware/engine stress test only; it is bounded by documented device and runtime limits. Larger boosts or manual brake are deferred. A slower mode may make aiming easier but ought not be universally dominant: some optional gates or chains reward timed arrival, not raw speed. A higher speed should not automatically mean a higher score; reward completed challenges.

## Progressive challenge

1. Swipe avoidance and visually communicate speed; try a capped ramp and independently optional recovery after initial learning; no target action required.
2. One clearly marked optional pulse target or breakable gate beside an open bypass.
3. One open straight passage with an optional short burst; no surprise hazard.
4. A visible timing gate and two sequences with the same spatial layout but different arrival windows.
5. Charge from successful targets **or** precision navigation, voluntarily spent on a burst.
6. Introduce optional brake and combined timing/geometry challenges only after testing simpler controls.

## Prototype gates and metrics

- Compare identical original segments with constant speed, visual-only speed sensation, bounded actual burst and optional charge-linked burst.
- Check the same segment at permitted entry speeds, acceleration/deceleration states, and optional action availability. Preserve at least one feasible completion without optional shooting or boost.
- Observe wrong-action rate, avoidable and unavoidable collisions, target success, chosen boost frequency, player-reported speed sensation, control comfort and voluntary replay.
- If boost increases collision rate without adding meaningful choices or enjoyment, remove it or use only visual speed cues. Do not treat more difficulty as more fun.
- No claim that these combinations are novel; compare existing arcade flight and runner precedents before a development commitment.
