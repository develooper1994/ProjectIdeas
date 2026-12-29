# Economic, Ownership, Negotiation and Bluff Mechanics

[Board games](README.md) · [Design space](../mechanics/README.md) · [Playable experiments](../mechanics/prototypes/README.md)

> Supplemental coverage, 2026-12-29. The original B01–B40 list included auctions, route networks, engines and trading but did not explicitly index property ownership, rent, liquidity, market dynamics or bluff/challenge as first-class families.

## Monopoly and Hepsi Benim

- [Monopoly official Hasbro instructions](https://instructions.hasbro.com/en-us/instruction/monopoly-board-game-for-ages-8-for-2-6-players-includes-8-tokens-tokens-may-vary) and [published rules](https://www.hasbro.com/common/instruct/monopolydeluxeedition.pdf): property purchases, fees/rent, sets, improvements, auction, trading, cash constraints and end conditions provide several independent research dimensions. Do not implement the specific published board, spaces, cards, artwork, names, or rule system as a clone.
- **Hepsi Benim (Yuma):** [collector listing identifies the title and publisher](https://www.kitantik.com/product/Hepsi-Benim-Kutu-Oyunu-YUMA_1br9qfwmo4tbksq1trq); [historical recollection](https://eksiseyler.com/80ler-ve-90larda-turkiyeye-kutu-oyunu-aliskanligi-kazandiran-marka-yuma-aile-oyunlari) and [community memory](https://eksisozluk.com/yuma-aile-oyunlari--116551?focusto=105352180) suggest a Monopoly-like family. These are secondary/anecdotal sources; no primary Hepsi Benim rulebook was found in this pass. Record as a lead, not verified exact rules. No recreation.

![Ownership, confidence and evidence loops](../assets/economic_bluff_loops.svg)

| ID | Additional family | Proposed modes | Research source | Abstract interaction | Original design direction |
| --- | --- | --- | --- | --- | --- |
| B41 | Asset ownership & access fees | 2,3+ | [Monopoly](https://instructions.hasbro.com/en-us/instruction/monopoly-board-game-for-ages-8-for-2-6-players-includes-8-tokens-tokens-may-vary) | Own assets; others' use generates income; durable control. | Create temporary leases of shared abstract routes; access fee also repairs the route for others. |
| B42 | Sets & upgrade synergies | 1,2,3+ | [Monopoly official rules](https://www.hasbro.com/common/instruct/monopolydeluxeedition.pdf) | Related assets unlock additional value or capacity. | Network modules gain capacity when a set completes, but increase common maintenance. |
| B43 | Liquidity & asset conversion | 1,2,3+ | [Monopoly official rules](https://www.hasbro.com/common/instruct/monopolydeluxeedition.pdf) | Holding a valuable asset is not the same as available spending resources. | Trade a temporary output now for fewer options next turn; no actual money. |
| B44 | Negotiated control | 2,3+ | [Monopoly](https://instructions.hasbro.com/en-gb/instruction/monopoly-game) and B39 | Both sides choose whether to transfer ownership; negotiation changes power. | Short deals for one turn of shared infrastructure; both see terms. |
| B45 | Price changes from demand | 1,2,3+ | [Power Grid reference](https://boardgamegeek.com/boardgame/2651) | A shared market changes cost as participants buy resources. | One-screen exchange with fixed turn limit and public supply/demand shifts. |
| B46 | Merge / consolidation | 2,3+ | [Acquire official rules](https://instructions.hasbro.com/en-us/instruction/acquire) | Combining entities changes ownership and valuation. | Combine abstract networks with incompatible output quotas; all players adjust. |
| B47 | Credible claims & challenge | 2,3+ | [Coup](https://indieboardsandcards.com/our-games/coup/); [Skull](https://store.asmodee.com/products/skull) | Private state may conflict with a public claim; an opponent decides whether to check. | Claim Market: limited inspection budget and asymmetric payoff matrix. |
| B48 | Escalating claims & risk of contradiction | 2,3+ | [Liar's Dice](https://boardgamegeek.com/boardgame/45/bluff) | Make a public assertion against hidden aggregate information; other players may challenge. | A bounded round of confidence declarations with a public evidence trail. |
| B49 | Paid verification / evidence | 2,3+ | [Coup](https://boardgamegeek.com/boardgame/131357/coup) as precedent for challenges; A32 information cost | Verify a claim at a cost; allocate a limited inspection resource. | Audit fewer claims now to preserve inspection opportunities for following turns. |
| B50 | Reputation and observed history | 2,3+ | [Incomplete-information game theory](https://plato.stanford.edu/archives/sum2026/entries/epistemic-game/) | Past game outcomes inform decisions, without treating real people as inherently deceptive. | Display prior claims, actual game symbols and resolutions; never analyze faces or biometrics. |
| B51 | Incentive conflict & imperfect disclosure | 2,3+ | [Game theory: information](https://academic.oup.com/book/689/chapter-abstract/135369962) | Different payoffs make honest declarations and strategic deception both plausible. | Vary public demand and bounded inspections; test equilibrium / exploitability, short matches. |
| B52 | Round-limited comeback | 2,3+ | Design hypothesis responding to elimination/long downtime in property games | Limit session length, no permanent elimination; reversible advantage. | Fixed 8 rounds; opportunity to repair a poor position without arbitrary rubber-banding. |

## Bluff is a mechanic, not merely a genre

One person privately receives game state; a public declaration may be accurate or inaccurate; an opponent can accept, ask for a paid reveal or challenge. Consequences are mechanically resolved. Repeated rounds can create observable patterns and tension. Design the receiver's decision as carefully as the claimant's. Include truthful play as a viable strategy and avoid automatic challenges, dominant bluffing or unavoidable elimination. This is consensual gameplay; real-world deception coaching, lie-detector assertions or biometric profiling are not part of the design.

**Prototype: Claim Market (two humans, same device).** Eight alternating turns; private binary symbol; public demand value 3 for one symbol, 1 for the other; declaration may be true or false. Three audits per player. Payoff (claimant, verifier):

| State | Accept | Audit |
| --- | --- | --- |
| Truth | Value, +1 | Value+1, −1 |
| Bluff | Value, −2 | −1, +2 |

Real symbol and payoff are revealed after each round; previous round history is available. A verifier's decision about inspection affects later opportunities, and claimant roles alternate. Points are abstract, no stakes or monetary rewards. In the one-turn simplified risk-neutral expected-points comparison, accepting yields 1−3p while auditing yields 3p−1 if p is the subjective in-game probability of an inaccurate declaration. Threshold is p>1/3; the future value of limited audits and opponent-score objectives change that calculation. This is a theoretical toy model, not a tested strategy, behavioral prediction or balanced equilibrium. Avoid forcing one play style; human tests must assess whether both actions remain appealing.

## Scope and progression

Keep economic mini-games short and tactile, e.g. place a claim on a graph, choose which service to charge, deal one capacity token, or set access price. Separate these from [large simulators](../simulators/README.md). Use limited rounds, visible objectives, changing maps or demand and different mastery challenges. Larger board does not have to mean a longer session. Every market/ownership variant needs a bounded economy, no-runaway-leader check and fair turn structure.
