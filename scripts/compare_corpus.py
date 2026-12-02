"""Compare the microservice-corpus metrics (SM, ICP-, NED, CHM, CHD, IFN) with SOTA decomposition tools.

Inputs
  results/corpus_comparison/inputs/corpus_summary.csv   corpus systems (metric-analysis repo, claude-code extraction)
  results/benchmark.csv                                 SOTA benchmark results (this repo)
  results/corpus_comparison/inputs/dataset_classes.csv  class counts of the SOTA datasets (size matching)

Outputs (results/corpus_comparison/): sota_long.csv, per_method.csv, corpus_vs_sota.csv, corpus_rank.csv,
scale_matched.csv, per_dataset_sota.csv, fig_*.png.  REPORT.md is written from these tables.

Run: uv run python scripts/compare_corpus.py
"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "corpus_comparison"
INPUTS = OUT / "inputs"

METRICS = ["SM", "ICP-", "NED", "CHM", "CHD", "IFN"]
HIGHER_BETTER = {"SM": True, "ICP-": False, "NED": False, "CHM": True, "CHD": True, "IFN": False}
RENAME = {"icp-": "ICP-", "ned": "NED", "sm": "SM", "chm": "CHM", "chd": "CHD", "ifn": "IFN"}
CORPUS = "MS corpus"


def load_corpus() -> pd.DataFrame:
    df = pd.read_csv(INPUTS / "corpus_summary.csv")
    df = df[df["manifest_services"] >= 2].copy()  # single-service systems have IFN = ICP- = 0 by construction
    df = df.rename(columns=RENAME)
    return df[["system_id", "name", "language", "manifest_services", "classes"] + METRICS]


def load_sota() -> pd.DataFrame:
    """Scored cells of sota-benchmarking/results/benchmark.csv ."""
    d = pd.read_csv(ROOT / "results" / "benchmark.csv")
    d = d[d["status"].isin(["scored", "provisional"]) & (d["tool"] != "rldec")].copy()  # RLDec is out of scope
    d = d.drop(columns=["NED"]).rename(columns={"tool": "method", "ICP_minus": "ICP-", "NED_EmbedFlow": "NED"})  # NED = share of services outside 5-47 classes
    d = d.merge(pd.read_csv(INPUTS / "dataset_classes.csv"), on="dataset", how="left")
    d = d[["method", "dataset", "status", "classes"] + METRICS]
    # a partition with a single service scores ICP- = IFN = 0 and CHM = CHD = 1 by convention: not a decomposition
    trivial = (d["ICP-"] == 0) & (d["IFN"] == 0)
    d[trivial].to_csv(OUT / "excluded_trivial_cells.csv", index=False)
    return d[~trivial].reset_index(drop=True)


def cliffs_delta(a, b) -> float:
    a, b = np.asarray(a), np.asarray(b)
    gt = (a[:, None] > b[None, :]).sum()
    lt = (a[:, None] < b[None, :]).sum()
    return float((gt - lt) / (len(a) * len(b)))


def mwu_p(a, b) -> float:
    """Two-sided Mann-Whitney U p-value, normal approximation with tie correction."""
    a, b = np.asarray(a), np.asarray(b)
    n1, n2 = len(a), len(b)
    allv = np.concatenate([a, b])
    ranks = pd.Series(allv).rank().to_numpy()
    u1 = ranks[:n1].sum() - n1 * (n1 + 1) / 2
    n = n1 + n2
    _, counts = np.unique(allv, return_counts=True)
    tie = (counts**3 - counts).sum() / (n * (n - 1))
    sd = math.sqrt(n1 * n2 / 12 * ((n + 1) - tie))
    if sd == 0:
        return 1.0
    return math.erfc(abs((u1 - n1 * n2 / 2) / sd) / math.sqrt(2))


def label(delta: float) -> str:
    m = abs(delta)
    return "negligible" if m < 0.147 else "small" if m < 0.33 else "medium" if m < 0.474 else "large"


def compare(cdf: pd.DataFrame, sdf: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for m in METRICS:
        a, b = cdf[m].dropna().to_numpy(), sdf[m].dropna().to_numpy()
        d = cliffs_delta(a, b)
        better = d if HIGHER_BETTER[m] else -d  # > 0: the corpus is better than SOTA on this metric
        rows.append({"metric": m, "direction": "higher" if HIGHER_BETTER[m] else "lower",
                     "corpus_n": len(a), "corpus_median": np.median(a), "corpus_q1": np.percentile(a, 25),
                     "corpus_q3": np.percentile(a, 75), "sota_n": len(b), "sota_median": np.median(b),
                     "sota_q1": np.percentile(b, 25), "sota_q3": np.percentile(b, 75),
                     "cliffs_delta_corpus_better": better, "effect": label(better), "mwu_p": mwu_p(a, b)})
    return pd.DataFrame(rows).round(4)


def main() -> None:
    corpus, sota = load_corpus(), load_sota()
    sota.to_csv(OUT / "sota_long.csv", index=False)

    compare(corpus, sota).to_csv(OUT / "corpus_vs_sota.csv", index=False)

    pm = sota.groupby("method")[METRICS].median()
    pm.loc[CORPUS] = corpus[METRICS].median()
    pm.round(4).to_csv(OUT / "per_method.csv")

    n_cells = sota.groupby("method").size()
    ranked = pm.loc[[x for x in pm.index if x == CORPUS or n_cells[x] >= 5]]  # tools with fewer than 5 cells are not ranked
    # means (and the corpus mean against each tool's mean)
    mm = sota.groupby("method")[METRICS].mean()
    mm.loc[CORPUS] = corpus[METRICS].mean()
    mm.round(4).to_csv(OUT / "per_method_mean.csv")
    pooled = pd.DataFrame({"corpus_mean": corpus[METRICS].mean(), "corpus_std": corpus[METRICS].std(),
                           "sota_mean": sota[METRICS].mean(), "sota_std": sota[METRICS].std(),
                           "sota_mean_of_tool_means": sota.groupby("method")[METRICS].mean().loc[ranked.index.drop(CORPUS)].mean()})
    pooled["corpus_better"] = [(pooled.loc[m, "corpus_mean"] > pooled.loc[m, "sota_mean"]) == HIGHER_BETTER[m] for m in METRICS]
    pooled.round(4).to_csv(OUT / "corpus_vs_sota_mean.csv")
    cm = mm.loc[mm.index.isin(ranked.index)]
    rk_mean = {m: int(cm[m].rank(ascending=not HIGHER_BETTER[m])[CORPUS]) for m in METRICS}
    pd.Series(rk_mean, name="rank_of_n_by_mean").to_csv(OUT / "corpus_rank_mean.csv")
    print(pooled.round(3).to_string()); print(mm.round(3).to_string()); print(rk_mean)
    rk = {m: int(ranked[m].rank(ascending=not HIGHER_BETTER[m])[CORPUS]) for m in METRICS}
    print("ranked rows:", len(ranked))
    pd.Series(rk, name="rank_of_n_by_median").to_csv(OUT / "corpus_rank.csv")

    # size-matched: corpus systems with <=120 classes vs SOTA datasets with <=120 classes ()
    cs = corpus[corpus["classes"].between(1, 120)]
    ss = sota[sota["classes"].between(1, 120)]
    compare(cs, ss).to_csv(OUT / "scale_matched.csv", index=False)

    sota.groupby("dataset")[METRICS].median().round(4).to_csv(OUT / "per_dataset_sota.csv")

    pd.set_option("display.width", 250)
    print(compare(corpus, sota).to_string(index=False))
    print(pm.round(3).to_string())
    print(pd.Series(rk))
    print(compare(cs, ss).to_string(index=False))
    print(len(corpus), len(cs), len(sota), len(ss))


if __name__ == "__main__":
    main()
