# Network Transfer — From Traffic to Other Worlds

[Optimization & Paradox Lab](README.md) · [Traffic Paradox](../../small_games/traffic_paradox/README.md) · [Worked examples](worked_examples.md)

![Original concept comparison across six domains](../../assets/optimization_network_domains.svg)

## Shared abstraction

Represent nodes, directed or undirected edges, resource units, arrivals, destinations, capacities, travel time/processing duration, queue states, and controls. It is a design vocabulary, not a mandatory universal software engine. Distinguish **central control** (player assigns flow) from **autonomous agents** (they choose under local rules), because classical max flow with an added edge cannot reduce its feasible maximum if it can ignore that edge, whereas a selfish-routing equilibrium may worsen in a Braess-type model. The paradox is conditional on the model and is not universal across trains, computers, utilities or other domains.

| Environment | Distinct rule beyond theme | First candidate / interaction | Progression |
| --- | --- | --- | --- |
| Road | Individually chosen routes; cost rises with assigned volume. | Shortcut Trap; tap optional edges. | New origins, capacity, demand shifts. |
| Toy rail | Exclusive occupied track section, wait or alternate route; no realistic operation. | Passing Point; tap departure sequence. | More agents, limited holding spaces, varied goals. |
| Fictional networking | Messages share capacity, visible delivery deadlines/queues and local route choices. No real networks, exploitation or protocol replication. | Color Junction; drag routing rules. | Different destinations, queue balance, aggregate fairness. |
| Air/port | Shared abstract arrival slots and constrained dock availability, not real operations. | Slot Garden; drag arrivals on a simple time strip. | Alternating demand, transfer commitments. |
| Logistics | Capacity, several destinations and deadlines; bundled goals may compete. | Cloud Couriers; assign parcel tokens. | Multiple depots, limited resources. |
| Fluid/water-like toy | Conservation, storage and capacity, no physical safety or real utility model. | Reservoir Relay; tap gates to deliver tagged droplets. | Split flows, two reservoirs, capacity changes. |
| Electricity-like fiction | In/out supply and limited shared paths as abstract colored signals; not power-grid engineering. | Glow Routes; rearrange limited paths. | Demand and backup objectives; no real circuitry. |
| Space courier | Transfer windows and limited cargo/energy, fictional discrete timing. | Orbit Post; choose departure ticks. | Different windows, several destinations, voluntary detours. |
| Pedestrians or creatures | Individual destinations, shared narrow passages, no real crowd control. | Crossing Grove; choose when paths connect. | Bursts, directional preferences, alternate routes. |

Different domain rules may yield different games, but one generic network reskin is not sufficient. Keep an abstract prototype behind a theme if it improves learning; validate different feedback/constraints separately.

## Rule families

1. **Static allocation:** solve a snapshot (PO02–05), reset instantly.
2. **Autonomous equilibrium:** choose infrastructure, see agents recalculate (PO01). Avoid treating shortest route as exogenous when costs depend on flows.
3. **Time-dependent scheduling:** moving entities occupy exclusive slots (PO06–08, PO20, PO25).
4. **Information and resilience:** detect blocked paths or tolerate limited failure (PO09). Real-world network operations are outside scope.
5. **Multiobjective scoring:** completion, mean/worst waiting time, budget, fairness and robustness (PO22). Always require essential demand to finish; do not reward removing all tasks.

Static calculation and dynamic animation can be separate. Start with tiny fixed seed levels, simple illustrated tokens, controls without joystick or menus. Add variants only if a meaningful decision changes.

## Connection to prior work

The existing [Traffic Paradox](../../small_games/traffic_paradox/README.md) remains a small candidate within this family. [Source registry](README.md#source-registry) contains S01–S05 on network equilibrium and flow, S07–S09 on queues, scheduling and resource waits, and G01–G04 on existing traffic/rail games. For a technical prototype, implement only the selected abstract rules, not physical rail, utility or communication systems. No market-wide novelty claim.

## Optional real geography and mixed systems

[Unified game](unified_game.md) explores multiple network domains within one progression. [Real-data inputs](real_data.md) record candidate satellite, population, map, transit and traffic data with rights/access caveats. [Competitor scan](competitors.md) shows existing multimodal and actual-map products; real maps alone are not novel.
