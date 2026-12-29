# Motion & Encounter — Prototype and Hardware Validation

[Family design](README.md) · [World/grid/settings](world_and_settings.md) · [Experience flow](experience_flow.md)

> 2026-12-30. Revised scope decision: endless acceleration is an optional engineering experiment, **not a player-facing game mode**. Normal play always has a finite maximum speed. No prototype, benchmark or supported hardware results exist yet.

## 1. Separate playable speed and engineering limit

A theoretical unbounded increase is neither a realistic hardware requirement nor a useful human difficulty mode. Separate two ceilings:

- **Playable maximum:** per difficulty and control/encounter profile, validated for readability, achievable swipe sequences, player comfort and fairness.
- **Technical operating boundary:** measured for a specified device, build, display setting, scene complexity and workload. Includes numeric range, frame-time stability, input/simulation timing, collision correctness, streaming, memory and thermal behavior.

The playable maximum must be below the validated technical envelope with a sensible margin. A low-end device should use an appropriate quality profile rather than change simulation timing or competitive scores silently. If a validated performance budget cannot be maintained, lower visual detail first; if necessary, explicitly use a less demanding supported configuration. Never use hardware capability alone to set playable maximum speed. All normal speed effects, including a sudden fictional chase/duel, remain inside the difficulty's validated cap.

The historical name "endless acceleration" can refer to an optional internal ramp/sweep, but it must have a hard test envelope, a time/resource budget and clear automatic/manual stop conditions. It need not be exposed in player settings, included in the product or developed at all if ordinary profiling is sufficient.

## 2. Internal stress-test candidates

Start with an automated scripted run or reproducible replay and the simplest representative grid/route. Sweep requested speed stepwise or smoothly inside a configurable finite range. Record conditions and results, not just peak speed. Test a realistic mixture of straight and curved segments, region changes, visible hazards and independently moving fictional objects; compare representative low/mid/high device profiles when available.

| Measurement | What to validate |
| --- | --- |
| Frame-time percentiles / dropped frames | Stable response and rendering against the selected frame budget |
| Simulation and input timing | Time-based progress and swipe transitions remain consistent across frame rates; no backlog that invalidates the result |
| Collision and route validation | No missed intersections at high speed, invalid states or impossible ordinary-play layouts; compare with a reference path |
| Streaming / memory | Upcoming segments available before use; no missing visuals, memory growth, allocation spikes or exhausted buffers |
| Numeric stability | Stable route-relative coordinates and finite values; avoid overflow/precision loss in long runs |
| Resource / thermal budget | Stop on measured resource limits, device slowdown, thermal/system warnings or preconfigured run duration |

Test only inside documented hardware/runtime limits; stop at first sustained threshold failure, invalid simulation state, missing geometry/collision error, instability or manual cancel. Do not intentionally drive hardware beyond safe operating conditions. Use fixed-time simulation or a tested equivalent independent of render rate, and swept/correctly sampled collision checks appropriate to the grid so high displacement does not silently skip hazards. Specific thresholds are chosen after selecting a prototype engine and target devices, not invented here. Label results by device/build/settings; a benchmark result never becomes a gameplay promise.

## 3. Correct scope: prove experience before building a framework

The most important hypothesis is whether unchanged simple inputs can deliver a convincing, varied journey. Do one generic vertical slice first, not separate aviation/archery/forest/underwater games simultaneously:

1. Primitive rolling 3×3 cross-section and automatic longitudinal movement; four swipes, no joystick. Avoid stationary objects, with smooth visible motion.
2. Same exact controls and comparable obstacle patterns on a curving 3D route through three simple connected spaces (e.g. open → constricted → different open vista with ascent/descent). Compare to a straight single-place baseline.
3. Add just one approaching fictional object that can be dodged or optionally cleared with one tap. Check avoidance-only goals and target interaction separately.
4. Add one short stylized encounter peak with bounded speed change and a low-pressure release. Compare recovery on/off. Tune one middle difficulty first; five calibrated menu profiles follow only when the loop works.
5. Add minimal original soundtrack loop/color/shape feedback once the moving world is readable. Compare with audio off. Test route variety with a tiny authored segment library; keep seed and segment IDs to repeat failures exactly.
6. Measure human experience and ordinary device performance. Run the optional internal acceleration sweep only if it helps resolve a real technical question.
7. Specialize into an original game theme only after the common experience demonstrates sufficient enjoyment. Reuse the small segment/transition logic as needed; do not first build an all-purpose game engine.

A fair obstacle preview, deterministic seed, same controls, and separate clean-run/target records help distinguish skill from arbitrary random variation. A new feature must improve perceived flow, meaningful choice, emotional contrast, replayability or accessibility; otherwise remove it or defer it. Avoid forced rewards or a score system that incentivizes discomfort.

## 4. Decision criteria

Before expanding: can a new player infer swipes quickly without a complex tutorial? Does changing geometry and location genuinely feel like a journey? Is avoidance fun without firing? Does an optional encounter peak and release improve rhythm rather than make controls frustrating? Can comparable runs be repeated and diagnosed? Can representative target devices maintain fair, responsive ordinary play?

Record qualitative observations plus gesture errors, collisions (including impossible ones), voluntary replay, motion comfort and performance measurements. No arbitrary numerical fun score or final target set until testing; no claim of market originality. If the simple version fails, revise the core or stop. Scope above is a proposal; no gameplay, soundtrack or benchmark data has been generated.
