# IdeaSpace — Product Discovery and Opportunity Mapping

> Category: Research / Product Discovery. Concept archive; no implementation commitment.

## Purpose

Help people discover new product and project opportunities by mapping existing products, features, problems, and user needs into semantic and structured feature spaces. The goal is to complement existing research tools, not replace them.

## Core approach

- **Product mapping:** represent products using text embeddings and explicit attributes.
- **Problem mapping:** independently represent user complaints, unmet needs and constraints.
- **Gap detection:** identify candidate regions with unmet demand or missing combinations of capabilities.
- **Cross-domain discovery:** transfer useful mechanisms from one domain to another through feature combinations and analogical reasoning.
- **Competitor discovery:** retrieve related and substitute products for each candidate.
- **Opportunity assessment:** evaluate evidence of demand, differentiation, technical feasibility, implementation and maintenance cost.

Potential inputs include public product descriptions, repositories, issue trackers, reviews, research papers and patent metadata, subject to source permissions. Open-source tooling and existing data sources should be preferred when practical.

## Minimal experiment

1. Select a narrow domain and collect a small, representative set of products and reported problems.
2. Encode descriptions with an existing embedding model and extract key features into a simple structured dataset.
3. Explore nearest neighbors, clusters, missing feature combinations and problem-to-solution coverage.
4. Visualize with an existing dimensionality-reduction and plotting library.
5. Investigate the most promising candidates with ordinary competitor research and document evidence for and against each.

A notebook or small script is sufficient initially. No custom database, general-purpose platform, new model, or autonomous agent is required.

## Caveats

Empty regions in embedding space do not necessarily indicate opportunities: they may reflect missing data, impossible combinations, sparse demand, or projection artifacts. Validate candidates in the original feature space and with independent evidence. Similarity is not a proxy for demand, and novelty is not a proxy for commercial value. Keep estimates and evidence separate.

## Research before implementation

Investigate semantic product mapping, market gap discovery, computational creativity, technology opportunity discovery, patent landscaping and automated ideation. Reuse existing solutions wherever they meet the need.

## Scope

Applicable to software, physical products, games, services and business models, but independent of any particular game project. Start as a research method for evaluating other ProjectIdeas entries. Expand only if experiments demonstrate meaningful improvements over manual research.

## Prior art

See [IdeaSpace research notes](idea_space_research.md). The fundamental vector-space product-landscape approach has direct academic precedents; any differentiation must be validated.

## Conceptual visualization

![Qualitative IdeaSpace cluster map](assets/idea_space_map.svg)

![Feature matrix used for a manual idea-space screening experiment](assets/tool_feature_matrix.svg)

These maps are qualitative sketches, not measured embeddings.

```mermaid
flowchart TD
    A[Existing products and user problems] --> B[Semantic space]
    A --> C[Structured feature space]
    B --> D[Candidate gaps]
    C --> D
    D --> E[Competitor and demand evidence]
    E --> F[Feasibility and opportunity screening]
```
