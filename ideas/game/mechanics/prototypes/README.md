# Playable Mechanics Lab — Offline Prototype Pack

[Mechanics lab](../README.md) · [Progression](../progression_and_topology.md) · [Economic/bluff research](../../board_games/economy_and_bluff.md)

![Four independent prototype interactions](../../assets/playable_mechanics_overview.svg)

**[Open or download play.html](play.html).** Save the standalone HTML file and open it in a normal browser; scripts and styles are embedded, no server, dependency, account, music, third-party visuals, tracking or network is required. Interface is Turkish for the current user; documentation and code conventions are English. Choose any mode or level at any time.

| Prototype | Supported players | Goal / challenge | Progression / replay |
| --- | --- | --- | --- |
| Reactive Extraction (A34/C01) | 1 | Match remaining shape and color after removals. Dark removals toggle neighbors. | 7 topology/size configurations, masked challenge, different seeded targets, hints optional, unique goal and no-hint counts |
| Paid Certainty (A32) | 1 | Commit to a route guaranteed to fit budget after buying information. | 7 level configurations, 3/4 routes, distinct worlds and query costs, new seed |
| Claim Market (B47–B51) | 2, pass-and-play | Decide whether to claim truthfully or bluff; inspect selectively; highest point total in eight rounds. | Finite audits, changing demand, alternating roles, revealed history, rematch with new seed |
| Graph Line Relay | 2, same device | Place/move stones along explicit edges, score a three-piece line once; highest points at end. | 5 board topologies, variable node/line count, 20 movement-turn cap |

![Actual generated node/edge configurations](../../assets/graph_progression.svg)

For the graph duel the rule is an independent variant (no capture, one-time line scores), not a faithful reproduction of an existing commercial game or every traditional version. Other historical/classic implementations remain future research. A match has no elimination, no betting or real money. Claim Market is an in-game bluff, not a lie detector. Hidden views use local handoff screens, not cryptographic secrecy against someone inspecting source or memory; players should agree not to peek. Solo masked puzzle includes a paid optional inspection; its count of successful orders is masked until the outcome to avoid leaking private state.

## Build and verification

```bash
python build.py
node test.cjs
node ui-smoke.cjs
```

- The single HTML is generated from `src/shell.html`, `src/engine.js` and `src/ui.js`. No package manager or dependency required for generation or normal play. Core logic is separate from view code.
- Executed deterministic core tests: 210 generated extraction instances (7 stages × 30 seeds); 210 route instances with optimal adaptive policy tested in all possible worlds; four masked instances; five graph connectivity/scoring configurations; 16 claim payoff combinations. All passed.
- Executed DOM-adapter event/state smoke test covering extraction clear, masked reveal, paid route clear, complete eight-round bluff match, graph selection/scoring/movement/end, and progress persistence. Passed. This adapter does **not** render CSS or verify accessibility tree.
- A real Chromium browser smoke attempt could not launch in the execution environment (browser executable missing). `browser-smoke.cjs` documents the optional Playwright check; it requires Playwright and installed Chromium or `CHROMIUM_PATH`. Actual browser rendering, responsive layout, input ergonomics, accessibility and human tests remain unverified. Diagrams are rule illustrations, not captured screenshots.

## Goals, success, replay checks

Solo achievement counters count distinct stage/seed combinations rather than repeated wins of one identical level. Three differently shaped boards form an optional mastery milestone. A no-hint count refers to the successful attempt, not every previous attempt. Browser local storage is best effort and may reset/change by origin; no login is required. Match history is temporary (not a permanent player profile).

Before any product build, conduct a human session: time to understand rule, failed states, voluntary fresh seed or rematch, perceived fairness, input clarity, challenge curve and satisfaction. The theoretical search and working interaction logic do not prove these games are fun. Add difficulty only after learning is demonstrated; avoid compelled unlocks or rewards. 3+ games remain researched, not yet implemented.

## Future candidates

Further controlled tests: paid extraction with varying query need, shared aperture with optional charge, three-player productive dissent, and a compact economic ownership/lease game. Do not build everything at once or clone Monopoly, Hepsi Benim, or any published video-game minigame.
