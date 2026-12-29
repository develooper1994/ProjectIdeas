# Small Game Concepts — Competitor and Feasibility Research

> Research date: 2026-12-28. Companion to [the classified catalog](README.md). First-pass public research, not an exhaustive market scan or proof of novelty. Developer descriptions establish advertised features, not verified play quality. No game has been playtested here.

## Findings by concept

| ID | Concept | Closest references and overlap | Possible distinct direction | Decision |
| --- | --- | --- | --- | --- |
| G01 | Black Box | [Xaplore's Black Box](https://xaplore.itch.io/black-box) and [PlayPounce Black Box](https://playpounce.com/g/blackbox) both use hidden transformations, experimental probes and prediction/target solving. Near-direct matches. | Only revisit if a fundamentally different experience emerges, e.g. collaborative scientific deduction rather than the same probe-and-predict loop. | Archive; do not build as proposed. |
| G02 | Unknown Rules | [Understand](https://store.steampowered.com/app/1299400/Understand/) makes trial-and-error rule discovery its main loop; [The Witness](https://pure.tue.nl/ws/portalfiles/portal/107882983/witnesspuzzles.pdf) also centers on deducing puzzle constraints. | Non-symbolic physical interactions in a small environment, with rules composed and transferred across challenges; still a hypothesis. | High overlap; archive pending a distinctive mechanic. |
| G03 | Reverse Factory | [Kaizen](https://store.steampowered.com/app/2275490/Kaizen_A_Factory_Story/) builds and optimizes assembly lines. [Shenzhen I/O](https://en.wikipedia.org/wiki/Shenzhen_I/O) designs electronic products. G01 references also overlap in hidden transformation inference. | Instead of inventing a working production line, reconstruct an unknown causal sequence by spending limited inspections on physical evidence. Multiple valid explanations must be handled. | Investigate further; potentially narrow prototype. |
| G04 | Reuse | [ABRISS](https://store.steampowered.com/app/1671480/) combines assembly and destruction; [World of Contraptions](https://www.youtube.com/watch?v=aaklfswtLR0) supports building and preserving reusable subassemblies. These are adjacent rather than evidence of exact persistent-inventory gameplay. | Carry the same finite stock across successive objectives; designs that work now should preserve future flexibility. Meaningful dismantling rather than routine level reset. | Investigate further; prototype if transition decisions are interesting. |
| G05 | Cascade | [Power to the People](https://store.steampowered.com/app/1413370/Power_to_the_People/) includes managing grids and disasters; [Power Network Tycoon](https://steamcommunity.com/app/2429930) simulates grid reliability. The [developer description](https://www.reddit.com/r/Simulated/comments/1j81ca9) explicitly mentions cascades. | Abstract fictional networks and turn-based decisions about limiting damage, rather than an infrastructure simulator. Distinguish repair, sacrifice and prevention. | Substantial overlap; consider only as a small distinct puzzle loop. |
| G06 | Self-Healing Systems | [Modulus](https://store.steampowered.com/app/2779120/Modulus/) provides open-ended automation puzzles; [Fault Tolerance Sandbox](https://csplusplus.com/network-lab/fault-tolerance/) demonstrates network redundancy and failure resilience. | Design local recovery policies under cost and capacity constraints, then reveal seeded failures after the design is locked; score reliability, recovery and cost. Direct commercial equivalent not established in this scan. | Strong candidate for validation, not a novelty claim. |
| G07 | Trading Under Uncertainty | [Stockpile](https://www.matagot.com/en/strategy-games/233-873-stockpile.html) makes hidden information part of stock trading. Trading with incomplete information is established. | Fictional goods; buying evidence consumes the same limited resource used to trade. Emphasize inference rather than financial simulation. | High overlap; consider only if evidence-buying creates a distinct loop. |

## Comparative prototype constraints (subjective estimates)

| ID | Prototype scope | Principal risk | Test of fun |
| --- | --- | --- | --- |
| G01 | Very small | Direct duplication | Do not prototype the existing loop. |
| G02 | Small | Handcrafted rules become frustrating | Players infer rather than guess. |
| G03 | Small | Ambiguous answer, repetitive evidence | Players choose informative inspections and enjoy explaining the process. |
| G04 | Small | Dismantling becomes tedious | Earlier decisions affect later goals in understandable ways. |
| G05 | Small | Unreadable domino effects | Players understand likely outcomes and feel agency. |
| G06 | Small–medium | Sandbox becomes a network engineering lesson | Failure reveals provoke voluntary redesign, not fatigue. |
| G07 | Small–medium | Randomness overwhelms skill | Choosing evidence is valuable, legible and replayable. |

## Suggested deeper discussion

Prioritize G04, G06 and G03, in that order if minimizing art and content burden. G04 is a compact spatial planning loop; G06 offers replayability through seeded scenarios but needs exceptionally clear feedback; G03 risks becoming just another hidden-rule puzzle. Do not combine them until each stands alone. Retain G01 and G02 in the archive even if rejected.

### Prototype thought experiments (not final designs)

- **G04:** 12 fixed reusable pieces, three known sequential objectives, no new parts. Score number of changes and future feasibility rather than reflex speed. Test whether keeping a versatile structure is more interesting than rebuilding from scratch.
- **G06:** fictional nodes carrying abstract tokens, local reroute and reserve rules, deterministic disruptions. Show before/after service delivery and recovery cost. Avoid simulating real infrastructure.
- **G03:** inspect samples from a hidden sequence of abstract transforms; choose tests to distinguish rival explanations. Accept all hypotheses consistent with available evidence, or design levels with uniquely identifiable sequences.

## Limitations

Search used public English-language web results, Steam, itch.io, publisher pages and selected educational references. No complete Steam catalog, download data, sales, mobile-store search or hands-on review. Lack of a found exact competitor is weak evidence. Scope estimates are qualitative. The next step is to test player enjoyment with a paper or simple interactive prototype, and perform targeted competitor research only on promising directions.

## Visual comparison

![Original diagrams of the seven candidate mechanics](../assets/small_game_concepts.svg)

The illustrations represent candidate concepts, not the cited competing games.

### Subjective comparison from discussion

| Concept | Differentiation | Mechanical depth | Replayability | Ease of development |
| --- | ---: | ---: | ---: | ---: |
| Reuse | 4 | 4 | 4 | 5 |
| Self-Healing Systems | 4 | 5 | 5 | 3 |
| Reverse Factory | 3 | 4 | 3 | 4 |
| Cascade | 3 | 4 | 4 | 4 |

Scores are informal judgments on a 1–5 scale, not measured evidence.

## G08 — Arcade canyon flight

See [focused precedent scan](flight_action/research.md). Afterburner Alley is a close existing canyon jet-combat example, so the initial theme is not a validated gap. Compare alternative control models and the optional target/flight tradeoff before development.

## G09 — Running archer

See [focused precedent scan](archer_runner/research.md). The Pathless is the user's inspiration; Bow & Go and Blocky Archer Run are close running-plus-archery examples. Existing rope runners also overlap. The hypothesis is optional vertical route transfers with simple swipe avoidance and optional target scoring; test before investing in complexity. [Shared action runner design](action_runner/README.md).
