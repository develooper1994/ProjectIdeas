# Systems & Patterns — browser mechanics prototype

[Unified game hypothesis](../unified_game.md) · [Pattern and compression](../pattern_compression.md) · [Competitors](../competitors.md)

Open [play.html](play.html) in any modern browser from a local copy; no dependencies, network, account, sound or external media. Turkish interface for testing; English documentation. All levels are independently authored simple toy states, not actual traffic or infrastructure simulation. A mobile-first control experiment only; not a polished game or release. Desktop and touch controls use the same selections. Local storage saves completion if supported; all levels are selectable for testing.

| Level | Active mechanics | Designed test | Enumerated candidate configurations / winning |
| --- | --- | --- | ---: |
| 1 | Dictionary compression | Select repeated substring and count definition overhead. | 39 / 1 |
| 2 | Dictionary compression | Longest repeated pattern is not always best. | 124 / 1 |
| 3 | Explicit sequence rule | Choose an alternating transition and forecast next two. | 16 / 1 |
| 4 | Route + exclusive resource timing | Bridge vs detour with deadlines; order is immaterial when only one uses bridge. | 8 / 2 |
| 5 | Packing + delivery deadline | Assign each of three parcels to two vehicles. | 8 / 1 |
| 6 | Compression + capacity + timing | Fit the whole representation on the fast link. | 62 / 1 |
| 7 | Forecast + compression + delivery | Predict under known rule family, compress, choose link. | 546 / 3 |

Validation on 2026-12-30: `node test.cjs` passed all seven finite enumeration checks (803 candidate configurations, ten successful configurations, not ten distinct solutions; equivalent priority choices possible). Lossless round trips verified for dictionary cases. `node ui-test.cjs` passed seven interaction sequences in a minimal simulated DOM and three deliberate failures. This is not a real browser/touch layout test. A Playwright real-browser test (`node browser-test.cjs`, optional Playwright/Chromium installation) is included, but could not execute in current environment because Chromium binary was missing. No human playtest, real-device verification, real-data integration or claim of fun. 

Next: get human feedback on control clarity, challenge, voluntary replay; compare separate vs combined levels using ablations; add nontrivial topology and actual animated flow after validating these minimal panels. Record failed ideas instead of forcing combinations. Keep browser development as the cheap initial gate before native mobile. 
