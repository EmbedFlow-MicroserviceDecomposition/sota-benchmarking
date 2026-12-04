# Benchmark results

[Download the results CSV](benchmark.csv) for 14 tools across 13 datasets. Each scored row reports the mean over its saved runs or scored grid entries. The CSV includes source paths and run counts where available.

NED EmbedFlow is the fraction of resolved nonempty services outside the inclusive 5–47 class range. The `NED` column contains the benchmark’s class-based score. See the [NED metric documentation](../metrics/ned/README.md).

CHD, IFN, and `ICP_minus` use the scoring rules in [PR #8](https://github.com/EmbedFlow-MicroserviceDecomposition/sota-benchmarking/pull/8). The benchmark refresh covers 792 saved runs and grid entries across 133 rows, including the five older FoSCI results. The 11 newer FoSCI rows were rescored separately from the saved functional-trace runs. [FoSCI refresh in PR #9](https://github.com/EmbedFlow-MicroserviceDecomposition/sota-benchmarking/pull/9)

`ICP_minus` is the share of distinct directed call pairs that cross service boundaries, excluding self-calls and ignoring call frequency. See the [ICP metric documentation](../metrics/icp/README.md).

The RLDec Bear Board result is provisional. Four scored outputs were recovered and the current sweep lists zero successful runs.

The saved MonoEmbed Pharmacy and Spring Blog rows were scored against MonoEmbed's prepared snapshots. The current [MonoEmbed benchmark workflow](../tools/monoembed/README.md) scores partitions against the common dataset. The published rows and their derived CDQ scores are historical pending rescoring of the original partitions.

## Four-metric CDQ

[Download the CDQ scores](cdq.csv). Each row applies the calibrated IFN, ICP−, NED EmbedFlow, and CHM formula to the corresponding metric means in `benchmark.csv`. It uses the fitted intercept and coefficients from metric-analysis. [Model rationale](https://github.com/EmbedFlow-MicroserviceDecomposition/metric-analysis/blob/81275e8918fd5193f0d327f5947ccaf6ad05a61c/benchmarks/cdq_dimensionality/REPORT.md#formulas-to-use) · [Fitted coefficients](https://github.com/EmbedFlow-MicroserviceDecomposition/metric-analysis/blob/81275e8918fd5193f0d327f5947ccaf6ad05a61c/benchmarks/cdq_dimensionality/subsets.csv)

The CSV preserves benchmark statuses and leaves CDQ blank if any required metric is missing. It includes the five older FoSCI results, the provisional RLDec Bear Board result, and the single-service MAGNET Pharmacy result. The latter was excluded from the corpus comparison.

Regenerate from the repository root with `uv run scripts/score_cdq.py`. See the [CDQ metric documentation](../metrics/cdq/README.md) for per-run scoring.
