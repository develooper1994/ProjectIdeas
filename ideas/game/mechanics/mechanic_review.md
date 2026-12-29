# Mechanics Review — Evidence and Decisions

[Mechanics lab](README.md) · [Refined experiments](refined_experiments.md) · [Rule checks](rule_checks.md)

> 2026-12-29. Focused internet research on the ten previous P1 entries plus three interactive candidates. The table uses publisher, store, traditional-rule and research descriptions, not independently played products. Related examples are not necessarily exact matches. No claim of global novelty, market size or patent clearance.

## Design foundations

- [Miguel Sicart, Defining Game Mechanics](https://www.gamestudies.org/0802/articles/sicart/): distinguish actions affecting a game state from theme, genre and goals.
- [Hunicke, LeBlanc and Zubek, MDA](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/): a rule matters through the dynamics and player experience it produces.
- [Björk, Lundgren and Holopainen, Game Design Patterns](https://dl.digra.org/index.php/dl/article/view/60): consider recurring interactions as reusable comparison units.
- [Procedural puzzle generator case study](https://www.snellman.net/blog/archive/2019-05-14-procedural-puzzle-generator/): finite solvers help evaluate generated levels. They do not demonstrate enjoyment.

## Comparison

| ID | Internet evidence | Overlap | Disposition / independent decision |
| --- | --- | --- | --- |
| G07 | [Ressolve Steps](https://store.steampowered.com/app/4055490/Ressolve_Steps/) · [Enchanted Path](https://store.steampowered.com/app/993580/Enchanted_Path/) | High: disappearing paths and checkpoints. | Refine A07: delayed directional memory, not disappearance. |
| G32 | [Canadian Traveller Problem (paper)](https://cdn.aaai.org/AAAI/2008/AAAI08-154.pdf) · [Turing Machine](https://www.scorpionmasque.com/en/turingmachine) | Route uncertainty and deduction are established; the former is research rather than a game. | Advance A32: shared information/travel budget, worst-case guarantee. |
| G34 | [Picross 3D Round 2 manual](https://www.nintendo.com/eu/media/downloads/games_8/emanuals/nintendo_3ds_2/picross3dround2/ElectronicManual_Nintendo3DS_Picross3DRound2_EN.pdf) · [Dissembler](https://store.steampowered.com/app/797620/Dissembler/) | Subtractive puzzles; fixed survivor positions can make base mechanic trivial. | Refine A34: a removed dark tile changes adjacent colors; order matters. |
| G01 | [Stackle](https://www.physicsgames.net/game/Stackle.html) | Extraction without structural collapse is familiar. | Hold: prove a discrete tension model and predictable alternate solutions first. |
| G03 | [Stangenbiljart](https://www.jonginzottegem.be/sites/default/files/wysiwyg/spelperspel_klein.pdf) · [Turing Tumble](https://store.upperstory.com/products/turing-tumble) · [Contraption Maker](https://store.steampowered.com/app/241240/Contraption_Maker/) | Rail control, physical logic and chain reactions exist. | Refine A03: one actuator for tokens with distinct thresholds. |
| G10 | [Sky Team](https://www.hachetteboardgames.com/products/sky-team) · [The Past Within](https://store.steampowered.com/app/1515210/The_Past_Within/) · [The Mind](https://store.asmodee.com/products/the-mind) | Asymmetric information and restricted communication are familiar. | Refine A10: spend signals before irreversible placements; public moves convey information too. |
| G13 | [Baba Is You](https://hempuli.itch.io/baba) · [Dorfromantik placement](https://rules.dized.com/game/0sEd918JQ4yLCoo_geXDbw/5e6o0YucRqetE80aH3hntw/turn-phase-2-tile-placement) | Rule manipulation and adjacency constraints exist. | Hold; compare local rule transformations against A34 before making another game. |
| G15 | [Signal Maze](https://store.steampowered.com/app/2153430/Signal_Maze/) · [Patterna](https://www.indiedb.com/games/patterna/news/introducing-patterna) | Graph activation and routing are established. | Hold; specify a fork where spending a permission alters future solvability. |
| G19 | [Ressolve Steps](https://store.steampowered.com/app/4055490/Ressolve_Steps/) | Return journey with checkpoints and disappearing tiles is close. | Merge with A07 experiments rather than separate product. |
| G28 | [INVERT](https://store.steampowered.com/app/1774700/INVERT/) · [Monoquous 2](https://store.steampowered.com/app/3095900/Monoquous_2/) · [Mimicry](https://store.steampowered.com/app/1381500/) | Inversion and limited moves exist; not evidence of exactly the same consumable-direction rule. | Hold: define what is reversed and show a meaningful future sacrifice. |
| G05 | [Slidewell](https://play.google.com/store/apps/details?id=com.tech2u.slidewell) · [Disk sliding surface powders](https://www.mastersofgames.com/misc/faq/disk-fast-slide-gliss-smooth-glide-powder-capo-carrom-crokinole-shuffleboard.htm) | Sliding and friction adjustment exist. | Explore A05: one player's patch persists into opponent's turn. |
| G23 | [Herd Mentality](https://bigpotato.com/products/herd-mentality) · [The Mind](https://store.asmodee.com/products/the-mind) | Majority alignment and silent coordination are established. | Explore A23: disagreement becomes next-round resource; consensus yields more immediately. |
| G36 | [Wavelength](https://www.asmodeenordics.com/product/wavelength/) · [Herd Mentality](https://bigpotato.com/products/herd-mentality) · [Dixit](https://www.libellud.com/game/dixit/) | Group prediction and voting exist. | Hold: previous-round forecast distinct from current choice; exclude own vote and test collusion. |

## Follow-up

The [depth study](depth_study.md) replaces initial ordering with bounded comparative evidence and [combination checks](mechanic_combinations.md). This remains structural evidence, not proof of enjoyment.

## Initial shortlist

| Experiment | Players | Evidence | Stop condition |
| --- | --- | --- | --- |
| A32 Paid Certainty | 1 | Minimax toy model | Information always worth buying or always unnecessary. |
| A34 Reactive Extraction | 1 | Exhaustive orders | All legal orders yield same target. |
| A07 Echo Gates | 1 | Bounded BFS | Ordinary pathfinding is sufficient, or arrows are unreadable. |
| A03 Shared Aperture | 1 | 27-program discrete model | Direct control is more fun or physical behavior is opaque. |
| A10 Constraint Handshake | 2 | Four-world information check | Public actions eliminate all need for signals; one player does everything. |
| A05 Inherited Surface | 2 | Paper design only | One patch trivially dominates or inherited surface is merely nuisance. |
| A23 Productive Dissent | 3 (4+ separate design) | Payoff example only | Unanimity or splitting always dominates. |

The first four have bounded rule-level results; A10 has an information check only. A05/A23 require human tests. The earlier 20-point heuristic ratings are retained for traceability, not used as evidence of novelty. Other candidates remain on hold. Search by exact input, transition, objective and decision fingerprint. [Thinky Games](https://thinkygames.com/games/), Steam, mobile stores, itch.io, BGG/BGA and publishers are useful for subsequent candidate-level comparison; coverage is not exhaustive. No published game's specific art, board, levels, text or ruleset is being replicated.
