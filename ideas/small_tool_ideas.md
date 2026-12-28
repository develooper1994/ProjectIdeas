# Small Software Tool Idea Catalog

> Brainstorming archive — 2026-12-28. Separate from game projects and [IdeaSpace](idea_space.md). No implementation commitment.

## Build and engineering

- **BuildDiff:** semantic comparison of compilation flags, macros, include paths, source membership, toolchain and link inputs across configurations.
- **DependencyWhy:** provenance of a dependency, compiler flag or macro; explain the chain that introduced it.
- **BuildBlame:** history of when and where effective build settings changed; related to BuildDiff and DependencyWhy, but time-oriented.
- **DeviceReplay:** record and replay a selected embedded interface or service response for repeatable offline testing.

## Data and integration

- **DataTimeMachine:** snapshot externally published data and reveal retrospective revisions and observation-time differences.
- **SourceConsensus:** compare aligned data from independent providers, distinguishing disagreements, units and freshness.
- **APITranslator:** mapping dictionary between semantically equivalent operations or fields of different APIs; start with a narrow domain.

## Developer and agent workflows

- **CLITwin:** a fixture-based test double for a CLI, reproducing recorded safe responses and exit statuses without contacting the real service.
- **EnvironmentCheckpoint:** capture and compare a bounded development environment; prefer existing tools over a new implementation.
- **DecisionDrift:** detect divergence between recorded architecture decisions and implementation; start with explicitly testable constraints.
- **ArchitectureTest:** executable architectural constraints; overlapping with DecisionDrift.
- **ArchitectureEvolution:** visualize changes in module/dependency relationships over time.

## Previously screened combinations

- ELF runtime compatibility checking: existing libcheck, binport and rldd.
- Semantic configuration diff: existing cfgdrift; consider integration into ConfigForge rather than a duplicate.
- AI model comparison: existing Forma, DiffONNX and nn.
- Environment diff: existing envdiff.
- CLI output regression testing: existing reg-rs.
- CLI record and replay: existing cli-mock; narrow CLITwin accordingly.

## Related work

See [tool research notes](small_tool_research.md) for sources and preliminary differentiation hypotheses. Prefer reuse, integration, small contributions and existing libraries. None of the working titles establish novelty or availability.

## Original feature-space screening visualization

![Qualitative tool feature matrix](assets/tool_feature_matrix.svg)

The cells are subjective screening hypotheses, not market research measurements.
