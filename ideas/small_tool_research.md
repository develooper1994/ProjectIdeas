# Small Software Tools — Preliminary Research

> 2026-12-28. Companion to [the catalog](small_tool_ideas.md). Public source screening; not an exhaustive review or implementation commitment.

| Concept | Existing work | Recommendation |
| --- | --- | --- |
| BuildDiff | [XNNPACK comparison script](https://chromium.googlesource.com/external/github.com/google/XNNPACK/%2B/c02573bb5d1c3381d777c5b141c6cd28e316d87f%5E%21/) compares compilation databases across build configurations. | Reuse first. A narrowly scoped utility for link and compile configuration parity across legacy/modern toolchains may be useful. |
| DependencyWhy / BuildBlame | [CMake File API](https://cmake.org/cmake/help/latest/manual/cmake-file-api.7.html) exposes build dependencies and available creation backtraces; [target_link_libraries](https://cmake.org/cmake/help/latest/command/target_link_libraries.html) documents transitive usage requirements. | Explore a small reporting layer over existing metadata. Build dependencies are not identical to link dependencies; historical provenance requires stored snapshots. |
| DeviceReplay | [rocket-hils-replay](https://github.com/kywls405/rocket-hils-replay) demonstrates embedded sensor replay. | Reuse a specific interface fixture approach. Do not create a universal hardware emulator. |
| DataTimeMachine | [ALFRED](https://alfred.stlouisfed.org/help) provides economic-data vintages; [dataloupe](https://github.com/aurelio-nakamura/dataloupe) compares data files by key. | Consider only sources missing vintage histories; store observation time and publication time separately. Start with one public dataset. |
| SourceConsensus | [DataComPy](https://pypi.org/project/datacompy/) compares tables with configurable precision. | Potential small domain-specific alignment adapter; avoid duplicating diff engines. |
| APITranslator | [API schema mapping skill](https://github.com/dungnotnull/api-schema-mapping-integration-agent-skill) already aligns API contracts and generates field mappings. | Prefer reuse; constrain any prototype to one domain and explicit semantic mappings. |
| CLITwin | [cli-mock](https://pypi.org/project/cli-mock/) records and replays command responses and exit codes; [reg-rs](https://github.com/sw-cli-tools/reg-rs) captures command baselines. | Archive generic replay; consider a narrow fixture export format only if there is demonstrated demand. |
| EnvironmentCheckpoint | [envdiff](https://github.com/GBerghoff/envdiff) snapshots and compares environments; [Varn](https://github.com/flawme/varn) checkpoints local filesystem state. | Prefer existing tools. Snapshotting and restoration are distinct; avoid broad state restoration. |
| DecisionDrift / ArchitectureTest | [ArchUnit](https://www.archunit.net/) provides executable architectural constraints. | Reuse existing rules engines. A small mapping from explicit decision records to test evidence may be worth investigating; no automatic interpretation guarantee. |
| ArchitectureEvolution | [Code Maat](https://github.com/adamtornhill/code-maat) mines version-control history for evolution and relationships. | Explore existing graph/historical tools before building. |

## Earlier exclusions

[libcheck](https://github.com/DawnMagnet/libcheck), [binport](https://github.com/Juanbanpar/binport) and [rldd](https://github.com/zatrazz/rldd) cover parts of binary compatibility and dependency inspection. [cfgdrift](https://github.com/vlad-ds/cfgdrift) addresses semantic configuration drift. [Forma](https://github.com/Hussain004/Forma), [DiffONNX](https://pypi.org/project/diffonnx/) and [nn](https://github.com/NetKit-Labs/nn) cover model inspection/comparison. Consider using or contributing to them rather than duplicating generic functionality.

## Practical priority

For personal engineering utility, test DependencyWhy/BuildDiff against one actual legacy CMake cross-compilation failure. For InvestmentOS, investigate one non-vintage data source and one provider mismatch using existing tools. No broader platform warranted at this stage.

Public descriptions were reviewed; repository code, license compatibility, project activity, and real-world behavior have not been comprehensively audited. Differentiation hypotheses remain unvalidated.

## Visual screening matrix

![Qualitative tool feature matrix](assets/tool_feature_matrix.svg)

### Preliminary discussion scores

| Idea | Utility | MVP ease | Originality |
| --- | ---: | ---: | ---: |
| DependencyWhy | 5 | 5 | 3 |
| DataTimeMachine | 4 | 5 | 3 |
| BuildDiff | 5 | 5 | 2 |
| DecisionDrift | 4 | 3 | 4 |
| DeviceReplay | 5 | 3 | 3 |
| SourceConsensus | 4 | 3 | 3 |

Informal estimates (1–5), not measured data.
