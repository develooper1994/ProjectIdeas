# Science and Video-Game Minigame Inspiration

[Mechanics lab](README.md) · [Progression](progression_and_topology.md) · [Economic / social mechanics](../board_games/economy_and_bluff.md)

Do not turn every scientific mechanism into a serious simulation. Extract the smallest enjoyable decision, test an abstract model, and only then consider theme or realistic physics. Published games below demonstrate broad interactions, not authorized copies. No distinctive code, art, characters, level geometry, cards, text, or music is reproduced.

For expanded operations research, probability and decision science with explicit solution approaches, see [Optimization & Paradox Lab](optimization_lab/README.md).

## Interdisciplinary inspiration

| ID | Discipline | Principle | Independent mechanic hypothesis | First modes | Reference |
| --- | --- | --- | --- | --- | --- |
| S01 | Graph theory & topology | Connectivity, node degree, alternative paths | Graph Line Relay: same rules, different edge and line sets | 2 | [Hex topology](https://math.uchicago.edu/~may/REU2019/REUPapers/Schachner.pdf) |
| S02 | Combinatorics | Noncommuting actions / arrangements | Reactive Extraction: remove in an order that preserves desired colors | 1 | [Depth checks](depth_study.md) |
| S03 | Information theory / decision theory | Possible-world reduction and uncertainty | Paid Certainty: spend information budget; guarantee feasibility | 1 | [Canadian Traveller problem](https://cdn.aaai.org/AAAI/2008/AAAI08-154.pdf) |
| S04 | Game theory | Asymmetric information, incentives, reputation | Claim Market with limited inspections and revealed round history | 2,3+ | [Epistemic game theory](https://plato.stanford.edu/archives/sum2026/entries/epistemic-game/) |
| S05 | Cellular automata | Local state rules create global patterns | Choose one timed local perturbation; reach a global stable target | 1,2 | [Game of Life](https://link.springer.com/book/10.1007/978-1-84996-217-9) |
| S06 | Mechanical equilibrium | Torque / support / center of mass | Move a limited counterweight balancing two changing loads | 1,2 | Physics inspiration; simplified toy, not an engineering model |
| S07 | Optics | Reflection, refraction and color filtering | Rotate shared abstract gates; route a pulse with limited angle changes | 1,2 | [Laser Attraction](https://store.steampowered.com/app/1511140/) |
| S08 | Orbital dynamics | Phase, timing, conservation | Time a circular transfer in discrete ticks; avoid geometric intersections | 1 | [Kerbal Space Program](https://www.kerbalspaceprogram.com/) |
| S09 | Fluid / transport | Conservation, split, delay and capacity | Distribute fixed abstract charge to gated reservoirs; prevent overflow | 1,2 | Concept direction; distinct from real fluid simulation |
| S10 | Chemistry-inspired transformation | Local conversion, conserved token counts | Build symbolic conversion chain under a limited catalyst token budget; no real chemical recipes | 1,2 | [Opus Magnum](https://www.zachtronics.com/opus-magnum/) |
| S11 | Biology / folding | Geometric constraints and competing energy-like costs | Fold a colored chain into a compact shape without forbidden neighbors | 1 | [Foldit UW project](https://grail.cs.washington.edu/projects/protein-game/) |
| S12 | Ecology | Feedback, carrying capacity, coexistence | Place three kinds of abstract critter tokens; local diversity stabilizes a board; bounded turns | 1,2,3+ | Independent ecological analogy, not a predictive ecological simulation |
| S13 | Control theory | Feedback, delayed actuation, overshoot | Keep two markers within moving windows using shared actuator; score stability instead of exact trajectory | 1,2 | Control analogy; not an authentic engineering simulator |
| S14 | Signal processing | Patterns, sampling and noise | Remember partial coded pulse sequence, spend a limited extra sample to resolve ambiguity | 1,2 | Independent toy abstraction; no real surveillance |
| S15 | Geometry / tessellation | Symmetry, folding, packing | Rotate and combine irregular pieces where one transform changes adjacent permissions | 1,2 | Mathematical inspiration |
| S16 | Behavioral psychology | Competence, autonomy and relatedness | Design optional mastery, choices and social cooperation; not a manipulation mechanic | 1,2,3+ | [Przybylski, Rigby & Ryan motivation model](https://selfdeterminationtheory.org/SDT/documents/2010_PrzybylskiRigbyRyan_ROGP.pdf) |

## Video games within video games

Minigames may be complete independent short loops, a challenge inside a larger game, or a collection of activities. The [Game Developer minigame design survey](https://www.gamedeveloper.com/design/7-great-minigames-that-game-developers-should-study) is a discovery source. The Witcher-associated Gwent, Stardew fishing, Nintendo microgames, and Like a Dragon side activities illustrate different purposes rather than one repeated genre. Extract timing, risk, matching, coordination, short-term planning and replay structure, not their exact implementations.

| ID | Family | Abstract decision | Original direction | First modes | Reference |
| --- | --- | --- | --- | --- | --- |
| V01 | Precision tracking | Keep a moving element within a controlled band | Two boundaries with shared acceleration; alternate control direction | 1,2 | [Stardew Valley fishing](https://stardewvalleywiki.com/Fishing) |
| V02 | Rhythm & timed reaction | Recognize a cue and act in a time window | Echo pulses with changing temporal offsets; optional no-sound visual mode | 1,2,3+ | [WarioWare: Move It!](https://www.nintendo.com/en-gb/Games/Nintendo-Switch-games/WarioWare-Move-It--2403866.html) |
| V03 | Rapid rule recognition | Short instructions and immediate feedback | Micro-challenges alternate one simple rule; learn by visible result | 1,2,3+ | [WarioWare](https://www.nintendo.com/en-gb/Games/Nintendo-Switch-games/WarioWare-Move-It--2403866.html) |
| V04 | Party precision / competition | Compact contest with shared score | Simultaneous small skill tasks, one round winner, accessible alternatives | 2,3+ | [Mario Party Jamboree](https://play.nintendo.com/news-tips/game-releases/super-mario-party-jamboree-now-available/) |
| V05 | Side-game strategy | Self-contained short strategy loop | Independent card-like token allocation game with original rules | 2,3+ | [Gwent](https://www.playgwent.com/en/faq) |
| V06 | Short task scheduling | Prioritize deliveries and sequence goals | Pick two requests with conflicting deadlines; route on small graph | 1,2,3+ | [Like a Dragon: Infinite Wealth adventures](https://ryu-ga-gotoku.com/eight/asia_en/adventure/) |
| V07 | Dual-role collaboration | Two controls or asymmetric responsibilities | One player chooses frame orientation, other controls timing | 2 | [It Takes Two](https://www.ea.com/games/it-takes-two/it-takes-two/features) |
| V08 | Aim and release | Judge trajectory and power | One shared surface, inherited friction patch and changed goal | 1,2 | [Like a Dragon: Infinite Wealth adventures](https://ryu-ga-gotoku.com/eight/asia_en/adventure/) |
| V09 | Pattern recall | Observe sequence, reproduce or infer missing parts | A repeated pattern changes by one known transformation every round | 1,2,3+ | Concept based on short skill/puzzle activities |
| V10 | Abstract access puzzle | Open an imaginary device through pattern matching | Align symbolic panels under changing constraints; no real-world hacking or lock bypass instructions | 1,2 | Concept, not a reproduction of a named minigame |

## What makes a mini-game worth keeping?

- One immediately legible objective, a meaningful action and clear feedback.
- Short restart, quick first success, increasing challenge, and voluntary replay. Do not simply impose more time pressure.
- Optional scoring and mastery (few moves, no hints, consistency, accuracy or coordination) as appropriate; no arbitrary grinding.
- Different maps, goals, information, timing and interactions are more valuable than an endless sequence of identical objects.
- Test the loop alone first. A minigame that needs exclusive rewards from another game to be tolerated is likely a weak standalone candidate.

S/V entries are research hypotheses, not implementation commitments. Use existing A/G/C IDs for overlapping rules; avoid counting aliases as new mechanics. The initial four-player-mode prototypes are linked in [prototypes](prototypes/README.md). 
