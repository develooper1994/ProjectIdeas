# NX01 — Contact Relay

[Prototype family index](../../next_prototype_families.md) · [Mechanics lab](../../README.md)

> Design card, 2026-12-30. Original hypotheses, working game names, no implementation or commercial novelty claim. See [discussion queue](../../next_prototype_families.md) for order.

## Core mechanic: Touch-mediated control transfer

Carry a visible control marker across a route by contacting and deliberately transferring to eligible movement-capable objects. Keep identity and physical momentum as separate design variables.

![Original Contact Relay rule and game-idea illustration](../../../assets/contact_relay_design.svg)

## Initial rules

- One controlled object at a time; eligible contacts are clearly highlighted.
- Four direction swipes or a simple flick (compare separately). At contact, tap to transfer; compare automatic transfer only if timing adds no value.
- New object becomes the controller; the old object initially stops or becomes inert. Persistent old momentum is a later separate experiment.
- Win by moving the control marker to the designated exit or completing a chosen chain. Wrong contacts can be bypassed; no unavoidable transfer.

## Potential independent games

| Working game idea | Initial / optional human modes | Gameplay loop | Progression and replay |
| --- | --- | --- | --- |
| NX01-1 Marble Relay | 1; local 2 later | Flick a marble across a compact arena, then transfer control at eligible contact. Marble type changes rolling or braking behavior; aim for an exit in few transfers. Source family: traditional marbles + contact transfer. | New surface/goal shapes, moving marbles, routes; clean chain and limited-shot scores. |
| NX01-2 Body Hop | 1 | Top-down abstract avatar crosses platforms by touching a stationary token with a different movement pattern (step, glide, jump). Exact contact and destination traits are visible before switching; alternate routes are genuinely different. | Short route puzzles; new geometry, rule combinations, minimal transfer achievements. |
| NX01-3 Relay Sprint | 1; 2 alternating | A short sequence of moving carriers crosses an arena; transfer to the next reachable carrier at the right moment. Old carriers continue their scripted movement; the control marker, not a particular body, must reach the end. | Timed windows, moving barriers, seeded short courses; timed score or safe transfer streak. |
| NX01-4 Relay Duel | 2; 3+ deferred | Each participant begins with their own marker and a set of neutral carriers. Alternate transfers; contest arrival at separate goals with symmetric starting options. No forced stealing, elimination or network in first test. | Board topology, route density, symmetric seeded rematches; optional cooperative relay instead. |

Names are placeholders; no trademark availability or market gap is claimed. The ideas change rules or decisions rather than just scenery where possible. These are alternatives, not a feature checklist or a commitment to make every title.

## Precedents and visual reference

| Reference | Overlap and implication |
| --- | --- |
| [Ctrl Alt Ego](https://mindthunk.com/) | Remote consciousness transferred among devices with different capabilities; control identity transfer is established. Not our touch-timing arcade design. |
| [The Swapper](https://store.steampowered.com/app/231160/The_Swapper/) | Cloning and transfer into other bodies; strong conceptual overlap. Do not copy its story/world/levels. |
| [Beswitched](https://www.newgrounds.com/portal/view/890771) | Swaps physical properties between objects/character; related but properties rather than control identity. |
| [Collide-a-Ball 2](https://www.nintendo.com/us/store/products/collide-a-ball-2-switch/) | Collisions/timing as puzzle goal; adjacent physical interaction, not evidence of same control transfer. |

[![The Swapper gameplay reference](https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/231160/ss_8de69a913406640b7f818ea9ad8559e3f44d4223.1920x1080.jpg?t=1742578969)](https://store.steampowered.com/app/231160/The_Swapper/)

Reference picture: externally hosted by the listed creator/publisher/store page; for research only, not proposed game artwork. If the image URL changes, the source and original embedded local schematic remain. No screenshot has been copied into the project's own game art.

Precedent scan is focused public descriptions, not independent gameplay testing or an exhaustive market search. Exact novelty remains unverified.

## Smallest prototype and decision gate

6×6 board, three reachable tokens, one obstacle, one exit. Build a fixed-avatar comparison with the same layout. In transfer variant a different object's movement rule makes a second route accessible. Test whether the player sees the eligible touch and realizes which object is controlled instantly. Remove contact transfer if it is only inconvenient.

Track gesture/decision comprehension, attempts, perceived fairness, voluntary retries, achievements completed, and whether new layouts lead to different decisions rather than only higher difficulty. Use deterministic seeds or authored levels where useful. No mandatory online play, forced unlock, monetization, or elaborate graphics.

## Question for sequential discussion

Is physical contact itself the fun decision, or is choosing between movement properties the real value? Try automatic contact and deliberate tap in separate versions. If the latter is unnecessary, retain the simplest input. Do not develop a broad possession game just because it is possible.

**Status:** ready for design discussion; not coded, rendered as actual gameplay or playtested. No final target platform, names, exact tuning values or development commitment.
