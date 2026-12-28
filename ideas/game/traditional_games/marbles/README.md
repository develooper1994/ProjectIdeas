# Marbles — Independent Game Family

[Traditional games](../README.md) · [Digital priorities](../digital_game_priorities.md) · [Classic-to-original design](../adaptation_design.md)

> A marble is an object, not a single game. Preserve regional variations and investigate each substantially different objective as a standalone game. No requirement to bundle or implement any of them.

![Schematic comparison of marble mechanics](../../assets/marble_game_mechanics.svg)

## Research and candidate inventory

Each row has its own candidate ID and a classic rule reference. The short descriptions are mechanic summaries, not a complete reproduction of rules. Names, geometry, turn rules, and win conditions vary by locality. The proposed evolved titles are working names, not checked trademarks or proven market gaps. Priority is preliminary digital fit, not a market assessment.

| ID | Traditional game / variant | Source context | Classic core | Possible original evolution | Priority |
| --- | --- | --- | --- | --- | --- |
| M01 | Baş / Dizmece / Tumba / Çizgi | Türkiye; Australia Line game [1, 2, 3] | Aim at a selected end of a row; the location of a hit determines how many targets are earned. | Chain Orchard — rows with branches and limited shots; choose high-value targets. | High |
| M02 | Ring / Ringtaw / Ringer / Potsies | Australia, USA [3, 4, 5] | Remove target marbles from a circle, with turn conditions based on the shooter position. | Glass Arena — moving objectives, surfaces and rebound geometry. | High |
| M03 | Üçgen / Müselles / Erret-Mutellet | Türkiye; Australia [1, 3, 6] | Clear a triangular region; in one documented version the shooter must exit too. | Prism Break — extraction puzzles with risky exit angles and changing layouts. | High |
| M04 | Kuyu / Çukur (extraction) | Türkiye [2] | Remove target marbles from a depression rather than merely entering one. | Crater Salvage — varying virtual slope and target depth, limited shots. | High |
| M05 | Gülle / Kuyu (zehir variant) | Gaziantep, Kırıkkale reference [7] | Progress through repeated target-hole successes, then qualify to eliminate opposing marbles. | Portal Rivals — score milestones unlock strategic interaction. | High |
| M06 | Kaptan | Türkiye [8] | Visit a specified sequence of holes to unlock interaction with the rival marble. | Checkpoint Captain — route order, gates and tactical positioning. | High |
| M07 | Kafa karış | Türkiye [1] | Pursue the opponent's marble; contact and sufficiently close placement are scored differently. | Near & Strike — decide between proximity, direct contact and safe positioning. | High |
| M08 | Marbles in pursuit / direct strike | Italy [9]; Indonesia [10] | Target another player's marble directly; successive shots establish a moving contest. | Trail Duel — tactical pursuit, cover and changing terrain. | Medium |
| M09 | Rolley-Hole | Kentucky/Tennessee, USA [11] | Teams complete a repeated hole sequence while disrupting opposing marbles. | Relay Wells — cooperative route planning, compact offline teams. | Medium |
| M10 | Kuličky | Czech Republic [12] | Race to sink all marbles of one's own color into a hole. | Color Sink — multiball route and shot-order puzzles. | High |
| M11 | Down the Well | California historical education resource [5] | Get closest to a hole without falling in; pushing a rival into it is allowed. | Edge of the Well — precision braking and displacement challenges. | High |
| M12 | Closest to a jack / target proximity | Lithuania museum and UK educational example [13, 14] | Place a marble closest to a target, optionally displacing the rival's marbles. | Stillpoint — target placement with shifting surfaces and few shots. | High |
| M13 | Archboard / Bridgeboard | European historical examples [15, 16] | Roll through differently valued openings rather than striking opponent marbles. | Arch Trail — score routes, moving gates and restricted shot budgets. | High |
| M14 | Drop onto a cluster | Italy [9] | Release onto a group of marbles to disperse targets; a vertical impact rather than horizontal flick. | Gravity Orchard — impact puzzles with pattern goals and varied virtual heights. | High |
| M15 | Pebble hole (distributed caches) | Italy [9] | Target holes containing different marble collections; selection changes the payoff. | Cache Quest — puzzle points and target choice, no staking or real-world prizes. | High |
| M16 | Path race (Biglie o tappi) | Italy [9] | Advance along a curving track with slopes toward the finish. | Sand Circuit — shot-based race lines and surface control. | High |
| M17 | Nine Holes (obstacle course) | Santa Clara County historic area [5] | Complete a sequence of obstacle-separated holes. | Garden Passage — compact physics courses with independent level design. | High |

M02 and M03 are kept separate because the documented triangle variant introduces a shooter-exit condition, not just a different drawn shape. M05, M06 and M09 differ in scoring/qualification or team routing; M16 uses continuous track progress while M17 uses separate hole objectives. Similar aliases and local layouts should nevertheless be compared before deciding how many independent projects are justified.

## Source-specific leads requiring verification

- Museums Victoria reports more than 150 descriptions and photographs about marble play in its Australian Children's Folklore Collection and 109 game descriptions in Dorothy Howard's collection [17]. This does not establish 109 distinct games.
- The 1960 Howard article's museum index lists terms such as Follow-Me-Taw, Black Track, Prince Henry, Wall, Poison Ring, Eye Drop, Pyramids, Football, Half Moon, Square Ring, Liney, Basins, Bunny Hole, Goot, Castles and Nux [18]. Also investigate Tractor Taw, Chasey, Greek and Allyways [3]. These are leads, not all independently verified rule sets; some index terms are equipment or aliases.
- Museums document Dutch historical examples and East Asian hole-target variants [15, 11, 19]; some are only named rather than fully described. Indonesia's pot-potan and banbanan/jarum-jaruman [10] need local rule verification. Taiwan's five-hole course [19] is an additional route variant to compare with M06, M09 and M17.
- Local names of marbles (misket, bilye, cicoz, cilli and others) are not automatically game types. Research local memories, especially provincial folklore publications, before deduplication.

## Development implications

For each candidate: first build an independent classic baseline from a verified rule variant, then assess an evolved version with original art, optional story and meaningful new mechanics. No commercial app or other proprietary game's assets, levels or interface should be reproduced. Conventional play already exists; conduct competitor research per candidate before making originality claims. In a digital adaptation use scores, non-transferable progress and fictional challenges rather than wagers or taking items of real-world value.

A small reusable projectile/physics implementation is an option if multiple prototypes prove worthwhile. Do not build a platform first. Each game may have its own standalone identity and distribution; a collection is optional.

## Sources
1. [Apaçık Radyo — Bilye, Misket, Cicoz (recollection)](https://apacikradyo.com.tr/arsiv-icerigi/bilye-misket-cicoz)
2. [Bartın Atatürk Primary School (MEB)](https://bartinataturk.meb.k12.tr/icerikler/misket_10971894.html)
3. [Museums Victoria — Marbles Games: How Do You Play?](https://collections.museumsvictoria.com.au/articles/16984)
4. [Arizona Historical Society — Marbles](https://arizonahistoricalsociety.org/education/esperanza/marbles/)
5. [Santa Clara County Parks historical teaching guide, p. 12](https://stpfriends.org/Documents/JohnDorranceParkProjects/BRTeachGuide_2011.pdf#page=20)
6. [Ege University thesis, regional triangle variant](https://acikerisim.ege.edu.tr/bitstreams/40e303df-ee43-457a-be5e-6e40bf4ab8e8/download#page=156)
7. [MEB, Anadolu Çocuk Oyunları, Gülle](https://snbaio.meb.k12.tr/meb_iys_dosyalar/62/01/738006/dosyalar/2024_09/17102554_23110340_anadolucocukoyunlari.pdf?CHK=f9a11ae177e8632d597d5fd2443a8819#page=49)
8. [Zonguldak Pusula — Kaptan (local account)](https://www.pusulagazetesi.com.tr/kazan-comlek-patladi)
9. [Erasmus+ GameOn Traditional Games, Biglie o tappi](https://ec.europa.eu/programmes/erasmus-plus/project-result-content/75b9fdab-4661-48a8-88f3-73fd90e8fc83/GameOn__Traditional_Games.pdf#page=56)
10. [Museum Sonobudoyo — Indonesian marbles](https://sonobudoyo.jogjaprov.go.id/en/tulisan/read/kelereng-nekeran-atau-gundu--permainan-sederhana-yang-mengajarkan-ketangkasan-dan-sportivitas)
11. [National Marble Museum — Rolley-Hole](https://magwv.org/our-collection/national-marble-museum/marble-rules/the-historical-game-of-rolley-hole/)
12. [Czech Scouts guide, Kuličky, official federation rules summary](https://krizovatka.skaut.cz/files/780ec320-2079-47f3-b48d-de8ce32c150c#page=34)
13. [National Museum, Palace of the Grand Dukes of Lithuania — Marbles](https://artsandculture.google.com/asset/marbles-unknown/XgEJA0jfLd9fAw?hl=en)
14. [University of Exeter — Marbles (family variant)](https://sites.exeter.ac.uk/exploring-diagnosis/40-home-based-games-for-families/marbles/)
15. [National Marble Museum — Origin of the Game of Marbles](https://magwv.org/our-collection/national-marble-museum/marble-history/the-origin-of-the-game-of-marbles/)
16. [Object Lessons — Marble Bridge Game replica](https://www.objectlessons.org/childhood-and-games-tudors/marble-bridge-game-tudor-replica/s66/a1092/)
17. [Museums Victoria — Marble Playing in the 1950s](https://collections.museumsvictoria.com.au/articles/16983)
18. [Museums Victoria — Dorothy Howard's 1960 article abstract](https://collections.museumsvictoria.com.au/items/2110275)
19. [Elmbridge Museum — Toys from the Past teacher notes](https://elmbridgemuseum.org.uk/wp-content/uploads/2021/09/Toys-from-the-Past-Box-1-Teachers-Notes.pdf#page=18)

Original schematic image above is explanatory, not historical photography or final game art.
