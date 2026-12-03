# Composite Decomposition Quality (CDQ)

CDQ combines IFN, unweighted ICP, NED EmbedFlow, and CHM. It uses the calibrated four-metric formula selected by metric-analysis, with higher scores indicating better decomposition quality. [Formula and utility transforms](https://github.com/EmbedFlow-MicroserviceDecomposition/metric-analysis/blob/81275e8918fd5193f0d327f5947ccaf6ad05a61c/benchmarks/cdq_dimensionality/REPORT.md#formulas-to-use) · [Fitted coefficients](https://github.com/EmbedFlow-MicroserviceDecomposition/metric-analysis/blob/81275e8918fd5193f0d327f5947ccaf6ad05a61c/benchmarks/cdq_dimensionality/subsets.csv)

## Execution

```bash
uv run metrics/cdq/metric.py --dataset-path <path_to_dataset> --output-path <path_to_tool_output>
```

The evaluator reads the saved partition in `output.json` and writes `cdq_score.json` with the score, its four metric inputs, and partition coverage. The unified metric runner also writes CDQ to `metrics_summary.json`. Benchmark sweeps aggregate per-run CDQ values, which can be displayed with `uv run scripts/benchmark.py report --metrics CDQ`.

The [published CDQ CSV](../../results/cdq.csv) applies the formula to each row's metric means. This can differ from averaging per-run CDQ because the IFN transform is nonlinear. Regenerate the CSV with `uv run scripts/score_cdq.py`.
