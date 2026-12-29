# Motion & Encounter — Winter Sports Variant

[Family design](README.md) · [World and settings](world_and_settings.md) · [Experience flow](experience_flow.md)

> 2026-12-30. Additional environment and candidate game direction, parked within the existing Motion & Encounter family; no extra development commitment or playable prototype.

## Core feel

A skier, snowboarder or original winter-themed rider automatically descends through a fictional stylized snowy world. Maintain a rolling route-relative grid, four simple swipes where valid, and optionally one gesture for a clearly indicated jump or trick. The scenery and route turn, descend, rise slightly over bumps, narrow and open. Do not add a joystick, manual ski simulation or complex trick inputs.

![Original schematic of a changing snowy route](../../assets/winter_slope_grid.svg)

| Segment / environmental change | Game-specific decision / feeling |
| --- | --- |
| Broad downhill slope | Flow, speed sensation and optional gate routes |
| Forest and narrow passage | Readable avoidance, choices among openings |
| Slalom gates | Optional timing and clean-line challenge |
| Snow bumps / marked ramps | Optional authored jump or trick timing (abstract game only) |
| Open ridge or valley view | Sense of height, scenery transition and recovery |
| Other moving fictional riders | Overtake, bypass or short friendly arcade race encounter |
| Snow texture / gentle visual weather | Different feel; introduce actual glide variation only if controls remain predictable |

Same family settings: five difficulty levels, independent recovery toggle, finite speed cap in every playable mode. Slope can communicate acceleration and momentum, but actual speed never exceeds the tested cap. Use lighter encounter density and optional speed easing after a challenging passage. Internal acceleration sweeps are optional developer tests, not a play mode. Avoidance and route choice are sufficient; **no shooting required**. Start with low-detail shapes, clear snow/obstacle contrast, and optionally original calm/intense music layers. All movement is fictional arcade design, not real-world winter sports advice.

## Candidate games

- **Snowtrail:** swipe-only scenic downhill route through changing snowy areas, precision gates, clean passage goals; single player.
- **Ridge Relay:** short seeded downhill challenges, route choice and time/clean-run scoring; local alternating or asynchronous two-player challenge later.
- **Powder Flight:** optional scripted airborne moments and route choices, returning to the same local target grid on landing; only test after basic skiing avoidance works.

## Reference research

| Reference | Overlap |
| --- | --- |
| [Alto's Adventure — publisher](https://noodlecake.com/games/altos-adventure/) | Endless snowboarding, varied mountain settings and changing conditions. Strong precedent; a downhill runner is not a new market by itself. |
| [Grand Mountain Adventure — developer app listing](https://play.google.com/store/apps/details?id=com.toppluva.grandmountain) | Open-world skiing and snowboarding, slalom, downhill challenges, scenic casual play. Different freedom/control model. |

[![Grand Mountain Adventure reference cover](https://assets.nintendo.com/image/upload/q_auto/f_auto/store/software/switch/70010000048796/a5d71503b8bf84fae74b6bcc22a6bc6aa01ec5da245f89cb3e78fc0c712beda4)](https://www.nintendo.com/en-ca/store/products/grand-mountain-adventure-ski-and-snowboard-wonderlands-switch/)

Official storefront picture is externally linked solely for research; local diagram is original. No copied level, presentation, character, music or game art. Focused public descriptions only; not a hands-on test or proof of novelty.

## Visual reference gallery

The externally hosted images below match the visual subjects shown during the design discussion. The original chat's automatically selected image URLs were not available to recover, so these are newly resolved, traceable references, not verified pixel-identical copies. They remain third-party research references, not game assets or a license grant. They are linked rather than copied into the repository; a remote host may change or block display. Original local diagrams remain available offline.

### Minimal low-poly downhill skiing

[![Minimal low-poly downhill skiing](https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/3238120/ss_6ecb2f8769048e800d508bb4125744c6eb066cbe.1920x1080.jpg?t=1729608771)](https://store.steampowered.com/app/3238120/Lonely_Mountains_Snow_Riders_Demo/)

Source: [Lonely Mountains: Snow Riders publisher storefront](https://store.steampowered.com/app/3238120/Lonely_Mountains_Snow_Riders_Demo/) · [Direct image](https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/3238120/ss_6ecb2f8769048e800d508bb4125744c6eb066cbe.1920x1080.jpg?t=1729608771). Studied only as an existing visual and movement precedent.

### Narrow snowy forest trail

[![Narrow snowy forest trail](https://www.laviesauvage-rando.com/images/2025/01/08/ski-de-fond-min.webp)](https://www.laviesauvage-rando.com/fr/actualites/173-ceillac-randonnee)

Source: [La Vie Sauvage](https://www.laviesauvage-rando.com/fr/actualites/173-ceillac-randonnee) · [Direct image](https://www.laviesauvage-rando.com/images/2025/01/08/ski-de-fond-min.webp). Reference for spatial compression, snowy trees and path clarity.

### Wide alpine mountain panorama

[![Wide alpine mountain panorama](https://verbier4vallees.ch/V4V-Website/Ski-sectors/4Vallees/4VALLEES_01.jpg)](https://verbier4vallees.ch/en/online-shop/tickets/4-vallees-sector_ticket_159527)

Source: [Verbier 4 Vallées](https://verbier4vallees.ch/en/online-shop/tickets/4-vallees-sector_ticket_159527) · [Direct image](https://verbier4vallees.ch/V4V-Website/Ski-sectors/4Vallees/4VALLEES_01.jpg). Reference for open terrain, horizon and change of scale.

### Airborne freestyle skier

[![Airborne freestyle skier](https://static.wixstatic.com/media/4aae31_50861c02af7046e991409736721891fc~mv2.jpg/v1/fill/w_6720%2Ch_4480%2Cal_c%2Cq_90/RKP_K2_Max_Durtschi2017-10.jpg)](https://www.reyacommunications.com/press-releases-alyeska-resort/new-mountain-experiences-and-events-at-alyeska-resort-in-alaska-for-the-25-26-ski-season)

Source: [REYA Communications / Alyeska Resort](https://www.reyacommunications.com/press-releases-alyeska-resort/new-mountain-experiences-and-events-at-alyeska-resort-in-alaska-for-the-25-26-ski-season) · [Direct image](https://static.wixstatic.com/media/4aae31_50861c02af7046e991409736721891fc~mv2.jpg/v1/fill/w_6720%2Ch_4480%2Cal_c%2Cq_90/RKP_K2_Max_Durtschi2017-10.jpg). Reference for height sensation and airborne motion only; not sporting instruction.

## Prototype note

Use the original generic Motion & Encounter prototype first. If later specializing, test a simple downhill route with slope transitions, a tree corridor and a broad open vista; same swipes throughout. No additional game engine or final ski-control parameters. Keep this candidate alongside forest, air, water, ground and space environments.
