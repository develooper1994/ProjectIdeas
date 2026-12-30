# Worked Examples — Puzzle-Sized Decision Witnesses

[Catalog](README.md) · [Network transfer](network_transfer.md)

These original tiny instances illustrate why a simple player's decision can require global reasoning. They are not copied commercial game levels. The finite checks were performed during research by enumerating or calculating the stated allocations, tours, colorings, subsets or pair outcomes where applicable; other proofs use clear lower bounds or direct arithmetic. No playable prototype or user tests. Values are specific to the toy models, not empirical measurements.

![Original numerical comparison of nine worked examples](../../assets/optimization_witnesses.svg)

## Network and timing

### W01 — Braess (PO01)
See [Traffic Paradox verification](../../small_games/traffic_paradox/research.md): four travelers, cost 3x on two shared edges, cost 13 on the two other edges, and an optional zero-cost shortcut. Checking 5/15 allocations finds average travel costs 19 without the shortcut, 24 at the open-link equilibrium, while a centrally assigned open network can achieve 19. Lesson: the player's network choice is evaluated against agent behavior, not a fixed flow.

### W02 — max flow and bottleneck upgrade (PO03)
Directed edges S→A capacity 4, S→B 3, A→T 2, A→B 2, B→T 3. A feasible flow sends 2 on S→A→T and 3 on S→B→T. The terminal cut capacity 2+3 certifies optimum **5**; enumeration also finds allocations using A→B with the same optimum. Upgrading S→A alone cannot improve this cut. A player must identify which capacity limits the objective.

### W03 — rail-inspired resource schedule (PO07/PO20)
Two fictional jobs A: X for 2 ticks then Y for 3; B: Y for 2 then X for 3. X and Y each accept at most one token at a time. Sequential processing completes in 10 ticks. Parallel schedule: A uses X at 0–2, Y at 2–5; B uses Y at 0–2, X at 2–5. Completion **5**, optimal because each job individually needs 5 sequential ticks. Treat all intervals half-open; this is a toy schedule, not railway control.

### W04 — circular waiting (PO08)
Two toy characters each hold one key and need the other to finish. With both holding and waiting, neither can progress. A rule allowing release, or enforcing identical acquisition order from the beginning, gives completion. A later puzzle can make release consume one scarce action. Reachability must be checked: if release is forbidden in a deadlock, the level must permit undo or a valid earlier choice.

### W05 — irregular departures (PO25)
Two periodic gaps 2 and 8, same long-run mean gap 5. Uniform observation over a cycle gives expected remaining wait (2²+8²)/(2·(2+8)) = **3.4** ticks. Regular gaps 5 and 5 give **2.5**. No additional departures are required; arrivals are uniform in this toy cycle. Real demand and service need not obey these assumptions. The puzzle can visually show waiting tokens.

## Combinatorial examples

| ID | Original instance | Tempting choice | Verified better solution or bound |
| --- | --- | --- | --- |
| W06 / PO11 | Six Euclidean points: 0=(0,0), 1=(-1,5), 2=(5,4), 3=(5,-3), 4=(3,-4), 5=(3,2). Start/finish 0. | Nearest-neighbor route 0–5–2–1–4–3–0, length 30.4326. | Enumerating all 5! = 120 tours yields 0–1–2–5–3–4–0 (or reverse), optimum 26.6314. |
| W07 / PO13 | Two agents, task cost matrix rows [1,2] and [2,9]. | Cheapest pair first gives 1+9=10. | Off-diagonal gives 2+2=4; only two assignments, so optimum 4. |
| W08 / PO15 | Capacity 6; items (weight,value) = (4,9), (3,6), (3,6). | Best value/weight first: item (4,9), value 9. | Check 8 subsets; two weight-3 items total weight 6, value 12, optimal. |
| W09 / PO16 | Four items in arrival order 4,4,6,6; capacity 10. | Online first-fit uses [4,4], [6], [6]: 3 bins. | Pair [4,6] twice; total weight 20 implies >=2 bins; 2 is optimal. This is plain first-fit in arrival order, not first-fit decreasing. |
| W10 / PO17 | Universe 1..6; A={1,2,3,4}, B={1,2,5}, C={3,4,6}. | Greedy picks A, then needs both B and C (3 sets). | Enumerate 8 subsets: B+C covers all six in two sets, no single set suffices. |
| W11 / PO18 | Path 0–1–2–3; order 0,3,1,2. | Greedy colors 1,1,2,3 in that order. | Alternate 1,2,1,2 along the path; 2 colors suffice and one cannot color an edge. |

## Probability and collective choice

### W12 — informative reveal (PO23)
Under a uniformly placed prize, uniform initial choice, knowledgeable host always revealing an empty unchosen position and always offering the switch, enumerate 3×3 equally likely prize/initial choices. Staying wins 3 of 9; changing wins 6 of 9. Vary clue policies only if the rules are publicly stated; a fixed known answer alone is not a replayable game.

### W13 — aggregate reversal (PO24)
Original fictional workshop success counts:

| Group | Workshop A | Workshop B |
| --- | ---: | ---: |
| Easy orders | 9/10 = 90% | 32/40 = 80% |
| Hard orders | 20/40 = 50% | 4/10 = 40% |
| Combined | 29/50 = 58% | 36/50 = 72% |

A has the higher rate in each group, but B has the higher combined rate because of differing mixes. Neither aggregation provides automatic causal superiority; players should see counts and explicitly chosen objectives.

### W14 — nontransitive pairwise strengths (PO26)
Three equally likely 3-face symbolic tokens generated by bounded search, with independent draws: A=(0,4,8), B=(2,3,7), C=(1,5,6). Count the nine outcomes for every ordered pairing: A beats B in 5/9, B beats C in 5/9, C beats A in 5/9. No ties, each cyclic matchup verified. Generate new tokens with strong contrasts and expose expected matchups rather than encourage wagering.

### W15 — voting cycle (PO27)
Three fictional characters rank ABC, BCA, CAB. For each pair, count 2 to 1 in favor of A>B, B>C, C>A. Therefore there is no Condorcet winner. If the game requires a single result, use a public alternative selection rule and do not claim it solves all fairness goals.

## Test procedure

1. Provide at least one valid original solution and an independent checker. A known solution establishes feasibility, not uniqueness or difficulty.
2. For small state spaces, enumerate all feasible options and compute optimum/best bounds. Use an exact solver only when it certifies a result; otherwise present a feasible result and bound separately.
3. Generate alternatives that change topology, arrival order, constraints, goals, or information. Reject equivalent copies of the same insight, trivial levels and unavoidable random loss. Quantify difficulty using solve attempts and player feedback, not merely state-space size.
4. Verify replay determinism when rules are deterministic; for probabilistic variants use a known seed, correct probability model and repeated-run expected outcomes. No pressure tactics, betting or real infrastructure interaction.
5. Show both the surprising result and ordinary cases where adding capacity or taking the direct route is beneficial. This prevents a predictable trick quiz.

Source IDs and educational references for each problem live in the [catalog](README.md#source-registry). Future levels must have independent designs and validation.
