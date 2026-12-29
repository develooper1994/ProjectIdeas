# Vector Rift — Arcade Canyon Flight

[Shared runner design (current constraints)](../action_runner/README.md) · [Small game catalog](../README.md) · [Precedent research](research.md) · [Speed and action mechanics](speed_and_actions.md) · [Game mechanics lab](../../mechanics/README.md)

> Working name, concept discussion, 2026-12-29. Independent original arcade flight concept. No development commitment or market novelty claim. The initial inspiration is the broad obstacle-avoidance runner loop, not a reproduction of Subway Surfers or any named game's assets, maps, characters or interfaces.

## Current design priority

Auto-progress, difficulty-specific speed cap in standard mode, optional recovery, separate endless-acceleration challenge, four direction swipes and at most one optional tap are the initial design. Avoidance alone should be rewarding and complete; shooting, focus, boost, speed timing and open pockets are alternatives or follow-up experiments, not required features. See the [shared runner design](../action_runner/README.md), which supersedes earlier control and mechanic preferences.

## Core proposal

Pilot a stylized fast fictional aircraft through a twisting valley. Avoid terrain and fictional hazards while choosing optional moving drone targets and flight objectives. Keep the feeling of flight rather than an aircraft skin placed on a conventional lane runner. The enjoyable decision should be **when to pursue a score opportunity, and when to let it pass to preserve control**.

![Three candidate control models](../../assets/vector_rift_control_models.svg)

### Three plausible control models

| Model | Movement | Strength | Risk |
| --- | --- | --- | --- |
| A — 3×3 airspace | Nine logical positions across horizontal offset and altitude. Directional swipes move to a neighboring position, with short smooth transitions. | Very small mobile prototype; readable planning and fair obstacle patterns. | Visible tiles and instant snaps may feel like sliding a cursor instead of piloting. |
| B — Dynamic world / hidden grid (preferred extension) | Same hidden grid and swipes; route and world bend, climb, descend and open into vast scenery. | Convincing motion without extra steering inputs. | Needs readable camera transitions and consistent collision frame. |
| C — Open vista / fork | Preserve the local grid as walls recede or paths branch into an open environment. | Perceived freedom with meaningful optional route choice. | Keep swipes and branch transitions legible. |

The 3×3 idea is a **lateral/vertical cross-section of a rolling route-relative 3D grid**, not a mandatory on-screen checkerboard. Think left/center/right × low/mid/high. A separate renderer shows perspective terrain; obstacles have depth and time-to-cross. Logical sectors can grow to 3×2, 4×3, ellipse, irregular openings or a continuous safe region. Increasing cell count is not inherently more fun.

## Moving world illusion

Keep the same logical grid while the world, route and camera move around it. The user admired the sensation of a world passing beneath the craft in Afterburner Alley; take this as broad sensory inspiration, not a reproduction of that game's levels or presentation. Narrow tunnel, curved valley, rising/falling route, open vista and suspended passage can all share exactly the same swipes. See [world movement and settings](../action_runner/world_and_settings.md). Keep visual hazards aligned to logical positions and transitions. Actual route curvature and elevation, landmarks and connected changes of location should prevent an endlessly straight or single-canyon impression. A short fictional chase/duel can create an automatic bounded acceleration beat, followed by calmer travel and optional speed easing. See [experience flow](../action_runner/experience_flow.md).

## Relative-motion encounters

Fictional objects may approach, stand still, move alongside, retreat or cross the route. If a marked clearable obstacle is both target and hazard, allow either a readable swipe bypass or an optional tap interaction. A short stylized duel/chase can occur while retaining the same gestures; optional and deferred until the simple avoidance loop works. See [encounters and pacing](../action_runner/encounters_and_pacing.md). No realistic aircraft/drone or weapon systems.

## Optional experiment: flight and focus

![Independent maneuver and focus concept](../../assets/vector_rift_focus.svg)

- Travel continuously along a stylized route. The camera follows turns of the canyon, while player-controlled horizontal and vertical offset alters the plane's trajectory and appearance.
- **Flight choice:** smoother steering keeps the game's abstract focus meter steady; large corrections temporarily widen the visual focus ring. This affects only the game score/target interaction, not real aircraft or weapons behavior.
- **Focus choice:** optional fictional training drones/energy targets use brief, clearly visible scoring windows. A manually confirmed shot, or an accessible assisted-fire option, is available when the player has a sufficient focus window. Missing a target does not immediately end the run.
- **Route choice:** encounter sequences offer a safer passage or an optional target-bearing branch. Read ahead, commit or skip. Avoid requiring the player to look in two directions at once.
- **Feedback:** speed through parallax, stylized vapor, smooth bank/pitch animation, responsive but not instantaneous direction changes, readable warning shapes, optional reduced camera movement and optional no-audio mode. Do not simulate realistic flight instruments or combat procedures.

A later optional hypothesis is a single, understandable coupling: flight correction makes target alignment temporarily harder; trying to complete a target challenge consumes attention/time that might be better spent navigating. If this interaction is frustrating on mobile, remove the focus penalty and compare. Automatically firing at everything risks making shooting a passive decoration; fully manual aim may overload touch controls. Test two input options rather than assume either wins.

## Longitudinal speed and jump replacement

Speed adds an independent timing decision to the two-dimensional corridor cross-section: at rate v, progress along the route changes over time. Compare visual speed feedback, a bounded optional burst, and an optional pulse-to-charge loop. Do not automatically accelerate on every successful target; keep a safe path at cruise speed. The action replacing a runner's jump may be a marked fictional pulse, a forward burst, or a timing-gate interaction. See [speed and action mechanics](speed_and_actions.md) for variants, fairness requirements, progression and test criteria.

![Optional pulse, burst and charge mechanics](../../assets/vector_rift_speed.svg)

## Controls and presentation

Initial camera: behind the aircraft (third person), portrait first; landscape only if readability requires it. Auto-progress, left/right/up/down swipes across hidden sectors with smooth bank and pitch animation. No joystick, twin-stick, continuous manual drag or required aiming/throttle. Optional tap for one clearly signposted target interaction. Test sector-based control before any alternative. Include reduced-roll preferences and visible, predictable assistance.

The plane banks and climbs visibly, but the controls are an arcade model. Avoid camera roll that hides hazards; use shadows, color-independent outlines and clear depth signals. Terrain is a fictional stylized desert/ice/sci-fi canyon or valley, not a mapped real location. Start with simple geometric art and original optional musical accompaniment; upgrade visual detail only if needed. A broad corridor can bend, ascend, descend and branch; flight direction is not always screen-straight. Wider/open scenery uses the same local grid. Full free flight is outside the current design.

## Game mode and progression

| Phase | Challenge | New decision |
| --- | --- | --- |
| Learn | Simple open corridor with one visible hazard, no firing requirement | Control movement and read depth. |
| First targets | One optional fictional scoring target inside a large safe opening | Choose whether to take the opportunity. |
| Fork | Two valid routes: safer passage or more challenging target path | Plan and accept tradeoff. |
| Curves | Gentle changes in route direction, corridor width and height | Anticipate movement and bank. |
| Mastery | Composite encounters with different shapes and brief focus windows | Manage momentum and optional scores. |
| Variation | Seeded route/encounter challenge, time trial or no-target challenge | Repeat with different objectives or paths. |
| Later (optional) | Short wide pocket, alternate path, custom shape | Explore bounded freer flight without requiring open-world simulation. |

Single human first, offline. Two-human idea: asynchronous same-seed score challenges or local alternating runs rather than mandatory networking. Brief fictional game-controlled duel/chase encounters are optional; multiplayer dogfights are not an MVP requirement. Goal types: finish flight, clean navigation, optional target accuracy, score streak, different routes, short time challenge. Score should reflect skill rather than monotonically rewarding raw time. Offer target-free flight challenges and practice/reset options; no forced grind/unlocks. Avoid real money, biometric monitoring, or live service requirements.

## Fair generation and scaling

Use reusable **segments**, each with route curve, corridor shape, obstacle occupancy at depth, optional scoring opportunities, and entry/exit state constraints. Represent feasible player positions separately from the visual mesh. A 3×3 discrete occupancy prototype allows a small time-expanded reachability check; every mandatory challenge must have at least one traversable state sequence at the chosen arcade transition limit. A continuous model later uses conservative safe corridors and input-range checks for the actual control model. No random impossible obstacle combinations. Reward paths can be optional and harder but visible in advance. Distinguish size, geometry, timing, camera, target density and challenge objectives as separate difficulty axes.

## Minimal playable test (not implemented)

1. Generate one curved route or straight segment in an original low-poly fictional valley; third-person camera and primitive shapes.
2. Implement nine hidden sector positions, four directional swipes, smooth positional interpolation, collisions, reset and avoidance score. Test capped speed and optional low-density recovery at the same speed, then five difficulty profiles.
3. Add one optional fictional target type and simple tap interaction; measure whether focus or speed is needed at all. Keep game rules independent of specific weapon systems, real-world procedures or realistic damage.
4. Design 5–10 small hand-authored encounters, including a safe bypass and a tempting optional target; validate reachability and readable preview across the planned speed range.
5. Compare time-to-first-success, collisions, voluntarily skipped targets, control comfort (including motion sickness), score variation and voluntary replay. Observe human players before choosing the camera/input model.
6. Only then add seeded route generation, branching, mission milestones or freer pockets. If neither mode feels good without progression rewards, revise or discard.

## Design decision still open

A strict 3×3 runner is fastest to build but risks feeling unlike flight. Full free flight is more expressive but duplicates the scope of established arcade combat and may overwhelm mobile players. **Prototype discrete 3×3 swipes first, rendered as fluid continuous movement. Keep the grid as the control abstraction while making the world bend, widen, rise and descend.** The differentiator is not canyon shooting alone: close commercial precedents already exist (see research). Test the coupling of route choice, moment-to-moment control and optional target focus rather than adding a long list of combat features. No code or playtest in this concept discussion.
