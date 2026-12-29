# NX04 — Echo Relay

[Prototype family index](../../next_prototype_families.md) · [Mechanics lab](../../README.md)

> Design card, 2026-12-30. Original hypotheses, working game names, no implementation or commercial novelty claim. See [discussion queue](../../next_prototype_families.md) for order.

## Core mechanic: Cooperate with a recorded past action sequence

Record a short trace, then solve a short timed interaction while the trace replays as a second active avatar. Keep one echo initially.

![Original Echo Relay rule and game-idea illustration](../../../assets/echo_relay_design.svg)

## Initial rules

- Each swipe advances one tick in the first version; the recording stores a finite trace including wait.
- On replay, the original token repeats exactly the recorded actions; the player controls a second token.
- Define simultaneous action order; two visible pads must be active together to open the goal gate. Echo interactions deterministic, no AI.
- Reset or re-record freely. No mandatory real-time countdown, infinite loops or tedious replay.

## Potential independent games

| Working game idea | Initial / optional human modes | Gameplay loop | Progression and replay |
| --- | --- | --- | --- |
| NX04-1 Two Keys | 1 | One previous trace activates a pad while the live token reaches another; open a gate and escape. A short grid puzzle about coordination. | More diverse pad positions, short timing offsets, alternative traces; few-tick achievements. |
| NX04-2 Echo Couriers | 1; 2 cooperative | A past route delivers an abstract parcel to a marked transfer point; the live token arrives at the same tick and takes it to exit. | Branch routes, changing transfer windows, optional few re-record attempts. |
| NX04-3 Shadow Rhythm | 1; local 2 alternate | A recorded simple tap/step sequence produces one part of a short visual rhythm challenge; live actions complete complementary visible beats. | Short changing patterns, optional audible original cues and comparable no-audio play. |

Names are placeholders; no trademark availability or market gap is claimed. The ideas change rules or decisions rather than just scenery where possible. These are alternatives, not a feature checklist or a commitment to make every title.

## Precedents and visual reference

| Reference | Overlap and implication |
| --- | --- |
| [The Last Clockwinder](https://blog.playstation.com/2023/01/19/the-last-clockwinder-brings-clever-automation-puzzles-to-ps-vr-2/) | Recorded actions replay as clones; very close temporal coordination precedent. |
| [The Last Clockwinder — Steam](https://store.steampowered.com/app/1755100/The_Last_Clockwinder/) | Publisher storefront, visual reference for action-replay automation; not a reproduction target. |
| [The Swapper](https://store.steampowered.com/app/231160/The_Swapper/) | Multiple bodies and control transfer; adjacent puzzle concept rather than a proof of finite past-trace behavior. |

[![The Last Clockwinder gameplay reference](https://cdn.cloudflare.steamstatic.com/steam/apps/1755100/ss_2c8e3a0ab88599ca8d456bc9f7dd992eb81eaed0.1920x1080.jpg?t=1697640668)](https://store.steampowered.com/app/1755100/The_Last_Clockwinder/)

Reference picture: externally hosted by the listed creator/publisher/store page; for research only, not proposed game artwork. If the image URL changes, the source and original embedded local schematic remain. No screenshot has been copied into the project's own game art.

Precedent scan is focused public descriptions, not independent gameplay testing or an exhaustive market search. Exact novelty remains unverified.

## Smallest prototype and decision gate

5×5 grid, two pads, one gate and six to ten ticks; validate exact replay and a solvable synchronization. Compare simultaneous actors to recorded trace. If forward planning takes much longer than the interaction is fun, shorten traces rather than adding more clones.

Track gesture/decision comprehension, attempts, perceived fairness, voluntary retries, achievements completed, and whether new layouts lead to different decisions rather than only higher difficulty. Use deterministic seeds or authored levels where useful. No mandatory online play, forced unlock, monetization, or elaborate graphics.

## Question for sequential discussion

Can a recorded teammate create an accessible timing challenge in seconds rather than a repetitive recording chore? High precedent overlap means the compact approach must earn its place.

**Status:** ready for design discussion; not coded, rendered as actual gameplay or playtested. No final target platform, names, exact tuning values or development commitment.
