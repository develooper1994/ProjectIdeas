# Traffic Paradox — Initial Research

[Game design](README.md)

## Research insight

[Braess paradox — University of Massachusetts](https://supernet.isenberg.umass.edu/braess/braess-new.html) describes how adding a connection can redistribute traffic at a user equilibrium and worsen everyone's travel time under certain assumptions. The [English paper by Braess, Nagurney and Wakolbinger](https://homepage.rub.de/Dietrich.Braess/Paradox-BNW.pdf#page=1) distinguishes individually favorable choices from network-wide optimum. This is a conditional phenomenon, not a general claim that new roads harm traffic.

### Original toy-network verification

Four identical travelers choose a directed route from S to T. Two intermediate nodes A and B. The S→A and B→T edges each cost 3·x time units, where x is their number of assigned travelers; A→T and S→B each cost 13. The optional A→B shortcut costs zero. This is an abstract discrete model with static demand and one traveler at a time evaluating unilateral changes; no vehicle dynamics or real-world calibration.

| Network | Stable route counts (upper, lower, shortcut) | Average time |
| --- | --- | ---: |
| Shortcut closed | (2, 2, 0) | 19 |
| Shortcut open | (0, 0, 4) | 24 |
| Shortcut open, centrally assigned split (not individually stable) | (2, 2, 0) | 19 |

Enumeration of all feasible integer allocations (5 in closed mode, 15 open) checked route costs and whether any one assigned traveler could strictly improve by switching, including the changed edge flows. Each case has the unique stable allocation shown. Both cases have the same system-wide minimum average 19 by assigning a balanced upper/lower flow. In the open case the selfish equilibrium takes 24, about 26% higher. This is a verified calculation for this toy model only, not a tested or playable game. Avoid copying the source paper's exact numerical example or any published video-game level.

## Existing game precedents (initial, not exhaustive)

| Game / source | What already exists | Our differing hypothesis to test |
| --- | --- | --- |
| [Mini Motorways](https://dinopoloclub.com/games/mini-motorways/) | Draw and redesign a road network as city demand grows. | Short fixed-network causal puzzles in which opening a shortcut can make things worse, with route-choice comparison and limited reversible network changes. |
| [Freeways](https://captaingames.itch.io/freeways) | Draw freeway interchanges, simulate traffic, optimize and avoid congestion. | Design constraints in a small prebuilt abstract graph and travel-time consequences rather than drawing arbitrary interchanges. |
| [Traffic Manager](https://play.google.com/store/apps/details?id=net.playtouch.trafficmanager) | Touch-based traffic-light control and increasingly difficult levels. | Network-wide autonomous rerouting and predicting consequences, rather than focusing on real-time intersection switching. |

The market already contains traffic games; neither congestion management nor Braess-inspired puzzles are claimed to be new. This scan establishes concrete overlaps, not the absence of direct Braess-specific competitors. Conduct a targeted competitor scan of autonomous rerouting and network paradox puzzle games before committing. All designs, feedback, worlds, maps and art must be independently created.

## Prototype validation

Check the small model independently before adding visual queues. Validate that each solution satisfies reachability, demand completion, stated time/wait thresholds and budget. Deterministic tie-breaking and seed replay are mandatory for comparable results. Distinguish static equilibrium calculation from an optional later dynamic animation model; do not present artificial queue movements as verified simulation. Test ordinary sensible decisions as well as paradoxical ones — avoid turning the game into a repeated trick of always deleting roads. Use only abstract fictional controls; no real traffic-system control or prediction.
