# Optimization & Paradox Lab — mechanic source catalog

[Mechanics lab](../README.md) · [Network transfer](network_transfer.md) · [Worked examples](worked_examples.md) · [Traffic Paradox](../../small_games/traffic_paradox/README.md)

> Research branch, 2026-12-30. Thirty-three problem families across operations research, algorithms, probability and game theory. These are documented mechanic leads, not 33 distinct commercially novel games, implementation commitments, or an exhaustive mathematical survey. Source IDs below link to independently available research resources. Each entry gives the underlying problem, a solution method/interpretation (with assumptions) and an independently designed gameplay hypothesis. Some overlap earlier project entries and should be merged, not double-counted.

## Core design

**Simple interaction; complex consequence.** Visualize the system; let the player manipulate one thing and predict the result. Use tap, drag, swipe, or one button to simulate; 2D first, 2.5D/3D only when it creates an actual spatial problem. Distinguish a puzzle with a provable solution from a probabilistic decision challenge. Give undo, immediate explanation, short sessions, optional goals and progressive rule combinations. Avoid spreadsheet chores, naked algorithm quizzes, unlabelled random failure, real-money gambling or unnecessarily realistic operational simulation.

Solution methods are for validating levels, comparing choices and creating difficulty hints, not instructions to reproduce an existing game. A feasible solution is not always optimal. Exact algorithms are appropriate on bounded instances; a heuristic result is not certified optimal without a proof, bound, or exhaustive check. Do not promise that solving an NP-hard large instance is cheap. Keep player actions separate from the offline solver.

## Adaptive flow, movement and shared capacity

| ID | Problem | Underlying objective / surprise | Solution approach | Original game hypothesis | Modes | Research source IDs | Disposition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PO01 | Braess paradox / selfish routing | Adding a link can increase individually stable journey cost under a specified congestion function. | Enumerate route allocations for a tiny instance; compare equilibrium against the system optimum; test a changed link or rule. | Shortcut Trap; tap an edge, predict then observe autonomous redistribution. Transfer to fictional data, canals and parcel networks. | 1 | S01,S02 | High; existing G10 Traffic Paradox |
| PO02 | Shortest path / local-greedy failure | Locally cheapest next edge can lead to an expensive total route. | Dijkstra for nonnegative edge costs, A* with admissible heuristic and proper reopening or a consistent heuristic; enumerate tiny paths. | Ribbon Route; draw a path over weighted tiles, preview costs, optional state-dependent gates. | 1,2 | S03,S06 | Medium alone; combine with arrival constraints |
| PO03 | Maximum flow / minimum cut | Maximum transport is limited by a cut, not necessarily the visibly narrowest individual link. | Max-flow algorithm and a matching cut certify the optimum in a single-commodity network. | Bottleneck Bloom; place two upgrades to feed all gardens; moving dots reveal underused paths. | 1 | S04,S05 | High; extends TP07 / S09 |
| PO04 | Minimum-cost flow | Deliver a prescribed quantity at minimum total transport cost subject to capacities. | Min-cost flow for linear edge costs and compatible integer capacities; compare feasible assignments. | Parcel Balance; drag allocations, pay scarce tokens, deliver to all destinations. | 1 | S03,S04 | High; contrast with maximizing volume |
| PO05 | Multicommodity flow | Different origin/destination pairs compete for shared capacity. | Linear programming for splittable flows; integer programming or bounded search for unsplittable parcels. | Color Junction; rotate routers to deliver marked colors without stealing all capacity from another. | 1,2 | S03 | High; visible conflicts |
| PO06 | Queueing and bottlenecks | Demand variations and service rates cause queues; stable-system mean L = arrival rate × mean time. | Compare arrival/service capacity and discrete-event simulations; Little's law is a consistency relation, not a scheduling rule. | Queue Garden; open a temporary service lane, route a colored batch, prevent long-wait outliers. | 1 | S07 | High; no need for realistic simulation |
| PO07 | Exclusive-resource scheduling (rail variant) | Two moving agents need the same one-capacity segment at different times. | Search a time-expanded toy graph or use nonoverlap constraints; minimize finish time while satisfying all moves. | Passing Point; choose which toy train leaves first or waits in a fictional siding; tap-to-schedule. | 1,2 | S08,S19 | High; distinct from autonomous routing |
| PO08 | Deadlock / circular wait | Every agent holds one resource and waits for another; no one can proceed. | Prevent a circular wait using a consistent resource order or allow release; validate reachability using state search. | Release Loop; freeing a single token breaks a circular wait; score all agents completing rather than idle count. | 1,2 | S09 | High; visually intuitive |
| PO09 | Uncertain route choice (Canadian Traveller) | Obstacles become known only by visiting or inspecting locations. | For small known distributions, search belief states; compare robust policies and value of information, not omniscient paths. | Fog Courier; choose an exploration route and limited scouts; avoid being trapped by missing links. | 1 | S31 | High; overlaps G32 Hidden Cost Map |

## Combinatorial construction, allocation and optimization

| ID | Problem | Underlying objective / surprise | Solution approach | Original game hypothesis | Modes | Research source IDs | Disposition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PO10 | Minimum spanning tree | Connect all nodes with minimum total edge weight; cycles are unnecessary for that objective. | Kruskal or Prim on undirected weighted graphs; verify all connected and total weight. | Lantern Grove; choose minimum-cost bridges to connect islands; optional fault-tolerant variants change the objective. | 1 | S10 | Medium; ordinary tree connection alone is common |
| PO11 | Traveling salesperson (TSP) | Visit each location and return with minimum total distance. | Exhaustive permutations / Held–Karp for small maps; local improvements for larger instances, no unproven optimality claim. | Festival Loop; redraw one loop between small landmarks, compare total distance and local-greedy traps. | 1,2 | S11 | Medium; add original constraints |
| PO12 | Vehicle routing with capacity/time windows | Several routes must cover deliveries within vehicle and time limits. | Constraint or integer models; small exact enumeration, large routing heuristics with feasibility checks. | Cloud Couriers; drag delivery tokens between creatures that have different capacity and time windows. | 1,2 | S11,S12 | High; keep 2–3 carriers initially |
| PO13 | Assignment problem | Distinct tasks and agents have different costs; locally best pair can block better overall allocation. | Hungarian / linear-sum assignment, min-cost flow, or enumerate permutations. | Buddy Match; hand tokens to helpers, minimize total time; show individual and global trade-offs. | 1 | S13 | Medium–high; concise |
| PO14 | Stable matching | Both sides have preferences; a blocking pair wants to switch to each other. | Deferred acceptance under standard strict complete preferences; stable does not necessarily maximize total score. | Creature Homes; tap assignments and observe unsatisfied mutual swaps; compare fairness objectives separately. | 1,2 | S14 | High; social feedback |
| PO15 | 0–1 knapsack | Choose a valuable subset within a capacity; value/weight greed can fail. | Integer dynamic programming or enumerate subsets for small integer capacities. | Pocket Treasures; select only limited gems, maximize points; later add meaningful interactions, not just numbers. | 1 | S15 | Medium; visual selection |
| PO16 | Bin packing | Fit every item into the fewest identical capacity containers. | Try first-fit decreasing as a heuristic; certify tiny optima by exhaustive partitions or lower bounds. | Cargo Nest; drag parcels into pods, compare wasted space and reorganize. | 1,2 | S15 | Medium; differentiate from geometric packing |
| PO17 | Set cover | Cover all targets with the fewest chosen sets; maximum immediate coverage can be wasteful. | Greedy approximation, exact subset enumeration for small instances. | Glow Spots; place a limited number of overlapping light regions to cover all flowers. | 1 | S16 | High; overlaps TP12, use exclusion or changing sets |
| PO18 | Graph coloring | Adjacent vertices cannot share a label; minimize number of labels. | Greedy is a baseline, not generally optimal; exact backtracking / constraint solving on small graphs. | Chroma Neighbors; paint mutually incompatible creatures with few palettes; topology varies. | 1,2 | S17 | Medium; add constraints without forcing tedious recoloring |
| PO19 | Exact cover | Select sets so every required element is covered exactly once. | Algorithm X / dancing links or backtracking; track zero, one, or multiple solutions. | Pattern Seal; place symbolic panels covering unique marks; no duplicate coverage or copied puzzle layouts. | 1 | S18 | High; overlaps TP32 if spatial |
| PO20 | Job shop scheduling | Ordered tasks share machines; no overlapping use and minimize completion time. | CP-SAT no-overlap and precedence constraints; tiny schedules enumerated. | Clockwork Kitchen; drag short action strips on a timeline; watch toy processes run in parallel. | 1,2 | S08,S19 | High; unlike macro factory management |
| PO21 | Constraint satisfaction | Satisfy local logical relations jointly rather than maximize a single scalar. | Backtracking with propagation, SAT/CP, and independent solution verification. | Rule Lanterns; tap cells subject to visible neighboring constraints; progressively compose rules. | 1 | S19 | High if new interaction; overlaps G02 and TP02 |
| PO22 | Multiobjective / Pareto trade-offs | A faster solution may cost more or leave fewer resources; there may be no single best answer. | Enumerate feasible options and retain nondominated ones; objective thresholds or preference-weighted goals. | Balance Board; rearrange routes or components to earn distinct speed, resilience and budget achievements. | 1,2 | S20 | High as shared scoring layer, not standalone by default |

## Probabilistic and social surprises

| ID | Problem | Underlying objective / surprise | Solution approach | Original game hypothesis | Modes | Research source IDs | Disposition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PO23 | Monty Hall / informative reveal | A reveal chosen by a knowledgeable host changes conditional probabilities. | With uniform three options and guaranteed valid reveal/offer, switch wins 2/3; other reveal policies can change the answer. | Signal Hunt; choose hidden tokens, decode the explicitly stated clue rule, compare policies across trials. | 1 | S21 | Low as one-off; combine varied known clue policies |
| PO24 | Simpson's paradox | An aggregate comparison reverses within groups because group weights differ. | Inspect subgroup rates and weights; select a comparison appropriate to the question; causal interpretation needs assumptions. | Two Village Mystery; reveal categories and predict outcomes; transparent counts and explanations. | 1 | S22 | Medium; information discovery not math quiz |
| PO25 | Inspection paradox / uneven intervals | Random observations oversample longer intervals; waiting can exceed half the mean interval. | For stationary interarrival gaps with finite moments, expected forward wait is E[T²]/(2E[T]); evenly spaced gap schedules reduce it at fixed mean. | Beat Stop; rearrange departure intervals to reduce passenger wait without adding vehicles. | 1 | S23 | High; tangible and predictive |
| PO26 | Nontransitive dice or pairwise matchups | A beats B more often, B beats C, C beats A; no global best option. | Count equiprobable outcomes; analyze each matchup instead of ranking by one scalar. | Creature League; draft symbolic teams with cyclic strengths and visible matchup rules, no gambling stakes. | 1,2 | S24 | High; competitive or deterministic variation |
| PO27 | Condorcet cycle | Majority pairwise preferences can form a cycle even if each voter ranks consistently. | Tabulate pairwise votes; declare no Condorcet winner in a cycle; alternative rules require explicit objectives. | Council Tiles; choose a rule or proposal that satisfies competing fictional groups; different public goals. | 1,2,3+ | S25 | Medium; distinguish from dice and avoid political manipulation |
| PO28 | Prisoner's dilemma | In the one-shot standard payoff ordering, unilateral defection is individually dominant, mutual cooperation better than mutual defection. | Analyze best responses and mutual payoff; repeated-play solutions depend on horizon, information and rewards. | Garden Pact; choose resource donations with explicit payoffs; optional cooperative and opponent modes. | 1,2 | S26 | Medium; existing bluff/economy overlap |
| PO29 | Tragedy of the commons | Individual consumption can exhaust a shared renewable resource. | Compare unconstrained choices with agreed quotas or shared goals under the stated regeneration rule; no universal policy. | Shared Spring; manage fictional renewable water with autonomous creatures; everyone must finish supplied. | 1,2,3+ | S26 | High; ecology/economy overlap |
| PO30 | Parrondo's paradox | Certain state-dependent losing strategies can yield positive expected growth under a mixing schedule. | Model state-transition matrices and stationary expected rewards; directly test assumptions and mixtures. | Pulse Exchange; alternate two fictional state operations to build a stable energy cycle; deterministic puzzle first, no betting. | 1 | S27 | Medium; hypothesis only; not any two losing rules |
| PO31 | Birthday collision | Pairwise coincidences become likely faster than intuition suggests. | Use the complement product for uniform independent categories, or exact counts for a custom distribution. | Match Garden; predict collision counts or choose minimal unique labels in a toy system. | 1 | S28 | Low alone; optional short discovery challenge |

## Decisions under limited future information

| ID | Problem | Underlying objective / surprise | Solution approach | Original game hypothesis | Modes | Research source IDs | Disposition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PO32 | Secretary problem / optimal stopping | Irrevocable selection from a random sequence of distinct relative ranks. | Classic objective selects best; approximate 1/e sample fraction asymptotically, then next record; finite n solved exactly. | Comet Collector; observe brief passing fictional specimens, choose when to catch one; varied stopping objectives. | 1 | S29 | Medium; avoid purely luck-based score |
| PO33 | Ski rental / online buy-or-rent | Pay repeatedly or invest once before knowing how long the need lasts. | Deterministic break-even threshold gives classic competitive bound about 2 under standard costs; exact discrete boundary depends on convention. | Tool Trail; rent temporary tools or permanently unlock one for the run, uncertain length; no real payments. | 1 | S30 | Medium–high; replay via seeded arrival durations |

## Shortlist for discussion, not a build order commitment

Prioritize causal, directly visible surprises and meaningful repeated decisions. Do not expand all 33 at once.

| Candidate | Why | Minimal screen |
| --- | --- | --- |
| PO01 + PO03 | Adding capacity/links can cause an unintended redistribution, whereas real max-flow improvements are possible under central allocation; compare the two. | 4 nodes, 1 optional link, visible travel time and arrivals |
| PO07 + PO08 | Waiting instead of moving can prevent an abstract shared-resource deadlock. | 2 autonomous toy movers, 1 shared lane and 1 safe holding spot |
| PO17 + PO18 | A seemingly efficient local choice can force extra moves later. | 6 visible targets or 4 connected tiles |
| PO25 | Same number of departures, different wait — player can see effect without arithmetic. | 2 cyclic departure markers, simple passenger arrivals |
| PO15 + PO16 | Container/selection puzzles, contrasting objectives; natural direct dragging. | 3 treasure items and limited capacity; separate all-items packing mode |
| PO26 + PO27 | Cyclic comparison rather than scalar power; optional two-human and 3+ modes. | 3 symbols, visible matchup diagram, several seeded rounds |

PO23, PO30 and PO31 can be interesting discoveries but may become one-trick puzzles; do not elevate them to full games unless varied rule interactions demonstrate replay value. No chance-only rewards or wagering.

## Existing game precedents and differentiation

- G01 Mini Motorways and G02 Freeways establish road-building/traffic-flow play. PO01 is a proposed short equilibrium-vs-optimum puzzle, not a novel category by itself.
- G03 Railbound and G04 Train Valley establish track placement and train-management play. PO07/08 focus on a small shared-resource state decision and explaining timing, not reproducing their tracks, visuals or mechanics combination.
- G05 Zachtronics's engineering puzzles demonstrate rich construction and optimization. The mobile target here is small tactile decisions and understandable causes, not rebuilding those games. Use independent rules, level layouts, art, sound and UI.

Published game references are preliminary competitor checks, not market-gap proof. Search each shortlisted combination separately before implementation. Compare also [earlier science/minigame ideas](../inspiration_sources.md), [scalable progression](../progression_and_topology.md), [mechanic catalog](../catalog.md), [spatial puzzles](../talos_inspired/README.md) and [economy/bluff](../../board_games/economy_and_bluff.md). Early player modes are hypotheses, not a requirement for networking.

## Source registry

The following are the research sources used for problem definition or related solution methods. Except for the game listings labelled G, they are educational, research or algorithm references. A source can substantiate a general problem without being a source of the new game design. Links were retrieved in this initial pass; no blanket rights to external images or other assets.

| ID | Source |
| --- | --- |
| S01 | [Braess paradox — University of Massachusetts](https://supernet.isenberg.umass.edu/braess/braess-new.html) |
| S02 | [Selfish routing and communication networks — Stanford, Roughgarden](https://theory.stanford.edu/~tim/f16/l/l7.pdf#page=1) |
| S03 | [Network optimization — MIT OpenCourseWare](https://ocw.mit.edu/courses/15-082j-network-optimization-fall-2010/pages/syllabus/) |
| S04 | [Network flows — OR-Tools](https://developers.google.com/optimization/flow?hl=en) |
| S05 | [Max-flow min-cut theorem — MIT](https://learn.mit.edu/c/topic/programming-coding?resource=21471) |
| S06 | [Informed search — Berkeley AIMA](https://aima.cs.berkeley.edu/4th-ed/slides-pdf/chapter04a.pdf#page=16) |
| S07 | [Queues and Little's law — MIT](https://ocw.mit.edu/courses/15-760a-operations-management-spring-2002/e6c66bef8fc37c9f4928ea8f816895ab_lecture8_feb22.pdf#page=9) |
| S08 | [Job shop scheduling — OR-Tools](https://developers.google.com/optimization/scheduling/job_shop) |
| S09 | [Deadlock — IBM](https://www.ibm.com/docs/en/ztpf/1.1.2026?topic=processing-deadlock) |
| S10 | [Greedy algorithms and minimum spanning trees — MIT](https://ocw.mit.edu/courses/6-046j-introduction-to-algorithms-sma-5503-fall-2005/07deed5b5a439ef982ef40aaa282d444_lec16.pdf#page=9) |
| S11 | [Vehicle routing — OR-Tools](https://developers.google.com/optimization/routing?hl=en) |
| S12 | [Vehicle routing with time windows — OR-Tools](https://developers.google.com/optimization/routing/vrptw) |
| S13 | [Assignment — OR-Tools](https://developers.google.com/optimization/assignment) |
| S14 | [Two-sided matching — University of Amsterdam](https://staff.science.uva.nl/~ulle/teaching/comsoc/2010/slides/comsoc-matching.pdf#page=4) |
| S15 | [Packing — OR-Tools](https://developers.google.com/optimization/pack) |
| S16 | [Approximation algorithms, vertex/set cover — MIT](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/a4a7f356ba3e65a00ad2bdcfed6e0f35_MIT6_046JS15_lec17.pdf#page=1) |
| S17 | [Graph coloring — MIT](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/mit6_1200j_s24_lec11.pdf#page=8) |
| S18 | [Algorithm X for exact cover — Knuth](https://cs.stanford.edu/~knuth/programs.html) |
| S19 | [Constraint optimization — OR-Tools](https://developers.google.com/optimization/cp) |
| S20 | [Pareto optimality — Stanford, Boyd](https://web.stanford.edu/~boyd/cvxbook/bv_cvxslides.pdf#page=145) |
| S21 | [Monty Hall — MathWorld](https://mathworld.wolfram.com/MontyHallProblem.html) |
| S22 | [Simpson's paradox — Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/paradox-simpson/) |
| S23 | [Inspection paradox — IOP research article](https://iopscience.iop.org/article/10.1088/1751-8121/ac3cdf) |
| S24 | [Nontransitive dice — MathWorld](https://mathworld.wolfram.com/NontransitiveDice.html) |
| S25 | [Voting methods and Condorcet cycle — Stanford Encyclopedia](https://plato.stanford.edu/archives/spr2019/entries/voting-methods/) |
| S26 | [Prisoner's dilemma and commons — Stanford Encyclopedia](https://plato.stanford.edu/entries/prisoner-dilemma/) |
| S27 | [Parrondo's paradox — MathWorld](https://mathworld.wolfram.com/ParrondosParadox.html) |
| S28 | [Birthday problem — MathWorld](https://mathworld.wolfram.com/BirthdayProblem.html) |
| S29 | [Secretary problem — MathWorld](https://mathworld.wolfram.com/SecretaryProblem.html) |
| S30 | [Online algorithms, ski rental — Stanford course notes](https://theory.stanford.edu/~trevisan/cs261/all-notes-2010.pdf#page=110) |
| S31 | [Canadian Traveller problem — AAAI](https://cdn.aaai.org/AAAI/2008/AAAI08-154.pdf) |
| G01 | [Mini Motorways — developer](https://dinopoloclub.com/games/mini-motorways/) |
| G02 | [Freeways — developer](https://captaingames.itch.io/freeways) |
| G03 | [Railbound — developer's app listing](https://play.google.com/store/apps/details?id=com.Afterburn.Railbound) |
| G04 | [Train Valley — Epic storefront](https://store.epicgames.com/p/train-valley-ead642?lang=en-US) |
| G05 | [Opus Magnum and Infinifactory — Zachtronics](https://www.zachtronics.com/zachademics/) |

## Next research gate

For each shortlisted candidate: create 3–5 original paper or minimal HTML toy scenarios, verify feasible solutions and objective bounds, compare a baseline without the new rule, check whether repeated solve patterns differ, and ask players if they voluntarily replay. No new games built here. [Worked examples](worked_examples.md) document initial numeric witnesses.

## Follow-up — unified game, data and new pattern mechanics

Prefer [one modular game](unified_game.md) if combinations create consequential decisions; split or revise when they don't. [Competitive evidence](competitors.md) includes a direct Braess-paradox mobile game and mixed-mechanic precedents. [Optional real-world data](real_data.md) and [compression and sequence inference](pattern_compression.md) extend the catalog. [Browser experiment](prototype/README.md) includes seven original levels and reproducible checks. No expansion to the 33 PO identifiers; PC01–PC08 are a separate extension.
