# NX05 — Moving Boundaries

[Prototype family index](../../next_prototype_families.md) · [Mechanics lab](../../README.md)

> Design card, 2026-12-30. Original hypotheses, working game names, no implementation or commercial novelty claim. See [discussion queue](../../next_prototype_families.md) for order.

## Core mechanic: Enclosure with preserved connectivity

Enclose a visible goal region while preserving an explicitly marked passable connection between other cells. More territory is not always better.

![Original Moving Boundaries rule and game-idea illustration](../../../assets/moving_boundaries_design.svg)

## Initial rules

- Draw one short legal connected boundary per turn. Resolve only at turn end; previews show possible enclosures and accessible routes.
- An enclosure counts only when it contains the current goal token and required open cells remain connected. Clear shape/line validity indicators distinguish captured and open space.
- At a signposted round transition, goal markers or outer shape may change according to visible rules; do not secretly invalidate a committed turn.
- Score successful enclosures and optional efficient boundary use, not pure captured percentage. Use no real-world stakes.

## Potential independent games

| Working game idea | Initial / optional human modes | Gameplay loop | Progression and replay |
| --- | --- | --- | --- |
| NX05-1 Garden Districts | 1 | Enclose seed markers with short segments while keeping a visible footpath between two entrances. Complete several small garden goals. | Irregular maps, alternate entrance pairs, different seed layouts; efficient enclosure score. |
| NX05-2 Split Current | 1 | Place boundaries on an abstract water board to enclose islands without cutting a required current channel between two ports. No real fluid simulation. | Vary topology and marked connection constraints; short seeded challenges. |
| NX05-3 Border Duel | 2; 3+ deferred | Both players aim to enclose their respective targets but must preserve a public route. Alternate equal segment budgets and initial positions. | Symmetric and mirrored boards, different target order, rematch and tie rules; compare cooperation first. |

Names are placeholders; no trademark availability or market gap is claimed. The ideas change rules or decisions rather than just scenery where possible. These are alternatives, not a feature checklist or a commitment to make every title.

## Precedents and visual reference

| Reference | Overlap and implication |
| --- | --- |
| [Arcade Archives QIX — Nintendo](https://www.nintendo.com/us/store/products/arcade-archives-qix-switch/) | Area enclosure is established; our retained-path scoring is a different hypothesis, not novelty proof. |
| [Arcade Archives QIX — PlayStation](https://store.playstation.com/en-ca/product/UP0571-CUSA31246_00-HAMPRDC000000001) | Official visual reference to historical area capture. |
| [Traditional territory games](../../../traditional_games/territory_games/README.md) | Existing repository research including saplatmaç leads; do not conflate named regional rule variants. |

[![Arcade Archives QIX official store visual reference](https://image.api.playstation.com/vulcan/ap/rnd/202202/2513/VhTV9HrcY5SpD2Qer2AnP00V.jpg)](https://store.playstation.com/en-ca/product/UP0571-CUSA31246_00-HAMPRDC000000001)

Reference picture: externally hosted by the listed creator/publisher/store page; for research only, not proposed game artwork. If the image URL changes, the source and original embedded local schematic remain. No screenshot has been copied into the project's own game art.

Precedent scan is focused public descriptions, not independent gameplay testing or an exhaustive market search. Exact novelty remains unverified.

## Smallest prototype and decision gate

5×5 turn-based board, two public connection markers, one enclosure goal and three line placements. Verify reachability and solvability using the graph of unblocked cells. Compare pure area scoring with retained-path scoring; if every choice becomes obvious, reject the variant.

Track gesture/decision comprehension, attempts, perceived fairness, voluntary retries, achievements completed, and whether new layouts lead to different decisions rather than only higher difficulty. Use deterministic seeds or authored levels where useful. No mandatory online play, forced unlock, monetization, or elaborate graphics.

## Question for sequential discussion

Does preserving a path create an enjoyable tradeoff between area and access, or just another hard constraint? Check fast retries and competitive fairness before implementing a larger territory game.

**Status:** ready for design discussion; not coded, rendered as actual gameplay or playtested. No final target platform, names, exact tuning values or development commitment.
