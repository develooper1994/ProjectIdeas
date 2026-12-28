# Engineering Simulator Game — Multi-domain interactive laboratory

> Brainstorming draft — 2026-12-27; scope expanded 2026-12-28. Formerly Mobile Logic Simulator Game.
> **Tags:** `simulator`, `engineering`, `electronics`, `mechanics`, `sandbox`.
> **Category:** [Simulator](README.md). No implementation commitment or finalized technical choices.

## Concept — revised direction (2026-12-28)

A mobile-first, interactive multi-domain engineering laboratory and sandbox game. Digital logic remains a building block, not the entire product. The user explicitly wants analog electronics, mechanics and configurable external inputs to be integrated, rather than another schematic/logic-only simulator. The central activity is designing, testing, debugging and composing working systems. Android remains an initial platform hypothesis, not a restriction on later desktop/web support.

- **Digital:** gates, clocks, buses, memory, controllers and reusable logic modules.
- **Analog:** continuous signals, sensors, amplifiers, filters, comparators, ADC/DAC, power and motor drivers; mixed-signal interfaces.
- **Mechanical:** motors, gears, shafts, springs, masses, joints, loads, friction and motion; force/torque and position/velocity feedback.
- **External inputs:** interactive knobs/switches, virtual environment signals, recorded or generated time series, device sensors where available and permissioned, and optional adapters to external data sources, devices or other simulation processes. Inputs have explicit types, units, ranges, timestamps, sample rates and missing-data handling. Live inputs can be recorded and replayed for reproducible tests. No requirement to allow arbitrary executable code or unsafe physical-device control.
- **Outputs and interactions:** displays, lights, virtual actuators, motors, plots, sounds and visual demonstrations; a mechanical system can feed its position or speed back to electronic controls.
- **Other domains to consider later:** heat, fluid systems, hydraulics, pneumatics and environmental models. These are optional, not initial implementation commitments.

Example gameplay: build a motor-driven mechanism; a sensor measures speed; an analog circuit conditions the signal, a digital controller acts on a motor driver, the mechanical load changes, and the feedback alters the control response. Players can disturb the system with load, input, or environmental changes and see the result. A working device is the reward, not simply a correct truth table. Alternative examples include a small elevator, thermostat, robot or automated greenhouse.

Different views may coexist: schematic for electronics, mechanical assembly view for moving parts, and a common signal/connection view with instruments and charts. No requirement that every domain be represented as a logic schematic. Original gameplay and visual design.

### Multi-domain execution (research direction)

Keep domain engines and their state separate behind a typed port/adapter interface. Digital discrete-event simulation, analog continuous-time solvers, and mechanical physics can have different step sizes and schedules. Investigate synchronization, conversion, feedback loops, conservation/units, numerical stability, and deterministic record/replay. Consider Modelica/FMI as references for multi-domain composition and co-simulation, not an automatic choice of runtime. Begin with a limited interactive cross-domain example before expanding the scope. Mobile performance, precision and gameplay fidelity need to be measured; engineering-grade accuracy is not assumed.

See [the expanded competitor research](logic_simulator_competitor_research.md#11-multi-domain-extension--2026-12-28) for relevant examples. Previous logic-only research remains useful for the digital subsystem, not as the current full product scope.

## Player experience

- Guided missions introduce digital logic gradually; optional achievements and optimization goals (size, delay, component count).
- A free sandbox is a first-class mode, not merely a reward for completing missions.
- Players can choose inputs, observe signals, pause, step, and experiment freely.
- Hierarchical circuits: expose named input/output ports on a circuit and turn it into a reusable black-box component, inspired by general schematic/block-diagram workflows. Nested composition enables increasingly complex designs.
- Personal component library and persistent projects; sharing, importing and community challenges are ideas for later evaluation.
- Analog, mixed-signal and mechanical interaction plus external input support are part of the revised concept; depth and initial prototype scope remain open. Virtual sensors and microcontrollers are candidates.
- Keep the interface comfortable for touch: zoom, snap, easy wiring, selection, undo, and uncluttered ports.

## Creative direction (open questions)

How can a circuit be satisfying to build even without a mission? Animated signals, visual experiments, circuit puzzles with multiple valid solutions, and the ability to use one's inventions in larger creations may be useful. Avoid assuming a tycoon, economy, or story layer is necessary.

## Technical direction (not a decision)

The simulator and schematic editor are the foundation; missions can later be expressed as test cases against the same engine. Separate the circuit data model and simulation backend from rendering, touch interactions, progression and content.

Investigate existing simulators before deciding to build a new engine. Start with deterministic digital simulation, hierarchical subcircuits, save/load, and repeatable tests. Consider event-driven propagation, time semantics, buses, clocks, feedback and debugging. Analog and mixed-signal behavior requires additional numerical solvers and convergence considerations; the revised scope also requires mechanical-domain modeling and cross-domain communication. Evaluate cost and fidelity separately before choosing the implementation scope. Evaluate engine integration and mobile performance, plus all relevant licenses before adopting code.

### Compiled subcircuits and simulation optimization

A user-created component can retain its editable schematic and also have an optimized executable representation. Compile once, reuse across instances, and invalidate when its definition or dependencies change.

- Stateless combinational blocks: optimized Boolean expressions, bit-parallel operations, or bounded lookup tables where appropriate.
- Stateful blocks: compiled behavior with independent state for each instance.
- Event-driven execution: avoid unnecessary evaluations when inputs and scheduled events do not change.
- Preserve defined timing, feedback, unknown values and other simulation semantics; compare optimized and detailed execution with repeatable tests.
- Keep the original circuit inspectable for debugging and education. Measure actual mobile performance rather than assuming compilation always wins.

### Community library and potential marketplace

Long-term direction: players may publish their own circuits and reusable components for others to discover, inspect, remix and incorporate into larger systems.

1. Start with free sharing, descriptions, tags, examples and test cases.
2. Add versions, dependencies, compatibility checks, attribution, ratings and community-created challenges if justified.
3. Consider optional paid content or a marketplace only if a healthy community forms. Assess moderation, intellectual property, platform billing, revenue sharing and the risk of pay-to-win content before committing.

The ecosystem should encourage invention and learning; essential circuit-building functionality should not depend on buying community components.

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

## Review and suggested validation sequence

- **Technical feasibility:** plausible for digital circuits; a full mixed-signal simulator is significantly more demanding. Reuse an existing backend if its architecture, license and mobile constraints fit.
- **Commercial viability:** interest in existing apps is confirmed; paid conversion, retention and willingness to pay for this specific concept remain unknown. Merely moving a desktop game to mobile is not a sufficient differentiator.
- **Core proposition:** a useful electronics tool that is satisfying to play, with a creative sandbox and a personal library of composable components.
- **Main risk:** touch-based wiring and debugging must be enjoyable rather than tedious. Avoid overbuilding the simulation engine before testing the editor and game loop together.
- **Suggested order:** investigate engines and competitors; validate a small playable digital editor with reusable blocks and a few original challenges; broaden content if promising; explore community sharing; evaluate analog and a commercial marketplace independently later.

## Next discussion

- Compare existing simulators and engine libraries; decide whether to reuse or implement a simulation core.
- Compare actual mobile player experiences and identify underserved needs.
- Explore entertaining applications of circuits without turning the project into a management game.
- Define a minimal vertical slice only when the concept is sufficiently clear.

## Visual references and inspiration

> External screenshots for design research only, not project assets or a proposed final UI. The original game's artwork, interface and levels must remain distinct.

### Digital schematic editor — DLS

[![DLS — dark circuit schematic, hierarchical components and waveform analyzer](https://img.itch.zone/aW1hZ2UvMzk3MTgvMTczNTgyNC5wbmc%3D/original/m%2FnyR5.png)](https://makingartstudios.itch.io/dls)

Source: [ DLS — Making Art Studios](https://makingartstudios.itch.io/dls). Reference: signal readability, hierarchical blocks and debugging tools.

### Processor design — Turing Complete

[![Turing Complete — CPU design sandbox](https://cdn.cloudflare.steamstatic.com/steam/apps/1444480/ss_49556255a39a45d67e360f28b853643f05e19851.jpg)](https://store.steampowered.com/app/1444480/Turing_Complete)

Source: [Turing Complete screenshots](https://steamdb.info/app/1444480/screenshots/). Reference: assembling increasingly complex digital systems.

### Interactive mobile circuit simulation — CRUMB

[![CRUMB — interactive circuit simulator on a phone](https://static.wixstatic.com/media/172a29_38c3e4f4c51e42adbd63cb490d12d477~mv2.png/v1/fill/w_979%2Ch_524%2Cal_c%2Cq_90%2Cusm_0.66_1.00_0.01%2Cenc_auto/MainScreenShot_iphone13starlight_landscape_shadowed.png)](https://www.crumbsim.com/)

Source: [CRUMB](https://www.crumbsim.com/). Reference: mobile interaction and visual feedback; 3D is not a requirement.

### Live signal feedback — EveryCircuit

[![EveryCircuit — mobile schematic and animated signal visualization](https://is1-ssl.mzstatic.com/image/thumb/Purple123/v4/de/6b/48/de6b4830-89db-1296-c5a5-7455a0ecca37/pr_source.png/576x768bb.png)](https://everycircuit.com/)

Source: [EveryCircuit](https://everycircuit.com/). Reference: immediate visual feedback and waveforms on small screens.

## Further research — 2026-12-28

See [Logic Simulator competitor and technical research](logic_simulator_competitor_research.md) for mobile/desktop/browser competitors, visual references, educational tools, open-source engine candidates, compiled simulation, community and marketplace analysis, and prototype validation criteria. Some previously proposed differentiators already exist, and no implementation decision has been made.
