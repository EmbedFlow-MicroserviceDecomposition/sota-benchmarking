import csv
import subprocess
import sys
from math import expm1
from pathlib import Path

import pytest

from cdq.metric import calculate_cdq

BENCHMARK_SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "score_cdq.py"


def test_calibrated_model_uses_log_ifn_and_the_fitted_baseline():
    assert calculate_cdq(ifn=expm1(1), icp_minus=0.4, ned_embedflow=0.5, chm=0.6) == pytest.approx(
        0.549519644, abs=1e-10
    )


def test_benchmark_uses_embedflow_ned_and_unweighted_icp_and_keeps_missing_scores_blank(tmp_path):
    source = tmp_path / "benchmark.csv"
    source.write_text(
        "tool,dataset,status,IFN,ICP,ICP_minus,NED,NED_EmbedFlow,CHM\n"
        "tool,java,scored,0,1,0,1,0,1\n"
        "tool,cobol,n/a,,,,,,\n"
    )
    output = tmp_path / "cdq.csv"
    subprocess.run([sys.executable, str(BENCHMARK_SCRIPT), "--input", str(source), "--output", str(output)],
                   check=True)

    with output.open(newline="") as handle:
        scores = list(csv.DictReader(handle))
    assert [row["status"] for row in scores] == ["scored", "n/a"]
    assert [row["CDQ"] for row in scores] == ["0.93918533", ""]
