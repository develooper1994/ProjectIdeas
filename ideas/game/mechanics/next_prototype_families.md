# Next Prototype Families — Beyond Motion & Encounter

[Mechanics lab](README.md) · [Existing playable experiments](prototypes/README.md) · [Motion & Encounter](../small_games/action_runner/README.md)

> 2026-12-30. Move to different player-side interactions, rather than adding more skins or features to Motion & Encounter. Its concept design is complete for now; no playable implementation. The four earlier offline experiments remain separate. These five cards are candidate designs, not newly executed prototypes, nor claims of novelty. Use original assets, rules and levels.

![Original comparison of five independent mechanic prototypes](../assets/next_prototype_families.svg)

## Dedicated design cards and discussion order

| Order | Family | Independent game idea candidates | Status |
| --- | --- | --- | --- |
| 1 | [NX01 — Contact Relay](families/contact_relay/README.md) | Marble Relay, Body Hop, Relay Sprint, Relay Duel | Ready for discussion; not coded |
| 2 | [NX02 — Hold the World](families/hold_the_world/README.md) | Gravity Garden, Frozen Cargo, Polarity Arena | Ready for discussion; not coded |
| 3 | [NX03 — Pulse Swarm](families/pulse_swarm/README.md) | School Shift, Spark Garden, Cloud Shepherd, Pulse Rally | Ready for discussion; not coded |
| 4 | [NX04 — Echo Relay](families/echo_relay/README.md) | Two Keys, Echo Couriers, Shadow Rhythm | Ready for discussion; not coded |
| 5 | [NX05 — Moving Boundaries](families/moving_boundaries/README.md) | Garden Districts, Split Current, Border Duel | Ready for discussion; not coded |

Each detailed card embeds an original schematic and a linked external reference picture and includes source links, player modes, progression, success criteria and the minimal experiment. Discuss one family at a time, beginning with NX01 in this order. Keep or revise other concepts without committing to implementation.

## NX01 — Contact Relay (control transfer)

**Core:** A controllable token touches another eligible token. A deliberately timed transfer (tap while an eligible contact is highlighted; test automatic transfer separately) changes which token is controlled. The previous token keeps its motion or rests according to the simple chosen rule. You can reach different places by switching to tokens of different clearly marked movement behavior.

- **Input:** aim/flick or four direction swipes in a discrete first version, and one optional transfer tap. No free moving joystick or physics engine required for the first test.
- **Goal:** carry a visible control marker through a short chain of tokens to the exit while avoiding unwanted contacts, or complete a chain within a small movement/transfer budget.
- **Progression:** fixed tokens → moving tokens → different mobility (roll, glide, stop) → branch chains → two valid destination choices. Only add one behavior at a time. Achievement examples: fewer transfers, clean relay, alternate route, repeatable seed.
- **Modes:** 1 initially; 2 alternating passes or direct local score race later; 3+ optional pass relay only if social rules are fair. No networking required.
- **Small test:** 6×6 grid, three tokens, one barrier, two transfer opportunities, exit. Compare ordinary fixed-avatar movement vs transfer. The previous token's remaining motion is deferred until the transfer is readable.
- **Existing related research:** prior G17 Impulse Exchange and G03/A03 shared aperture. NX01 is not a new label for conservation of impulse; the distinguishing hypothesis is that *player control identity* changes on contact.
- **Critical overlap check:** [Collide-a-Ball 2](https://www.nintendo.com/us/store/products/collide-a-ball-2-switch/) uses simultaneous arrival/collisions as a goal; this establishes related collision puzzle design, not proof of the exact transfer model or a market gap. Closer examples [Ctrl Alt Ego](https://mindthunk.com/) and [The Swapper](https://store.steampowered.com/app/231160/The_Swapper/) demonstrate control/body transfer; see the dedicated card for the specific contact-trigger hypothesis. Broader search remains incomplete.

## NX02 — Hold the World (shared gravity + one anchor)

**Core:** A swipe rotates or changes a shared abstract gravity direction; all unanchored objects slide. One tap anchors one eligible object temporarily, forcing a decision about which object to leave in place while others move. The anchor stays until the next rotation resolves, then is free.

- **Goal:** get two differently marked objects into matching goal cells; optional clean/low-rotation record.
- **Progression:** one object/one direction to learn → two objects → anchor needed in selected states → irregular boards, barriers and alternate goals. No requirement to simulate real forces or use motion sensors.
- **Modes:** 1; 2 with alternating rotations/one-anchor turns as a separate cooperative experiment.
- **Small test:** 5×5 grid, two objects, three barriers, two goals; compare with no anchor. Check solvability and whether anchor timing makes a nontrivial decision, not merely moves the obvious block.
- **Precedents:** [Gravity Flip: Rotation Puzzle](https://play.google.com/store/apps/details?id=com.tutstecmobile.ninetydegreespuzzle) and [SpinShift](https://play.google.com/store/apps/details?id=com.skylitgames.spinshift) already use world rotation to guide a ball. Plain world rotation is not a gap. Selective anchoring is the specific hypothesis, not a novelty claim. Prior G03/shared actuator and S06 physics overlap.

## NX03 — Pulse Swarm (indirect group control)

**Core:** Instead of moving individual units, place a temporary attractive or repulsive field by touching a location. Nearby abstract creatures or particles change direction according to their clearly marked response. The player alternates gentle guiding pulses to keep a group together, or intentionally split groups at a fork. No individual creature management.

- **Goal:** guide enough units to marked exits, optionally preserve all, separate two types or complete in fewer pulses; not a forced timer.
- **Progression:** one group and one field → a fork → different field response → multiple groups and openings; choose different goals and layouts with a finite pulse budget.
- **Modes:** 1; 2 local alternating or simultaneous cooperative roles later, 3+ exploratory.
- **Small test:** top-down primitive 12×12 board, six dots, one barrier, two exits and 4–6 available pulses (illustrative). Compare direct swipe control to field-only control. Use predictable simplified steering and avoid random swarm losses.
- **Precedents:** [Flock](https://www.annapurna.com/interactive/flock) centers on collecting/guiding flying creatures; [FLOCK!](https://www.commonsensemedia.org/game-reviews/flock) is an existing herding puzzle; [Herd](https://play.google.com/store/apps/details?id=com.alexmeckes.herd) uses placed fences and other guiding tools. [Osmos](https://www.osmos-game.com/) is adjacent in minimalist physical interactions, but uses mass absorption/propulsion. Guiding a group is established; test a very small intuitive pulse input and split/rejoin decision rather than reproduce any of those games.

## NX04 — Echo Relay (cooperate with your previous run)

**Core:** Take a short action sequence. On the second pass, an echo replays the first sequence while you control a new token. Use temporal cooperation to open two gates at once or pass a signal between positions. Limit to one echo initially. A recorded action has deterministic effects; the echo is not an AI.

- **Goal:** reach the exit through two simultaneously activated positions, or coordinate a simple transfer within a bounded replay window.
- **Progression:** single switch/echo → two synchronized gates → a timing offset → reversible choices in layouts. Record a new sequence freely between attempts; no mandatory permanent loop grind.
- **Modes:** 1 first; 2 local human coordination as alternate rule, 3+ optional relay.
- **Small test:** 5×5 grid, two pressure pads, a gate and 6–10 discrete ticks (illustrative); one ghost replay, one reset. Compare simultaneous controls with an echo. Reject if players only repeat tedious actions.
- **Precedent:** [The Last Clockwinder developer overview](https://blog.playstation.com/2023/01/19/the-last-clockwinder-brings-clever-automation-puzzles-to-ps-vr-2/) explicitly uses recorded actions replayed by looping clones. Temporal teamwork is established. A small turn-based action trace for brief joint timing is only a potential distinct constraint; further comparison is required. Prior G06/A07 overlaps on temporal memory but differs from a second active trace.

## NX05 — Moving Boundaries (live territory)

**Core:** Create short connected boundaries by drawing on a small board. An enclosed region becomes stable only if it contains the next visible goal token and leaves a required path between other markers. An outer boundary/goal position changes only at a signposted round transition. Thus more area is not necessarily better; the remaining passage matters.

- **Goal:** close the desired regions without separating the required connected points. Optional precision scoring for smaller efficient boundaries, not only percentage captured.
- **Progression:** one fixed goal/one passage → changing goal positions → different board topology → limited turns, two players choosing rival boundaries.
- **Modes:** 1 or 2 local; 3+ cooperative topology experiment deferred.
- **Small test:** 5×5 grid, two connection markers, one region goal, three line placements. Validate connected paths and at least one solution; compare with scoring only area.
- **Precedents:** [QIX publisher description](https://www.nintendo.com/us/store/products/arcade-archives-qix-switch/) establishes area-enclosure action gameplay. Previous traditional [territory games](../traditional_games/territory_games/README.md) and G20 Moving Border are also relevant. Do not count NX05 as a new independent area-capture invention; the proposed evolution is scoring enclosure subject to a retained connection. Use turn-based tests and an original layout rather than reproduce QIX.

## Initial discussion and implementation priority

| Candidate | Primary activity | First human mode | Prototype scope | Hypothesis worth testing |
| --- | --- | --- | --- | --- |
| NX01 Contact Relay | Transfer control identity | 1 | Small | Intuitive surprise; movement decisions change when control can transfer |
| NX02 Hold the World | Manipulate common physics | 1 | Small | Holding one piece changes shared movement choices |
| NX03 Pulse Swarm | Guide a group indirectly | 1 | Small–medium | Few inputs create expressive motion and split/rejoin choices |
| NX04 Echo Relay | Coordinate across time | 1 | Small | Timing becomes a controllable second actor; high precedent overlap |
| NX05 Moving Boundaries | Enclose while preserving connectivity | 1 or 2 | Small | Scoring area competes with maintaining access; existing family evolution |

Sequential discussion order agreed as NX01, NX02, NX03, NX04, NX05. Earlier qualitative development recommendation was NX01, then NX03, then NX02; these offer distinct tactile/arcade experiences and can be explored without system-management screens. NX04 and NX05 are worth keeping as adjacent puzzle/social experiments, with explicit high precedent overlap. Priority is qualitative, not a measured ranking. Prototype only after the decision and failure conditions are clear. Preserve single/two/3+ player modes as hypotheses, not features. Use readable feedback, quick restart, optional objectives and independently varied layouts. No mandatory grind, gambling, joystick or commercial assets. Test comprehension, fairness, replay and actual enjoyment; not extrapolated novelty, retention or market demand.

## Research boundary

The links above are focused public publisher/store descriptions or a review, not hands-on tests or an exhaustive search. The purpose was to discard generic novelty claims and isolate the additional interaction to test. Further research should target only the candidates selected for detailed design. No game code, visual game assets or soundtracks were produced; the illustration is schematic.
