# Benchmark results

[Download the results CSV](benchmark.csv) for 14 tools across 13 datasets. Each scored row reports the mean over its saved runs or scored grid entries. The CSV includes source paths and run counts where available.

NED EmbedFlow is the fraction of resolved nonempty services outside the inclusive 5–47 class range. The `NED` column contains the benchmark’s class-based score. See the [NED metric documentation](../metrics/ned/README.md).

The 11 newer FoSCI rows (status `scored`, source `local`) are the means over the saved runs of the partitions from the functional traces of [FoSCI PR #3](https://github.com/EmbedFlow-MicroserviceDecomposition/sota-benchmarking/pull/3): five runs per dataset, one for apache-roller. They are rescored with the CHD, IFN and ICP_minus formulas of the metric-analysis corpus ([#8](https://github.com/EmbedFlow-MicroserviceDecomposition/sota-benchmarking/pull/8)); only the CHD of apache-roller and jforum changed. They replace the rounded means published with that PR and add NED EmbedFlow and `ICP_minus`. `ICP_minus` is the share of distinct (caller, callee) call pairs that cross services, ignoring call frequency and dropping self-calls (`score_unweighted` in `icp_score.json`, see the [ICP metric documentation](../metrics/icp/README.md)). It reproduces the archived `ICP_minus` of CARGO on acme-air, bear-board and jpetstore. Five scores from older FoSCI traces are labeled separately.

The RLDec Bear Board result is provisional. Four scored outputs were recovered and the current sweep lists zero successful runs.
