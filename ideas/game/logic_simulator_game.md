# Mobile Logic Simulator Game

> Brainstorming draft — 2026-12-27. No implementation commitment or finalized technical choices.

## Concept

A mobile-first circuit-building game and interactive electronics laboratory. The central activity is designing, testing, debugging, and composing circuits, rather than business management or an imposed storyline. Android and potentially iOS; original gameplay, levels, and visual design.

## Player experience

- Guided missions introduce digital logic gradually; optional achievements and optimization goals (size, delay, component count).
- A free sandbox is a first-class mode, not merely a reward for completing missions.
- Players can choose inputs, observe signals, pause, step, and experiment freely.
- Hierarchical circuits: expose named input/output ports on a circuit and turn it into a reusable black-box component, inspired by general schematic/block-diagram workflows. Nested composition enables increasingly complex designs.
- Personal component library and persistent projects; sharing, importing and community challenges are ideas for later evaluation.
- Potential extensions: analog components, mixed-signal circuits, larger systems, virtual sensors or microcontrollers. These are not required by the initial concept.
- Keep the interface comfortable for touch: zoom, snap, easy wiring, selection, undo, and uncluttered ports.

## Creative direction (open questions)

How can a circuit be satisfying to build even without a mission? Animated signals, visual experiments, circuit puzzles with multiple valid solutions, and the ability to use one's inventions in larger creations may be useful. Avoid assuming a tycoon, economy, or story layer is necessary.

## Technical direction (not a decision)

The simulator and schematic editor are the foundation; missions can later be expressed as test cases against the same engine. Separate the circuit data model and simulation backend from rendering, touch interactions, progression and content.

Investigate existing simulators before deciding to build a new engine. Start with deterministic digital simulation, hierarchical subcircuits, save/load, and repeatable tests. Consider event-driven propagation, time semantics, buses, clocks, feedback and debugging. Analog and mixed-signal behavior requires additional numerical solvers and convergence considerations; assess its value and cost separately. Evaluate engine integration and mobile performance, plus all relevant licenses before adopting code.

## Initial market and technical research

- [Turing Complete](https://store.steampowered.com/app/1444480/Turing_Complete): desktop game about digital circuits and CPU architecture; no official mobile version identified in initial search. Its [developer announcements](https://steamcommunity.com/app/1444480/announcements/) describe a move from Godot to a custom engine.
- [Logic Gates Simulator](https://apps.apple.com/us/app/logic-gates-simulator/id6828790730): direct mobile competitor offering missions, sandbox and reusable chips.
- [Circuit Logic](https://play.google.com/store/apps/details?id=com.beewist.circuitlogic): mobile digital circuit puzzle game (5K+ Android installs at initial research).
- [Logic Circuit Simulator Pro](https://play.google.com/store/apps/details?id=com.duracodefactory.logiccircuitsimulatorpro): digital simulator with nested circuits and 1M+ Android installs at initial research.
- [EveryCircuit](https://everycircuit.com/): interactive analog/digital simulator, public circuit community and paid unlock; [Google Play](https://play.google.com/store/apps/details?id=com.everycircuit.free) listed 5M+ downloads.
- [Smart Logic Simulator](https://play.google.com/store/apps/details?id=com.tomaszczart.smartlogicsimulator): mobile simulator with reusable integrated circuits.
- [Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution): digital logic simulator, GPL-3.0.
- [Digital](https://github.com/hneemann/Digital): educational digital design, testing and simulation.
- [CircuitVerse](https://circuitverse.org/): open-source digital simulation, testbenches and educational workflows.
- [SimulIDE](https://simulide.com/p/): analog/digital and microcontroller simulation with subcircuits; investigate reusable architecture and AGPL licensing.

The combination of missions, sandbox and reusable components already exists in mobile products. A potential advantage must come from execution, touch usability, depth, enjoyable original challenges, or a distinctive creative experience. Download counts are indicators of interest, not verified sales or profitability.

## Next discussion

- Compare existing simulators and engine libraries; decide whether to reuse or implement a simulation core.
- Compare actual mobile player experiences and identify underserved needs.
- Explore entertaining applications of circuits without turning the project into a management game.
- Define a minimal vertical slice only when the concept is sufficiently clear.
