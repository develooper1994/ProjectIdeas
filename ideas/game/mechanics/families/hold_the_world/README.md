# NX02 — Hold the World

[Prototype family index](../../next_prototype_families.md) · [Mechanics lab](../../README.md)

> Design card, 2026-12-30. Original hypotheses, working game names, no implementation or commercial novelty claim. See [discussion queue](../../next_prototype_families.md) for order.

## Core mechanic: Shared gravity and selective anchor

Rotate the common gravity direction while optionally holding a single marked object still for one resolution. Move different objects to target regions.

![Original Hold the World rule and game-idea illustration](../../../assets/hold_the_world_design.svg)

## Initial rules

- Swipe to select a new cardinal gravity direction; all eligible unanchored pieces slide to a stop in deterministic order.
- Tap one eligible visible object to anchor it for the next gravity resolution. Clear anchor after resolution.
- Start with no real physics or sensor input; discrete movement is sufficient. Distinct color and shape identify goals.
- Win when the required objects occupy their matching goal cells; compare few-rotation or few-anchor records.

## Potential independent games

| Working game idea | Initial / optional human modes | Gameplay loop | Progression and replay |
| --- | --- | --- | --- |
| NX02-1 Gravity Garden | 1 | Guide two or more seeds into matching soil pockets by changing gravity. Anchor a planted seed for one move so others can travel. | Irregular chambers, new barriers and goal orders; minimum rotations. |
| NX02-2 Frozen Cargo | 1; 2 co-op later | Slide abstract crates through narrow chambers. Anchor one box to become a temporary obstacle/stop for another. Finish with all crates in correct bays. | Changing chamber topology and safe optional no-anchor routes; fewer anchor uses. |
| NX02-3 Polarity Arena | 2 local | Alternate shared direction changes and one optional anchor. Aim for your own marked goal regions without creating an unfair opening advantage. Compare cooperative version first. | Symmetric boards, alternate first turn, short rematches; score limited goals rather than capture. |

Names are placeholders; no trademark availability or market gap is claimed. The ideas change rules or decisions rather than just scenery where possible. These are alternatives, not a feature checklist or a commitment to make every title.

## Precedents and visual reference

| Reference | Overlap and implication |
| --- | --- |
| [Gravity Flip: Rotation Puzzle](https://play.google.com/store/apps/details?id=com.tutstecmobile.ninetydegreespuzzle) | Shared world rotation guides a ball; plain rotation is already established. |
| [SpinShift](https://play.google.com/store/apps/details?id=com.skylitgames.spinshift) | Rotating a maze to guide a ball; close baseline. |
| [Maze Rotator](https://www.codester.com/items/43773/maze-rotator-unity-puzzle-game) | Developer-listed rotation puzzle template, visual reference for the generic mechanic, not a competitor popularity claim. |

[![Maze Rotator creator-listing visual reference](https://www.codester.com/static/uploads/items/000/043/43773/preview/007.jpg)](https://www.codester.com/items/43773/maze-rotator-unity-puzzle-game)

Reference picture: externally hosted by the listed creator/publisher/store page; for research only, not proposed game artwork. If the image URL changes, the source and original embedded local schematic remain. No screenshot has been copied into the project's own game art.

Precedent scan is focused public descriptions, not independent gameplay testing or an exhaustive market search. Exact novelty remains unverified.

## Smallest prototype and decision gate

5×5 board, two pieces, three barriers, two goals; find layouts with and without anchor. A state-space check verifies at least one solution and that using the anchor provides a distinct decision rather than a trivial shortcut. Compare against the simpler unanchored baseline.

Track gesture/decision comprehension, attempts, perceived fairness, voluntary retries, achievements completed, and whether new layouts lead to different decisions rather than only higher difficulty. Use deterministic seeds or authored levels where useful. No mandatory online play, forced unlock, monetization, or elaborate graphics.

## Question for sequential discussion

Does choosing what stays still matter enough to justify another gesture? If not, archive rather than build another rotation maze.

**Status:** ready for design discussion; not coded, rendered as actual gameplay or playtested. No final target platform, names, exact tuning values or development commitment.
