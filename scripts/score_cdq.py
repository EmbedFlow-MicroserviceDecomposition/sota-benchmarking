# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///

"""Score the benchmark's tool–dataset rows with the four-metric CDQ model."""

import argparse
import csv
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "metrics"))
from cdq.metric import calculate_cdq  # noqa: E402

RESULTS_DIR = ROOT / "results"
METRIC_COLUMNS = ("IFN", "ICP_minus", "NED_EmbedFlow", "CHM")
INPUT_COLUMNS = ("tool", "dataset", "status", *METRIC_COLUMNS)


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
