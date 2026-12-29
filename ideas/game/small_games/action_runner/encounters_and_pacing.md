# Motion & Encounter — Relative Movement, Pace and Sensory Design

[Family design](README.md) · [Flight example](../flight_action/README.md) · [Archer example](../archer_runner/README.md)

> 2026-12-29. Consolidated design hypotheses. Not an implementation or a claim of originality. All target/chase/duel examples use fictional abstract arcade objects and simplified game interaction rules.

## 1. General encounter grammar

The environment and avatar are replaceable. The central loop is continuous movement through an evolving space, recognition of encounters and choosing a readable interaction with minimal input. A scene does not have to advance along a straight route, or at a constantly increasing speed.

| Relative motion | Player experience | Example interaction |
| --- | --- | --- |
| Approaching | Encounter window gets shorter as the visible object closes in | Swipe to avoid or optionally clear a marked abstract target |
| Stationary in the world | Player advances toward it | Navigate around it, take alternate route, optional pulse |
| Moving in the same direction more slowly | Player gradually catches it | Choose to pass or interact with a visible score marker |
| Matching speed | Relative distance changes little | Short parallel movement or timing challenge |
| Receding faster | Interaction window may disappear | Let it go, choose another opportunity; do not force pursuit |
| Crossing or oscillating | Available passage changes over time | Time a swipe through a visibly safe opening |

Motion is expressed relative to the player/route, not merely world coordinates. It affects encounter timing and visual warning needs. For a simplified straight segment, closing rate is the player progress speed minus the object's signed progress speed. Treat zero or negative closing rates differently from closing encounters; avoid assuming every moving object will be reached. For curved or branching paths, compute safe passage using actual game geometry. This is abstract game timing, not real-world targeting or combat behavior.

Each encounter can independently declare one or more roles:
- **Hazard:** collision is undesirable; usually cannot be removed by the optional action.
- **Clearable hazard:** marked fictional obstruction, either dodge or clear.
- **Optional target:** score/reward opportunity, not a required collision threat.
- **Route element:** transfer, opening, fork, upper/lower path, rhythm gate.
- **Duel/chase participant:** a fictional arcade opponent/avatar with clearly readable motion and a limited encounter duration.

An approaching object that is both hazard and clearable target offers two satisfying choices: avoid it or optionally interact with it. Do not make shooting a universal solution, and do not make optional targeting necessary for ordinary survival. Avoidance-only milestones, target milestones and route milestones are independent.

![Original relative-motion encounters and variable intensity schematic](../../assets/motion_encounter_pacing.svg)

## 2. Optional arcade duel / chase

A brief duel-like encounter is a **variation of the same mechanism**, not a required separate control system or realistic dogfight simulation. Examples: two fictional flying shapes in a canyon, two runners on parallel paths, aquatic creatures in a current, or stylized spacecraft in an abstract passage. The opponent may pass by, remain ahead, move alongside or recede. The player still swipes to avoid and optionally taps a clearly indicated score interaction. A bypass or withdrawal route should be available; only separate dedicated duel challenges may require a duel objective.

Start with short scripted one-on-one game encounters against a simple fictional game-controlled opponent. Later compare local or asynchronous competition first; real-time two-player or 3+ player variants are optional and require fairness/readability work. No actual aircraft/drone systems, realistic weapons, targeting procedures, or real locations. No mandatory PvP.

## 3. Pacing: excitement, breathing room, mastery

A core objective is avoiding the feeling of straight-line travel, one location or repeated emotional tempo even when inputs stay the same. See [experience flow and scene transitions](experience_flow.md). A brief fictional duel/chase can trigger a bounded automatic acceleration when there is headroom, then a smooth slowdown as danger subsides if recovery is enabled. At the standard cap use visual/musical intensity and relative encounter motion rather than exceeding it. Surprise the player with a new event, not an unavoidable late collision.

**Current design (2026-12-30):** five selectable difficulties, independently optional recovery, finite maximum speed for normal play, and a separate internal hardware/engine acceleration stress test (not a player challenge). Recovery can occur at maximum cruise speed by reducing encounter workload or include a smooth post-encounter decrease in speed. See [world movement and settings](world_and_settings.md) for authoritative rules.

Do not confuse continuous motion with continuously increasing speed. Separate four axes:

- Baseline movement speed: can ramp and hold a difficulty-specific maximum; optional authored profiles may change it within the cap.
- Encounter density: number and spacing of upcoming hazards or targets.
- Encounter complexity: route and timing decisions, relative motion, combinations.
- Sensory intensity: music layers, animation, effects, camera and color.

A high-speed wide empty route may be restful. A slow narrow route may be demanding. With recovery enabled, sequences alternate low-pressure travel, rising challenge, peaks and recovery scheduled according to difficulty. With recovery off, no dedicated recovery schedule; ordinary route transitions and pause remain available. Recovery is still playable: cruise, admire scenery, pass a simple optional opening or collect low-risk score opportunities. Offer actual pause/quit and short mission endpoints rather than pressuring longer sessions. Comfortable optional replays matter more than session duration alone.

Start with authored pace patterns and a capped baseline, not an opaque difficulty system. Later test a lightweight optional director using observable in-game events (clean streaks, collisions in recent segments, repeated failed encounters) to schedule easier or harder **future** segments. Do not change current challenge after the player commits, remove achievements secretly, monitor physiology, or use manipulative retention systems. Let the user choose one of five difficulties, toggle recovery independently and disable adaptation. Preserve a fixed seeded pace for comparable score challenges.

Check feasibility and visual warning time across the permitted player and encounter speeds. Reserve a usable path for ordinary avoidance; speed cannot make a challenge physically impossible under the chosen swipe transition model. Test capped speed and varying encounter density at the same speed with recovery enabled or disabled; measure acceleration beyond playable speeds separately in an internal bounded stress test. Keep speed effects small and separately adjustable.

## 4. Original music and sound — design brief

Music should be memorable, rhythmically satisfying, replay-friendly and enjoyable even with minimal graphics. This is an intent, not a promise of addiction or a request to copy existing songs. No audio has been made.

- Begin with a single original short instrumental soundtrack loop and a few distinct game sound effects. Test multiple original musical moods before choosing one.
- Later add synchronized original layers: light foundation in relaxed travel, rhythmic percussion during buildup, richer instrumentation at peaks, then a natural return to the quieter layer. Adapt intensity to the gameplay state, not necessarily to raw speed. A fast quiet vista can use a calm arrangement.
- Optional success, avoidance and route-transition sounds should be distinguishable, musical but not intrusive. Do not rely on sound alone for essential gameplay cues.
- Add independent music/effects volume, mute, and optional reduced sensory intensity. Avoid tiring repetition and forced sound or manipulative reward loops.
- Use licensed or original assets only. No reconstruction of the soundtrack of any inspiration title. Create original audio when the prototype actually needs it.

## 5. Minimal visual direction

Prototype with geometry, solid/limited palette, silhouette-readable avatar, simple terrain and clear warning/target markers. Distinguish hazard/target/route through shape and animation as well as color. Use depth cues, smooth motion and a restrained camera rather than visual clutter. Low-detail scenery, gradients and simple lighting can become attractive by composition; elaborate vistas or realistic art are optional later enhancements, never a prerequisite for a fun prototype. Support reduced motion and disable distracting speed effects.

## 6. Test order

1. Generic geometric movement + swipe avoidance, stationary obstacles, fixed cruise.
2. Add approaching, same-direction/retreating and lateral encounters; ensure fair previews and meaningful no-hit play.
3. Add one optional tap for fictional target scoring/clearable obstacle.
4. Add five profiles with optional recovery at capped speed; measure perceived comfort, fairness, collisions and voluntary replays, not just session length.
5. Compare optional short duel/chase with normal route segments.
6. Test original audio loop and simple visuals independently; music can be toggled off without making play inaccessible.
7. Only then specialize the good core into ground, forest, air, underwater, surface-water or space themes. Do not engineer a universal engine first.

## Focused design precedents

- Valve's [AI Systems of Left 4 Dead (2009 presentation)](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) describes alternating player-pressure peaks and low-pressure periods. This is a conceptual precedent for variation in intensity, not a design or implementation to copy.
- Audiokinetic's [Wwise Project documentation](https://www.audiokinetic.com/download/documents/WwiseProjectAdventure_en.pdf) describes dynamic musical arrangements and synchronized interactive layers. Use the broad idea with original compositions, not the demo assets; no specific middleware is required.

These are focused references, not a full market or music research survey. Design hypotheses and tuning need playtest validation.
