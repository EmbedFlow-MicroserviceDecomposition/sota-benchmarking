# Non-Extreme Distribution (NED)

NED EmbedFlow measures the fraction of resolved nonempty services outside the inclusive range of 5–47 classes. Each service counts once. Lower scores indicate fewer extreme-sized services.

`ned_score.json` records this value in `score_embedflow` and the bounds in `bounds_embedflow`. The benchmark report exposes it as `NED_EmbedFlow`.

The benchmark also records the share of assigned classes in services sized 5–20 classes by default (`score`), the CHGNN relative-bounds variant (`score_relative`) and the TripleBound variant (`score_triplebound`).

## Execution

```bash
uv run metric.py --dataset-path <path_to_dataset> --output-path <path_to_tool_output>
```
