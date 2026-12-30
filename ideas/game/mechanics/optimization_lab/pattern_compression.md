# Patterns, compression and inference

[Unified design](unified_game.md) · [Competitors](competitors.md) · [Browser prototype](prototype/README.md)

A new family: discover structure and use it, rather than merely guessing a number. Model length plus residual data (description-length intuition) and predictive validation are useful conceptual foundations. Rules and cost models must be explicit; finite observations can support multiple extrapolations. Never reject a different valid rule merely because the designer thought of another. Test against an announced rule grammar, extra evidence, or a hidden holdout; allow equal scores for equivalent valid models.

![Original compression and prediction mechanics](../../assets/pattern_compression_design.svg)

| ID / mechanic | Player action | Progression / combination |
| --- | --- | --- |
| PC01 Run length | Group adjacent repeated symbols, count runs. | Mixed runs and exceptions; capacity. |
| PC02 Dictionary | Select a repeated substring and replace non-overlapping occurrences; pay dictionary overhead. | Longest vs most reusable; several limited entries later. |
| PC03 Reuse/hierarchy | Turn a repeating block into a reusable block; later allow earlier macros. | Nested patterns with acyclic expansion; count definitions. |
| PC04 Frequency coding | Assign variable token lengths under prefix-free rule. | Compare bit costs including header, or give fixed codebook when teaching. |
| PC05 Period / transition | Find repeated sequence or alternating transition, predict next steps. | Rotate, vary period, interleave independent cycles; forecast dispatch. |
| PC06 Model + exceptions | Choose compact rule plus corrections. | Balance model size and residual error; score holdout separately. |
| PC07 Missing/corrupt pattern | Reconstruct a missing cell or locate anomaly with enough evidence. | Spatial rows, schedules, signals; admit ambiguity or request evidence. |
| PC08 Reconstruction | Decode compact message back to original; trace correctness rather than speed only. | Lossless gate before a network delivery. |

PC01–PC08 are additional research directions, not all implemented. Do not introduce arbitrary encryption, coding syntax or math-heavy quizzes. Select/drag visual shapes; animate matches and expansion; use no sound requirement. Lossy compression can be a separate optional goal with explicit distortion bound, never accepted in a lossless level. Random high-entropy input may be incompressible; always provide a valid baseline/no-compression option.

## Verified toy examples

One dictionary entry @=pattern costs 1 + pattern length, each @ in body costs one unit, each raw symbol costs one. Replace occurrences left-to-right without overlap. Count the entire dictionary plus compressed body, not merely the body. ABCDABCDABCD → @@@ plus dictionary ABCD costs 3+5=8 vs 12. ABCABCABCXYZABCXYZ (18 symbols) → dictionary ABC, 4 substitutions, body 10 + dict 4 = 14; longest repeated ABCXYZ yields body 8 + dict 7 = 15. Enumeration of all single substring choices certifies minimum 14 for this toy rule. It is not a real byte count or ZIP implementation.

Under the explicitly allowed alternating increments (+2,+3), observed 1,3,6,8,11 predicts 13,16. Other unrestricted rules may fit; compare candidate rules against each observed step, not a metaphysical unique answer. In a generated chapter require disambiguation if two allowed rules fit; include a holdout or query.

Sources: [Princeton data compression lecture](https://www.cs.princeton.edu/courses/archive/spring16/cos226/lectures/L01_55DataCompression-2x2.pdf#page=16) · [Cambridge 125 Problems in Text Algorithms, chapter 6](https://www.cambridge.org/core/books/abs/125-problems-in-text-algorithms/text-compression/5118E44DB8028527E42C0C13DC7AE0EA) · [Minimum description length overview](https://www.modelselection.org/mdl/). Compression and inference precedents are indexed in [competitors](competitors.md) (Code.org, CS Unplugged, Zendo, LightBot, Sequences). Do not copy their levels, rule cards, worksheets, visuals or interfaces. 
