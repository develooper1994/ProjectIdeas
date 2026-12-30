# Game Research and Evidence Workflow

[Games](README.md) · [Mode filters](player_modes.md)

The aim is to discover compact, worthwhile *original* games by studying mechanisms rather than rebuilding entire commercial products. Run the following pipeline for each research pass; selection decisions are reversible.

| Stage | Required output | Gate |
| --- | --- | --- |
| Discover | Source registry and leads from different geographic, historical and commercial catalogs. | Avoid treating one website as comprehensive. |
| Normalize | Stable ID, source title, aliases, region, context, source URL, record type. | Same name may have distinct rules; same rules may have different names. |
| Verify rules | Core action, turn structure, goal, event order, equipment, observed player count, variants. | Cite a direct rules source; mark ambiguity, unknowns and cultural restrictions. |
| Classify | Primary/secondary family, skill, chance, information, interaction, suggested player modes. | Keep source player count separate from designed modes. |
| Prioritize | Digital control fit, replay depth, effort, digital enhancement, local/AI/network dependency. | Prefer few-assets, short-loop standalone candidates. No commercial score without evidence. |
| Competitor scan | Mechanic and synonym search across digital platforms (BGA, Steam, mobile stores, official pages, open-source libraries); links and precise overlap/difference, including existing prototypes. | Existing competitors are expected; novelty must be meaningful and not asserted without evidence. |
| Design | Traditional baseline from verified historical rules if appropriate, then independent evolution with new objectives, visual identity, story only if helpful. Modern commercial references are mechanic research only. | No proprietary game/assets reconstruction. Review cultural and safety context. |
| Document | English Markdown, embedded original diagrams or legally usable credited visuals, citations, links, per-mode candidate views, priority. | Validate links, IDs, counts, and avoid double-counting. |
| Validate | Small prototype only after evidence and design; usability, fun, input clarity, play modes, replay. | Stop if no compelling differentiation. |

## Evidence and visual capture (required)

- Before displaying an external image or research link in conversation, resolve the actual source page and direct image URL when available. Preserve them in the relevant English Markdown document during the same update. Embed the image in the document with a meaningful caption, link to its source, and record the visual purpose and license/status when known. Do not rely on transient chat previews or search result identifiers as the only record.
- Store original illustrations in the repository's `assets/`, embedded in the related idea document; third-party reference images normally remain remote source links unless license/permission allows local copying. Do not use reference images as production assets. When exact prior chat media cannot be recovered, label replacements accurately; record broken/blocked sources separately rather than claiming they work.
- Record every research/source link shown to the user with descriptive context. Maintain [the reference archive](references/README.md) by indexing new/changed concept and research docs. Verify relative image paths against the Git tree, distinguish a listed remote URL from a URL independently tested for availability, and do not imply that linked copyright material may be freely reused.

## Status vocabulary

Indexed → mechanic summarized → rule verified → competitor checked → original concept validated → prototype tested. Unknowns and deferred candidates remain explicit, not deleted.

## Current run

- Supplementary discovery: 43 source observations / 24 audit groups. Mixed age and adult-adjacent sources are distinguished; no change to the prior 514 occurrence total.
- Boxed games: 40 mechanic groups, source references and abstract directions. Digital catalog examples establish existing implementation activity, not absence of competition.
- Generated cross-catalog player-mode views over 103 candidate rows. Existing regional rows lack uniform player-count metadata; do not classify them by guesswork.
- Status: mechanic summarized / provisional. Rule-level reconciliation, source-by-source deduplication, competitor feature comparisons, cultural checks and playtests remain candidate-specific work. No continuously running or scheduled service is implied by this research pass.

## Mechanics-first research phase

The [mechanics lab](mechanics/README.md) now takes precedence over collecting additional game names. Use the existing source inventory to generate distinct state/action/constraint combinations, record primary and optional player modes separately, prioritize low-cost tests, then scan competitors and validate before committing to game development. The current 36-mechanic batch and six test plans are documented there.

### Evidence-based refinement

The [mechanics review](mechanics/mechanic_review.md) adds precedent evidence and rule-level checks. Prefer fewer, deeper interactions: compare close examples, define independent consequential decisions, run ablations or bounded searches, visualize actual transitions, and require human tests before game development. Preserve deferred and merged ideas for traceability.

### Level yield and combinations

Run the [bounded depth checks](mechanics/depth_study.md) before ranking by replayability. Distinguish valid generated instances, symmetry-deduplicated instances, actual diverse decisions, and human enjoyment. [Combination experiments](mechanics/mechanic_combinations.md) must isolate a consequential dependency and test adaptive information where relevant. Keep failure/negative results and reproducible code.

### From mechanics to scalable play

Read [progression and topology](mechanics/progression_and_topology.md). Treat shapes, graph edges/scoring hyperedges, objectives, rule complexity, and player count as separate configurable axes. Add a short tutorial, challenge goal, voluntary mastery and replay seed before expanding scope. [Playable experiments](mechanics/prototypes/README.md) provide the first bounded offline UI; require actual human testing before claiming fun or commercial opportunity. Integrate [economic/deception families](board_games/economy_and_bluff.md) and [science/minigame sources](mechanics/inspiration_sources.md) without cloning specific commercial games.

### Composite mechanics, competitor and browser-first gate

Default to considering one coherent game before splitting or multiplying titles. At each new mechanic or proposed combination refresh the competitor comparison, including exact and adjacent precedents, actual controls, progression and replay; update the references. Previously used mechanics are legitimate research leads, not reasons to copy or abandon them automatically. Test cheap independent web prototypes, solve/verify original levels, then perform actual player tests on fun, clarity and optional replay; separate, simplify, combine or remove rules based on evidence. Real-world inputs require source-specific provenance, permissions, offline reproducibility and clear distinction between observed and fictional data. [Systems & Patterns](mechanics/optimization_lab/unified_game.md) illustrates the process.
