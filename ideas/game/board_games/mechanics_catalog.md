# Boxed and Tabletop Games — Mechanic Catalog

[Board-game research](README.md) · [Player-mode filters](../player_modes.md)

> Research snapshot, 2026-12-29. 40 mechanism groups, deliberately sampled across traditional, modern and adjacent tabletop/card games. The names of published games identify research references, not instructions to recreate them. Each digital concept is independently designed; use none of a published game's specific artwork, text, characters, boards, levels or distinctive implementation.

![Original mechanic relationship diagram](../assets/board_mechanic_map.svg)

Digital modes (1, 2, 3+) are hypotheses, not the published game's original player counts. Solo can be a puzzle or require an independently designed AI/rule variant; some mechanisms are naturally social. P1 = prototype candidate; P2 = additional design/research; these are not market rankings. Generic classification links support category discovery, not proof of competitor absence.

| ID | Mechanic family | Research reference | Abstract interaction | Proposed modes | Priority | Independent digital direction |
| --- | --- | --- | --- | --- | --- | --- |
| B01 | Alignment / connection | [Morris, Go, connection games](https://www.tradgames.org.uk/) | Place or move pieces to create spatial relationships. | 1,2 | P1 | Compact local solver and original graph layouts. |
| B02 | Asymmetric pursuit / capture | [Tafl, Fanorona (traditional references)](https://www.tradgames.org.uk/) | Different sides or capture rules create tactical objectives. | 1,2 | P1 | Asymmetric escape puzzles on original maps. |
| B03 | Race and route choice | [Pachisi, Backgammon, Peçiç](https://www.tradgames.org.uk/) | Advance pieces with movement constraints and tactical risk. | 1,2,3+ | P1 | Short routes and risk tradeoffs. |
| B04 | Seed redistribution | [Mancala family](https://ludii.games/) | Redistribute resources across positions and plan capture. | 1,2 | P1 | Variant-aware puzzles; traditional rules must be verified. |
| B05 | Spatial packing / pattern drafting | [Azul (published reference)](https://store.asmodee.com/products/azul) | Select pieces and place them to satisfy patterns and constraints. | 1,2,3+ | P1 | Different shape systems and objectives; no replication of Azul's layout or scoring. |
| B06 | Growing tile networks | [Carcassonne (published reference)](https://www.zmangames.com/game/carcassonne/) | Build a shared map by connecting pieces. | 1,2,3+ | P1 | Original network geometry and rules; procedural map challenges. |
| B07 | Evolving board | [Hive (published reference)](https://store.steampowered.com/app/251210/Hive/) | Pieces form the playable space as the game progresses. | 1,2 | P1 | Dynamic topology and different move objectives. |
| B08 | Action points | [BGG mechanisms index](https://boardgamegeek.com/wiki/page/mechanics) | Spend a limited turn budget on competing actions. | 1,2,3+ | P1 | Tiny missions with tight action economy. |
| B09 | Worker/action placement | [BGG mechanism entry](https://boardgamegeek.com/boardgamemechanic/2082/worker-placement) | Claim scarce actions, limiting others' options. | 1,2,3+ | P2 | A short asymmetric allocation challenge, no large management sim. |
| B10 | Action programming / queues | [Board Game Design Lab index](https://boardgamedesignlab.com/mechanism-master-list/) | Select actions before resolving them in order. | 1,2,3+ | P1 | Program a short sequence to solve or race through a changing field. |
| B11 | Card drafting | [7 Wonders (published reference)](https://en.boardgamearena.com/gamepanel?game=sevenwonders) | Choose from a shared or circulating selection. | 1,2,3+ | P1 | Adapt choosing under scarcity, independent rules and theme. |
| B12 | Deck composition | [Dominion (published reference)](https://www.riograndegames.com/games/dominion/) | Alter the set of future actions or draws by changing a deck. | 1,2,3+ | P1 | Compact evolving toolset; distinct from Dominion. |
| B13 | Bag/pool composition | [Quacks of Quedlinburg (retailer reference)](https://kaissagames.com/b2c_en/the-quacks-of-quedlinburg-smd88220-b2c-en.html) | Modify the probability distribution of future draws. | 1,2,3+ | P1 | An original probability-control puzzle, no real stakes. |
| B14 | Engine/tableau build | [Splendor Duel (published digital reference)](https://en.boardgamearena.com/news?id=760) | Acquire effects that change future resource generation and actions. | 1,2,3+ | P2 | Small, visible interaction chain; not copied card sets. |
| B15 | Set collection | [Pagat exchange-game classification](https://www.pagat.com/class/) | Assemble valuable matching or complementary sets. | 1,2,3+ | P1 | Changing set goals and hand constraints. |
| B16 | Trick taking | [The Crew (published reference; cooperative variant)](https://thamesandkosmos.com/products/the-crew) | Choose cards against other plays and meet trick objectives. | 1,2,3+ | P1 | Explore traditional trick-taking first; design original mission constraints. |
| B17 | Shedding / climbing | [Pagat classification](https://www.pagat.com/class/) | Empty a hand under play-order and comparison constraints. | 1,2,3+ | P1 | Changing allowed patterns and tight hand puzzles. |
| B18 | Fishing / card capture | [Cassino and variants (Pagat family)](https://www.pagat.com/class/) | Capture table cards by permitted comparisons. | 1,2,3+ | P1 | Original arithmetic or pattern capture challenges. |
| B19 | Matching / linking | [Dominoes, matching card games](https://www.pagat.com/class/) | Connect pieces under compatibility constraints. | 1,2,3+ | P1 | Multi-dimensional connectors, rule changes. |
| B20 | Card layout / patience | [Solitaire family](https://www.pagat.com/class/) | Arrange a constrained layout to reach target order. | 1,2 | P1 | Procedural puzzles and undo/analysis tools. |
| B21 | Comparison / partition | [Pagat classification](https://www.pagat.com/class/) | Compare selections or divide a hand into subgroups. | 1,2,3+ | P2 | Scoring-only allocation puzzles; exclude betting/real stakes. |
| B22 | Risk versus stopping | [Can't Stop (published digital reference)](https://en.boardgamearena.com/gamepanel?game=cantstop) | Decide when to bank progress versus proceed under uncertainty. | 1,2,3+ | P1 | Original uncertainty system, no betting or monetized risk. |
| B23 | Dice assignment and combination | [King of Tokyo (published digital reference)](https://www.microids.com/king-of-tokyo/) | Choose outcomes or allocate randomized actions. | 1,2,3+ | P1 | Minimal number/shape challenges; original action system. |
| B24 | Roll/draft-and-write | [BGG Dice category](https://boardgamegeek.com/boardgamecategory/1017/dice) | Convert shared outcomes into private, constrained placement marks. | 1,2,3+ | P1 | Daily grid challenges and asynchronous scores. |
| B25 | Auction / bidding | [BGG mechanics index](https://boardgamegeek.com/wiki/page/mechanics) | Allocate finite fictional resources to compete over choices. | 1,2,3+ | P2 | Score-only offers, no monetary wagering or real marketplace. |
| B26 | Network / route building | [BGG mechanics wiki](https://boardgamegeek.com/wiki/page/mechanics) | Connect locations under placement or capacity constraints. | 1,2,3+ | P1 | Short routing puzzles and competing paths. |
| B27 | Pickup and delivery | [BGG design index](https://boardgamedesignlab.com/mechanism-master-list/) | Move items from sources to destinations under constraints. | 1,2,3+ | P1 | Small route optimization with changing priorities. |
| B28 | Area majority / influence | [BGG mechanisms index](https://boardgamegeek.com/wiki/page/mechanics) | Gain a relative advantage in shared regions. | 1,2,3+ | P1 | Abstract short maps; connect with Saplatmaç without copying published games. |
| B29 | Cooperative system pressure | [Pandemic (published reference)](https://www.zmangames.com/game/pandemic/) | Coordinate while a shared adverse process evolves. | 1,2,3+ | P2 | Small original shared puzzle with AI teammates or local cooperation. |
| B30 | Restricted information / communication | [Hanabi (published digital reference)](https://en.boardgamearena.com/gamepanel?game=hanabi) | Players see different information and communicate imperfectly. | 1,2,3+ | P1 | Original asymmetric clues, team tasks, bots only if believable. |
| B31 | Hidden roles / conflicting goals | [Saboteur (published digital reference)](https://en.boardgamearena.com/gamepanel?game=saboteur) | Some participants secretly pursue incompatible objectives. | 3+ | P2 | Human group game; do not treat bots as equivalent without testing. |
| B32 | Deduction / hidden state | [The Search for Planet X (published reference)](https://renegadegamestudios.com/the-search-for-planet-x/) | Infer a hidden configuration through constrained observations. | 1,2,3+ | P1 | Original hidden-state generator and information-budget puzzles. |
| B33 | Semantic association / clue giving | [Codenames (published reference)](https://www.czechgames.com/games/codenames-2015) | Communicate relationships between concepts under clue restrictions. | 1,2,3+ | P2 | New language puzzle rules; validate cultural and linguistic ambiguity. |
| B34 | Real-time timing / simultaneous action | [BGG design index](https://boardgamedesignlab.com/mechanism-master-list/) | Resolve competing actions under time limits. | 1,2,3+ | P1 | Short timing puzzles, optional untimed accessibility mode. |
| B35 | Scenario / branching narrative | [BGG mechanics wiki](https://boardgamegeek.com/wiki/page/mechanics) | Decisions change scenario state and later possibilities. | 1,2,3+ | P2 | Short original stories and replayable outcomes, not licensed worlds. |
| B36 | Sliding puzzles | [15 puzzle (historical puzzle)](https://mathworld.wolfram.com/15Puzzle.html) | Rearrange a constrained configuration using a vacancy. | 1,2 | P1 | Procedural solvable layouts, variant shapes. |
| B37 | Physics / dexterity tabletop | [Tiddlywinks; Carrom; Sjoelbak; Bagatelle](https://www.tradgames.org.uk/) | Manipulate pieces physically under precision constraints. | 1,2,3+ | P1 | See traditional discovery audit, preserve different goals. |
| B38 | Modular turn roles | [BGG mechanics wiki](https://boardgamegeek.com/wiki/page/mechanics) | Players have varying abilities or available actions. | 1,2,3+ | P2 | Minimal asymmetric challenge; balance first. |
| B39 | Trading / negotiation | [BGG mechanism taxonomy](https://boardgamegeek.com/wiki/page/mechanics) | Exchange resources or make agreements with other players. | 2,3+ | P2 | Group play; avoid building large simulated economies. |
| B40 | Objective selection / contract fulfillment | [Board Game Design Lab index](https://boardgamedesignlab.com/mechanism-master-list/) | Select or fulfill tasks under common resource constraints. | 1,2,3+ | P1 | Short tasks, optional hidden objectives and adaptive puzzles. |

## Boundaries

No modern commercial game is a classic-mode implementation target. Use generic decision mechanics as inputs for original rules, objectives, components, visual language and progression. For historical games verify the rules and rights status of the specific source; independently render the board and pieces. Even familiar mechanics need a meaningful differentiator and player testing before investing.

## B41–B52: economic and social extensions

See [economic and bluff mechanics](economy_and_bluff.md) for the first-class extensions and sources. These supplement, rather than silently change, the original 40-family snapshot.
