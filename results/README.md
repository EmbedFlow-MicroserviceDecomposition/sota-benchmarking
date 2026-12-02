# Benchmark results

[Download the results CSV](benchmark.csv) for 14 tools across 13 datasets. Each scored row reports the mean over its saved runs or scored grid entries. The CSV includes source paths and run counts where available.

NED EmbedFlow is the fraction of resolved nonempty services outside the inclusive 5–47 class range. The `NED` column contains the benchmark’s class-based score. See the [NED metric documentation](../metrics/ned/README.md).

CHD, IFN, and `ICP_minus` were recalculated from saved partitions using the scoring rules in [PR #8](https://github.com/EmbedFlow-MicroserviceDecomposition/sota-benchmarking/pull/8). The refresh covers 792 scored runs and grid entries across 133 rows, including the five older FoSCI results.

The 11 FoSCI rows for the newer functional traces retain the metrics from [PR #7](https://github.com/EmbedFlow-MicroserviceDecomposition/sota-benchmarking/pull/7). Their saved partitions were unavailable in the source checkouts used for this refresh. The affected rows identify the scoring version in the `note` column.

The RLDec Bear Board result is provisional. Four scored outputs were recovered and the current sweep lists zero successful runs.
