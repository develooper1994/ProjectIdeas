# Reproducible Mechanics Research Harness

[Depth study](../depth_study.md) · [Combinations](../mechanic_combinations.md)

Run from this directory:

```bash
python depth_checks.py
```

Python 3 standard library; no service, external packages, assets, network or game implementation. The script prints deterministic JSON and runs regression assertions for prior A34/A07 instances and the C01/C02 witnesses first. It enumerates all input cases within explicitly bounded spaces, deduplicates square rotations/reflections for A34, explores small belief states and verifies rule-level consequences. No gameplay, continuous physics, market inference, random simulation, player testing or production code. The Markdown study is the interpretation; generated results can be independently reproduced. Tested using Python 3.12.

Expected high-level results: A34 4,576 screened symmetry-deduplicated target instances; A32 226/342 information helpful; A07 13/208 longer shortest delayed routes within bound; A03 53 feasible windows pruned by charge; C01 reveal-dependent witness; C02 4/8, 6/8 and 8/8 local-policy outcomes. Do not make threshold numbers an optimization target in isolation.
