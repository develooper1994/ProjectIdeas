# Refined Mechanics — Seven Decision Experiments

[Mechanics lab](README.md) · [Precedent review](mechanic_review.md) · [Rule checks](rule_checks.md)

Axx denotes a refined rule model, preserving the source Gxx record. Each diagram is an original explanation, not a screenshot or an existing game's artwork. These are not finished games.

## A32 — Paid Certainty (G32) | 1 human player

![Paid Certainty rule illustration](../assets/mechanic_paid_certainty.svg)

**Rule and decision:** Spend from the same budget to learn route costs and to travel. Commit only when every assignment consistent with clues fits the remaining budget.

**Example:** Three routes cost 3, 5, 7 in unknown order; budget 5, reveal/comparison costs 1. Direct worst case 7. Identify minimum via at most two tests, total worst case 5.

**Next test:** Explore overlapping routes, partial clues and unequal query prices. Equal-price exact and comparison tests are equivalent here; comparison utility remains unproven.

## A34 — Reactive Extraction (G34) | 1 human player

![Reactive Extraction rule illustration](../assets/mechanic_reactive_extraction.svg)

**Rule and decision:** Remove an exposed piece (boundary or orthogonally adjacent empty cell). Dark at removal time toggles all occupied orthogonal neighbors; light does not. Removed cells stay empty. Win when five survivors match shape and colors after four removals.

**Example:** Same fixed removal set, different order gives different color patterns. Tested 16 legal orders, six outcomes, five meet target.

**Next test:** Compare against removal-only baseline. Use verified levels; avoid a third color until propagation is readable.

## A07 — Echo Gates (G07) | 1 human player

![Echo Gates rule illustration](../assets/mechanic_echo_gates.svg)

**Rule and decision:** On first departure record exit direction. After two subsequent moves, that cell becomes a gate: exit only along its recorded direction; entry unrestricted, no resets. Visit two checkpoints then exit.

**Example:** One 3×3 board: no gates 6 moves; delay-two gates 8; immediate gates 10. Timing and state change solution. The delayed variant is constructive directional memory, not collapsing floors.

**Next test:** Avoid timers in real time. Show arrows and countdowns; reject ordinary shortest-path levels.

## A03 — Shared Aperture (G03) | 1 human player

![Shared Aperture rule illustration](../assets/mechanic_shared_aperture.svg)

**Rule and decision:** One shared control for two independent lanes. Each tick narrow (N) drops neither token, medium (M) drops small, wide (W) drops both. Undropped tokens advance one gate; dropped tokens stop.

**Example:** Both start at gate 0. Small target 1, large target 2, three ticks. Exactly NMW wins among 27 schedules.

**Next test:** Add offset starts or capacity only after testing shared control against independent controls. This is discrete logic, not validated physical rail simulation.

## A10 — Constraint Handshake (G10) | 2 human players

![Constraint Handshake rule illustration](../assets/mechanic_constraint_handshake.svg)

**Rule and decision:** A sees whether same-colored pieces must be in rows or columns; B sees top-left color. Each knows there are two of each color on 2×2. A commits top-left first. B may send one color signal prior to commitment.

**Example:** Four unique boards, two possibilities per player's private clue. A cannot guarantee first piece without B's bit; one signal suffices. A's subsequent placement also reveals orientation.

**Next test:** Paper screens first; 3×3 and irreversible turns next. Signals should compete with placement opportunities. Acknowledge implicit signalling and no unenforceable no-chat assumption.

## A05 — Inherited Surface (G05) | 2 human players

![Inherited Surface rule illustration](../assets/mechanic_inherited_surface.svg)

**Rule and decision:** Adjust a discrete slide lane and shoot. Rough cells consume 2 movement units vs 1 normally. Patch stays for opponent's next shot. They may use the patch or spend a limited adjustment token to clear it.

**Example:** A near target can favor a rough patch; later targets change which inherited surface is desirable. No physical results yet.

**Next test:** Test symmetric alternating targets and two patch positions; both players should sometimes prefer inheriting to clearing. No network needed.

## A23 — Productive Dissent (G23) | 3 human players

![Productive Dissent rule illustration](../assets/mechanic_productive_dissent.svg)

**Rule and decision:** Three players choose A/B simultaneously. Unanimity yields two progress units of that symbol; 2–1 split yields one majority progress and one minority key. Shared goal only.

**Example:** AAB yields one A and one B key to unlock next objective; AAA yields two A but no B key. A different current target can favor AAA instead.

**Next test:** Test explicit public upcoming requirements first. No individual minority punishment. More than three players requires a separate tie/partition design.


## Follow-up

Read [depth study](depth_study.md) and [mechanic combinations](mechanic_combinations.md) for the bounded batch tests and updated priorities. The original cards above remain traceable.

## Historical test order

A32 → A34 → A07 → A03 (solo rule prototypes), then A10/A23 paper tests with humans and A05 simple slide model. Keep one main variable per experiment. Before investing in art, story, or networking, observe whether a person can predict consequences, explain the tradeoff, distinguish error from randomness and wants another level. No human playtest was performed in this research turn.
