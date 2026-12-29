# Threadtrail — Running Archer

[Shared runner design](../action_runner/README.md) · [Focused precedent scan](research.md) · [Vector Rift](../flight_action/README.md)

> Working title, 2026-12-29. Original arcade runner concept. The user cited The Pathless as inspiration for combining fluid motion with shooting; do not reproduce its story, world, characters, art, level design, audiovisual assets or exact mechanics.

## Concept

A fictional archer continuously runs along a stylized route with multiple possible paths. The main game is readable, fast avoidance: jump, slide and move sideways. Shooting marked environmental or fictional scoring targets offers optional rewards. A rope interaction may traverse obstacles or reach a higher path without adding a joystick or manual aim.

Unlike flight, verticality is **route topology** rather than freely selecting altitude. An elevated route can exist above a perfectly traversable lower route even when there is no gap. The rope is therefore a route-selection tool, not merely a way to cross a void.

![Original ground and elevated routes with optional rope transfer](../../assets/threadtrail_routes.svg)

## Controls

- Auto-run with a difficulty-specific maximum speed and optional recovery intervals; see the [shared rules](../action_runner/README.md).
- Swipe left/right to move between lane positions. Swipe up to jump, down to slide or drop to an indicated lower route.
- Optional tap to fire at one clearly highlighted arcade target within the current interaction window; compare assisted selection with simple alignment, no crosshair or manual aim.
- Later test an upward swipe at a visibly marked anchor to perform a short authored rope transfer to an accessible raised route. If the input is ambiguous, use a separate clearly signaled contextual interaction test or remove the rope.
- No extra joystick, manual bow draw, separate climb controls, simultaneous gestures, stamina management or forced firing in the initial scope.

## Candidate encounters

| Encounter | Avoidance / route decision | Optional action |
| --- | --- | --- |
| Ground obstacles | Move sideways, jump or slide | None |
| Marked score target | Continue along a safe route or line up a window | Optional tap |
| Parallel levels | Stay on lower path or take indicated ascent | Short rope transfer |
| Terrain gap | Follow a readable bypass or designated transfer | Rope may cross a gap but a gap is not required |
| Route rejoin | Choose when to drop or merge back | None |
| Timed sequence | Select a visible opening as speed rises | Optional small speed effect |

## Moving encounters and optional chase

Approaching, stationary and receding fictional objects can be scored or avoided according to marked role. Include a brief stylized runner duel/chase against a fictional avatar only if the same swipes and optional tap remain understandable. Archer is one example of the broader [motion and encounter family](../action_runner/README.md). Other themes are not required to use a bow or ground routes. A forest canopy/vine-swinging game with an original character is a candidate variation. Start with minimal geometric art and optional original music; see [encounters and pacing](../action_runner/encounters_and_pacing.md).

## Progression

Initially one route with a few simple obstacle shapes. Add optional scoring targets; then add one upper platform, rope transfer and return path. Introduce varied branches, seeded challenges and short missions only after the gesture controls remain obvious. Use separate records for clean running, route discovery, optional target timing and total distance. No route should fail solely because an optional target was skipped. Prefer a reliable authored rope animation over realistic rope physics.

## Scope and comparison

This is a separate game candidate, not a flight-game skin. It shares auto-progress, swipes, hazard validation and scoring concepts with Vector Rift, but has grounded jump/slide and a two-level route topology. Existing titles already combine archery with running and rope with running; neither feature proves market novelty. The focused research records close examples. No implementation or playtest yet.
