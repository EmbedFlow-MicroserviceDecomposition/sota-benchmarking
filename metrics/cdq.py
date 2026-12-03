"""Score the benchmark's tool–dataset rows with the four-metric CDQ model."""

import argparse
import csv
import math
from pathlib import Path


RESULTS_DIR = Path(__file__).resolve().parents[1] / "results"
METRIC_COLUMNS = ("IFN", "ICP_minus", "NED_EmbedFlow", "CHM")
INPUT_COLUMNS = ("tool", "dataset", "status", *METRIC_COLUMNS)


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


def score_benchmark(input_path: Path, output_path: Path) -> None:
    """Write the score and its inputs for each benchmark row, preserving missing scores."""
    if input_path.resolve() == output_path.resolve():
        raise ValueError("choose an output path separate from the benchmark input")

    with input_path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = set(INPUT_COLUMNS).difference(reader.fieldnames or ())
        if missing:
            raise ValueError(f"missing benchmark columns: {', '.join(sorted(missing))}")

        scores = []
        for row in reader:
            result = {column: row[column] for column in INPUT_COLUMNS}
            inputs = [row[column] for column in METRIC_COLUMNS]
            result["CDQ"] = ""
            if all(value is not None and value.strip() for value in inputs):
                try:
                    result["CDQ"] = f"{calculate_cdq(*map(float, inputs)):.8f}"
                except ValueError as exc:
                    raise ValueError(f"{reader.line_num}: {row['tool']} / {row['dataset']}: {exc}") from exc
            scores.append(result)

    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=(*INPUT_COLUMNS, "CDQ"), lineterminator="\n")
        writer.writeheader()
        writer.writerows(scores)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=RESULTS_DIR / "benchmark.csv")
    parser.add_argument("--output", type=Path, default=RESULTS_DIR / "cdq.csv")
    args = parser.parse_args()
    score_benchmark(args.input, args.output)


if __name__ == "__main__":
    main()
