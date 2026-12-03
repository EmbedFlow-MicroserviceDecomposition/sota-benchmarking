# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///

"""Evaluate Composite Decomposition Quality (CDQ) for a saved partition."""

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chm.metric import calculate_chm, load_calls  # noqa: E402
from icp.metric import calculate_icp_unweighted  # noqa: E402
from ifn.metric import calculate_ifn  # noqa: E402
from ned.metric import calculate_ned_embedflow  # noqa: E402
from partition import load_dataset, load_edges, load_partition  # noqa: E402


def calculate_cdq(ifn: float, icp_minus: float, ned_embedflow: float, chm: float) -> float:
    """Apply the calibrated IFN, ICP−, NED, and CHM model from metric-analysis."""
    if ifn < 0 or not all(map(math.isfinite, (ifn, icp_minus, ned_embedflow, chm))):
        raise ValueError("CDQ requires finite metric values and nonnegative IFN")

    # Full-cohort bounded_affine coefficients from cdq_dimensionality/subsets.csv.
    return (
        0.07740361
        + 0.19737823 / (1 + math.log1p(ifn))
        + 0.14342664 * min(1, max(0, 1 - icp_minus))
        + 0.25215175 * min(1, max(0, 1 - ned_embedflow))
        + 0.26882510 * min(1, max(0, chm))
    )


def write_cdq_score(output_path, coverage, *, ifn, icp_minus, ned_embedflow, chm):
    score = calculate_cdq(ifn, icp_minus, ned_embedflow, chm)
    path = Path(output_path) / "cdq_score.json"
    with path.open("w", encoding="utf-8") as handle:
        json.dump({
            "metric": "CDQ",
            "score": score,
            "inputs": {"IFN": ifn, "ICP_minus": icp_minus, "NED_EmbedFlow": ned_embedflow, "CHM": chm},
            "coverage": coverage,
        }, handle, indent=4)
    print(f"Final CDQ Score: {score:.4f}")
    print(f"Saved metric results to {path}")
    return score


def evaluate_cdq(dataset_path, output_path):
    dataset = load_dataset(dataset_path)
    partition = load_partition(output_path, dataset)
    edges = load_edges(dataset)
    get_cluster, clusters = partition.get_cluster, partition.clusters
    return write_cdq_score(
        output_path,
        partition.coverage(),
        ifn=calculate_ifn(get_cluster, clusters, edges)[0],
        icp_minus=calculate_icp_unweighted(get_cluster, edges),
        ned_embedflow=calculate_ned_embedflow(clusters),
        chm=calculate_chm(get_cluster, clusters, load_calls(dataset))[0],
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-path", required=True, help="Path to dataset directory")
    parser.add_argument("--output-path", required=True, help="Path to tool output directory")
    args = parser.parse_args()
    evaluate_cdq(args.dataset_path, args.output_path)
