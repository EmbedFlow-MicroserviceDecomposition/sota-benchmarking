# Inter-Call Percentage (ICP)

Measures the proportion of inter-service calls over total calls across microservices.

## Formulation

$$ICP = \frac{\sum \text{Inter-service Call Weights}}{\sum \text{Total Call Weights}}$$

Lower values indicate better isolation between microservices.

`icp_score.json` also records `score_unweighted`: the same ratio with every call edge counted once, whatever its weight. The benchmark report and `results/benchmark.csv` expose it as `ICP_minus`.

## Execution

```bash
uv run metric.py --dataset-path <path_to_dataset> --output-path <path_to_tool_output>
```
