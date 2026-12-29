# NX03 — Pulse Swarm

[Prototype family index](../../next_prototype_families.md) · [Mechanics lab](../../README.md)

> Design card, 2026-12-30. Original hypotheses, working game names, no implementation or commercial novelty claim. See [discussion queue](../../next_prototype_families.md) for order.

## Core mechanic: Indirect field guidance

Guide a collection of abstract units using a few clearly visible temporary attractive or repulsive fields rather than moving individuals.

![Original Pulse Swarm rule and game-idea illustration](../../../assets/pulse_swarm_design.svg)

## Initial rules

- Tap to place one simple attractor pulse; later compare repel through a separate obvious gesture, not a hidden toggle.
- A pulse acts inside a visible region for a bounded time; units exhibit predictable simplified motion. Avoid actual physics complexity.
- A unit reaches a compatible exit when it crosses its visible gate. No irreversible random losses in the first test.
- Win by delivering the required group(s); optional all-delivered and few-pulse goals.

## Potential independent games

| Working game idea | Initial / optional human modes | Gameplay loop | Progression and replay |
| --- | --- | --- | --- |
| NX03-1 School Shift | 1 | Guide a school of abstract fish around rocks through two channels. Choose where to pull the group and whether to split it to reach two exits. | Reef shapes, currents as later simplified modifiers, optional all-fish goal. |
| NX03-2 Spark Garden | 1 | Attract and separate two colored particle populations with visibly different field responses; bring groups to matching collectors. | Changing field radius, geometry, source counts and pulse budget; no mandatory timer. |
| NX03-3 Cloud Shepherd | 1; 2 co-op | Guide floating creatures between openings. In cooperative mode one person attracts one group and another guides the second; shared goal with simple inputs. | Connected sky regions, changing group count, optional rescue of separated units. |
| NX03-4 Pulse Rally | 2 local or asynchronous | Alternate using the same pulse pool to guide identical groups on mirrored maps; fewer pulses and more safe arrivals determine winner. | Seeded maps, role swaps, branch choices; no network first. |

Names are placeholders; no trademark availability or market gap is claimed. The ideas change rules or decisions rather than just scenery where possible. These are alternatives, not a feature checklist or a commitment to make every title.

## Precedents and visual reference

| Reference | Overlap and implication |
| --- | --- |
| [Flock](https://www.annapurna.com/interactive/flock) | Herding and collecting flying creatures; close thematic overlap. |
| [FLOCK!](https://www.commonsensemedia.org/game-reviews/flock) | Puzzle herding with tools and obstacles; close interaction family. |
| [Herd](https://play.google.com/store/apps/details?id=com.alexmeckes.herd) | Guide wandering sheep using several placed tools. |
| [Osmos](https://www.osmos-game.com/) | Minimalist physical play and resource-dependent motion; adjacent sensory reference, not the same field input. |

[![Flock publisher visual reference](https://cdn.sanity.io/images/u8gx7vr2/production/4bac981adff0801974071498dbec3305293b8f8e-1200x630.jpg?h=630&w=1200)](https://www.annapurna.com/interactive/flock)

Reference picture: externally hosted by the listed creator/publisher/store page; for research only, not proposed game artwork. If the image URL changes, the source and original embedded local schematic remain. No screenshot has been copied into the project's own game art.

Precedent scan is focused public descriptions, not independent gameplay testing or an exhaustive market search. Exact novelty remains unverified.

## Smallest prototype and decision gate

Top-down simple grid, six dots, one barrier, two exits, one pulse at a time. First test fixed deterministic movement without random steering. Compare direct group swipe and field-only control; assess whether splitting/rejoining feels naturally controllable.

Track gesture/decision comprehension, attempts, perceived fairness, voluntary retries, achievements completed, and whether new layouts lead to different decisions rather than only higher difficulty. Use deterministic seeds or authored levels where useful. No mandatory online play, forced unlock, monetization, or elaborate graphics.

## Question for sequential discussion

Is it satisfying to influence rather than command units? If stragglers make the player constantly correct AI behavior, simplify motion or discard.

**Status:** ready for design discussion; not coded, rendered as actual gameplay or playtested. No final target platform, names, exact tuning values or development commitment.
