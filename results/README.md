# Benchmark results

[Download the results CSV](benchmark.csv) for 14 tools across 13 datasets. Each scored row reports the mean over its saved runs or scored grid entries. The CSV includes source paths and run counts where available.

NED EmbedFlow is the fraction of resolved nonempty services outside the inclusive 5–47 class range. The `NED` column contains the benchmark’s class-based score. See the [NED metric documentation](../metrics/ned/README.md).

CHD, IFN, and `ICP_minus` use the scoring rules in [PR #8](https://github.com/EmbedFlow-MicroserviceDecomposition/sota-benchmarking/pull/8). The benchmark refresh covers 792 saved runs and grid entries across 133 rows, including the five older FoSCI results. The 11 newer FoSCI rows were rescored separately from the saved functional-trace runs. [FoSCI refresh in PR #9](https://github.com/EmbedFlow-MicroserviceDecomposition/sota-benchmarking/pull/9)

`ICP_minus` is the share of distinct directed call pairs that cross service boundaries, excluding self-calls and ignoring call frequency. See the [ICP metric documentation](../metrics/icp/README.md).

The RLDec Bear Board result is provisional. Four scored outputs were recovered and the current sweep lists zero successful runs.
