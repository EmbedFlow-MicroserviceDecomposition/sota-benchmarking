"""One figure: mean of each metric for the MS corpus vs the SOTA tools (mean of all cells), with the per-tool means as dots.
Run: uv run --with numpy --with pandas --with matplotlib scripts/plot_corpus_means.py  ->  results/corpus_comparison/fig_means.png"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from compare_corpus import HIGHER_BETTER, METRICS, OUT, load_corpus  # noqa: E402

corpus = load_corpus()
sota = pd.read_csv(OUT / "sota_long.csv")
tool_means = sota.groupby("method")[METRICS].mean()
rng = np.random.default_rng(0)
BLUE, ORANGE = "#1f77b4", "#d95f02"

fig, axes = plt.subplots(2, 3, figsize=(13, 8))
for ax, m in zip(axes.flat, METRICS):
    means = [corpus[m].mean(), sota[m].mean()]
    f = "{:.2f}" if m == "IFN" else "{:.3f}"
    ax.bar([0, 1], means, color=[BLUE, ORANGE], width=0.55)
    ax.set_xticks([0, 1], [f"MS corpus (n={corpus[m].count()})\nmean {f.format(means[0])}",
                           f"SOTA tools (n={sota[m].count()})\nmean {f.format(means[1])}"], fontweight="bold")
    ax.scatter(1 + rng.uniform(-0.15, 0.15, len(tool_means)), tool_means[m], s=22, color="black", alpha=0.6, zorder=3,
               label="per-tool mean")
    better = int(means[0] > means[1]) if HIGHER_BETTER[m] else int(means[0] < means[1])
    ax.set_title(f"{m} ({'higher' if HIGHER_BETTER[m] else 'lower'} is better)\nbetter mean: "
                 f"{'MS corpus' if better else 'SOTA tools'}")
    ax.margins(y=0.2)
axes[0, 0].legend(loc="upper left", fontsize=8)
fig.suptitle(f"Mean of each metric: MS corpus vs SOTA decomposition tools (dots = mean of each of the {len(tool_means)} tools)")
fig.tight_layout()
fig.savefig(OUT / "fig_means.png", dpi=140)
