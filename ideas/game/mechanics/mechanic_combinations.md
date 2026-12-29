# Mechanic Combinations — Test Consequential Coupling

[Mechanics Lab](README.md) · [Depth study](depth_study.md) · [Reproducibility](experiments/README.md)

A combination is promising when one rule changes the value or feasibility of a decision introduced by the other. Adding two unrelated challenges is not enough. Compare each base model and a coupled model, then check whether the coupling can be bypassed.

## C01 — Paid Extraction (A34 + A32) | Solo

![Information purchase changes extraction order](../assets/mechanic_paid_extraction.svg)

**Rule:** Reactive Extraction on a binary 3×3 board with one masked piece. Four removals are mandatory, from exposed cells. Reveal a masked color for one optional action from the same action budget. After each removal the player receives free current visible colors, and if the masked piece was removed, its extracted color is also observed. A retained mask continues to hide its current color. All state transitions are deterministic. A robust win must work in every world consistent with initial knowledge.

**Verified exact witness:** row-major cells 0–8. Starting dark masks 1 and 3 (visible cell 0 dark; hidden cell 1 could be light or dark; all others light). Target removes {0,1,2,3}, leaves five light cells. Budget four removal actions, or five actions if paying for an initial reveal. Each world has 24 legal orders; 8 win in the first, 4 in the second. No common winning order exists. More importantly, an exhaustive observation-contingent policy search found **no guaranteed strategy** without the paid reveal even when the player can adapt to all free observations after every removal. One reveal before removing any tile suffices.

- Hidden light: winning order (1,2,3,0).
- Hidden dark: winning order (2,3,0,1).

The search splits candidate worlds by each visible outcome and recursively tests whether every branch can win; it is stronger than checking whether two static winning-sequence lists intersect. Target shape makes other removals invalid. This is one constructive witness, not evidence that all masked puzzles require a reveal.

**Next:** generate instances where free observation is sometimes enough, sometimes not; otherwise inspecting immediately becomes an automatic move. Add a shared budget across multiple puzzles only after the single-level tradeoff works. No random loss; expose all model assumptions to players.

Adjacent research: [Tametsi](https://thinkygames.com/games/tametsi/) is an existing deduction puzzle about concealed cells; subtractive puzzles and paid information have separately documented precedents. The independent interaction here is paying for information to choose a noncommuting extraction order, not reproducing a minesweeper or published extraction game. No exhaustive product novelty scan.

## C02 — Dissent Protocol (A23 + A10) | Exactly three humans

![Information shared versus guaranteed group outcome](../assets/mechanic_dissent_protocol.svg)

A23's public-goal unanimity-vs-minority decision is obvious if all players know the next requirement. Test whether genuinely distributed information creates coordination difficulty.

Each of three players privately receives one bit. Vote A or B simultaneously. If the parity of the three bits is even, the target is AAA; if odd, exactly one B is needed (one minority key). Shared score; no individual reward. In the toy model there are eight possible private-bit worlds. One signal = an exact reveal of one player's bit before voting. No random strategies were tested.

| Public reveals | Enumerated deterministic strategies | Best worlds matched | Guarantee |
| --- | --- | --- | --- |
| None | 64 | 4/8 | No |
| One fixed reporter | 1024 | 6/8 | No |
| Two reporters | Constructive witness | 8/8 | Yes |

Proof witness for two reveals: the third person computes parity from the two announced bits and their own private bit, and becomes the sole B voter if odd; other two vote A. No strategy can exceed 8/8. The one-reveal scan covers a fixed reporter and all local deterministic vote maps, not arbitrary sequence of messages or uncontrolled communication.

**Interpretation:** unlike a designated dissenter who already knows the goal, this instance has an actual distributed information threshold. But learning XOR once and repeating it is a shallow puzzle, and the vote still gives one player most of the final control. Do **not** make this a product yet. Try different public rule cards, varying reporter roles and signal prices over multiple rounds on paper. Require meaningful decisions for each person. A 4+ variant is a distinct design problem, not an automatic port.

## Compatibility map

| Pair | Decision dependency | Status |
| --- | --- | --- |
| A34 + A32 | Knowledge determines which extraction sequence can guarantee target | C01: verified toy witness |
| A23 + A10 | Information needed to align group disagreement with future resource | C02: information threshold only |
| A03 + A32 | Spend observation budget to determine which shared release schedule is safe | Hypothesis; risk that reveal is forced; defer until A03 base is fun |
| A07 + A34 | Both modify geometry/state after actions | Likely overload or overlapping planning; no coupled witness, defer |
| A05 + A03 | Surface adjustment plus program timing | Too many control dimensions before each mechanic works, defer |
| A07 + A32 | Choose probing vs traveling across evolving topology | Potential shared action budget; defer because A07 yield is weak |

Keep the two coupled models separate from original A-series evaluations. No candidate is considered validated by code alone. Use a baseline, one rule change, bounded counterexample search and human test, in that order.
