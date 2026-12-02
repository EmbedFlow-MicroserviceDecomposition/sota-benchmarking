# Microservice corpus vs SOTA decomposition tools

SM, ICP-, NED, CHM, CHD and IFN of the **86 multi-service corpus systems** (`inputs/corpus_summary.csv`, copied from the metric-analysis repo's `benchmarks/metric_results/claude_code/summary.csv`) compared with the SOTA results in `results/benchmark.csv` (PR #6, #7 and the metric-formula refresh PR #10).

Run these commands from the repository root to regenerate the CSVs and figure.

```bash
uv run --with numpy --with pandas scripts/compare_corpus.py
uv run --with numpy --with pandas --with matplotlib scripts/plot_corpus_means.py
```

## What is being compared

| | MS corpus | SOTA tools |
| :--- | :--- | :--- |
| What was scored | The real microservice split of each system, read from the `claude-code` extraction | A tool's decomposition of a monolith into K services |
| Units | 86 systems with at least two manifest services | 134 tool–dataset cells from 13 tools on 12 monoliths |
| NED | `NED_EmbedFlow`: share of services outside 5-47 classes, lower is better | same definition and bounds |
| ICP- | share of distinct call edges that cross services (unweighted) | `ICP_minus`, the same unweighted definition (PR #8) |
| Directions | CHD, CHM, SM higher is better. NED, IFN, ICP- lower is better | same |

Tools: AE-K, CARGO, CHGNN, Code2Vec, CoGCN, FoSCI, HyDec, MAGNET, MicroMiner, Mono2Micro, Triplet-Guided CHGNN, VAE-C, plus MonoEmbed (2 cells, shown but not ranked). Each cell is the mean over its saved runs.

The comparison omits RLDec, missing and failed results, five older-trace FoSCI results, and MAGNET on Pharmacy. The saved MAGNET partition has one resolved service. Code2Vec on Bear Board and CoGCN on Spring PetClinic have multiple resolved services despite both ICP- and IFN being zero. Their results remain in the comparison. The saved service counts for these three cells are recorded in [service_counts.csv](inputs/service_counts.csv).

## Pooled comparison

Cliff’s delta is descriptive. Positive values favor the corpus. SOTA cells reuse the same monoliths across tools and share methods across datasets, so the cells are dependent.

| Metric | Corpus median (IQR) | SOTA median (IQR) | Delta (corpus better) | Effect |
| :--- | :---: | :---: | :---: | :---: |
| ICP- (lower) | 0.026 (0.001–0.080) | 0.534 (0.291–0.687) | +0.778 | large |
| IFN (lower) | 1.29 (0.30–2.75) | 1.57 (0.78–3.07) | +0.142 | negligible |
| NED (lower) | 0.500 (0.200–0.917) | 0.633 (0.405–0.800) | +0.121 | negligible |
| CHD (higher) | 0.526 (0.301–0.700) | 0.583 (0.342–0.758) | -0.086 | negligible |
| CHM (higher) | 0.581 (0.345–0.684) | 0.708 (0.490–0.825) | -0.334 | medium |
| SM (higher) | 0.058 (0.019–0.090) | 0.074 (0.030–0.116) | -0.161 | small |

![Mean comparison](fig_means.png)

## Size-restricted check

Restricting both samples to systems with **120 classes or fewer** leaves 34 corpus systems and 112 SOTA cells. The cutoff tests sensitivity to the largest systems. The two samples can still differ in size and other characteristics.

| Metric | Corpus median | SOTA median | Delta (corpus better) | Effect |
| :--- | :---: | :---: | :---: | :---: |
| ICP- | 0.067 | 0.506 | +0.561 | large |
| IFN | 0.90 | 1.38 | +0.310 | small |
| NED | 0.417 | 0.629 | +0.253 | small |
| CHD | 0.647 | 0.633 | -0.009 | negligible |
| CHM | 0.606 | 0.727 | -0.296 | small |
| SM | 0.078 | 0.077 | -0.028 | negligible |

## Per tool (median over datasets)

| System | Cells | SM | ICP- | NED | CHM | CHD | IFN |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **MS corpus** | 86 | 0.058 | 0.026 | 0.500 | 0.581 | 0.526 | 1.29 |
| CoGCN | 12 | 0.089 | 0.097 | 0.717 | 0.824 | 0.753 | 1.23 |
| MicroMiner | 12 | 0.085 | 0.246 | 0.546 | 0.805 | 0.714 | 1.32 |
| CARGO | 11 | 0.064 | 0.280 | 0.549 | 0.756 | 0.678 | 1.20 |
| CHGNN | 11 | 0.151 | 0.411 | 0.325 | 0.480 | 0.335 | 2.17 |
| MonoEmbed | 2 | 0.014 | 0.478 | 0.633 | 0.891 | 0.601 | 1.49 |
| Triplet-Guided CHGNN | 12 | 0.039 | 0.570 | 0.500 | 0.530 | 0.327 | 3.27 |
| AE-K | 11 | 0.117 | 0.574 | 0.429 | 0.486 | 0.340 | 2.94 |
| FoSCI | 11 | 0.113 | 0.657 | 0.767 | 0.690 | 0.490 | 1.38 |
| VAE-C | 11 | 0.110 | 0.662 | 0.204 | 0.481 | 0.304 | 3.16 |
| HyDec | 12 | 0.071 | 0.674 | 0.941 | 0.783 | 0.729 | 0.54 |
| Mono2Micro | 12 | 0.024 | 0.702 | 0.667 | 0.641 | 0.517 | 1.35 |
| Code2Vec | 12 | 0.015 | 0.723 | 0.795 | 0.818 | 0.768 | 1.68 |
| MAGNET | 5 | -0.002 | 0.759 | 0.778 | 0.728 | 0.643 | 0.69 |

Rank of the corpus among 12 tools with at least five cells and the corpus itself (1 = best). ICP- **1**, NED 4, IFN 5, CHD 7, SM 9, CHM 9. MonoEmbed is shown in the table with two cells.

## Formula check: are the two sides the same metric?

Compared line by line: `src/fyp_cdq/metrics/*.py` of the metric-analysis repo (corpus) against `metrics/*/metric.py` of this repo (SOTA).

| Metric | Core formula | Differences found |
| :--- | :--- | :--- |
| SM | identical (`calculate_sm` is the same code) | none |
| CHM | identical (mean pairwise Jaccard of return types and parameter sets over published operations; 1.0 if fewer than 2 operations) | none |
| CHD | identical (`f_dom` = Jaccard of domain terms; same identifier-splitting regex) | none. The SOTA stop-word list now also drops `bool, str, any, dict, tuple, none, unit, term` (PR #8). |
| IFN | identical (distinct target classes called from other services, averaged over services) | none. The SOTA side now accepts `CALL` and `STATIC_CALL` edges (PR #8). |
| NED | identical to `NED_EmbedFlow` (share of non-empty services outside 5-47 classes, each service counted once) | none. The corpus bounds 5-47 (`ned_bounds.json`) equal the SOTA bounds, although the code default in `config.py` is 4-42. |
| ICP- | identical (share of distinct (caller, callee) call pairs that cross services, frequency ignored) | none. The SOTA side now deduplicates pairs, drops self-edges and skips unassigned endpoints (PR #8). |

Before PR #8 the two sides differed in the CHD stop words, the IFN edge types and the ICP- self-edge handling. The benchmark results were refreshed with the updated formulas in PRs #9 and #10. I compared the code line by line and did not re-score either side with the other's code. What cannot be made equal is the graph the metrics run on: the corpus uses the extraction, the SOTA tools use the static `dataset.json` of the monolith.

## Means

SOTA means pool the 134 cells. The CSV also reports an equal-weighted mean over the 12 ranked tools. The corpus IFN reaches 65, making its median more representative of a typical system.

| Metric | Corpus mean (SD) | SOTA mean (SD) | Better side by mean |
| :--- | :---: | :---: | :---: |
| ICP- | 0.114 (0.229) | 0.497 (0.246) | Corpus |
| IFN | 3.41 (8.30) | 4.18 (8.63) | Corpus |
| NED | 0.511 (0.363) | 0.591 (0.270) | Corpus |
| CHD | 0.522 (0.247) | 0.556 (0.261) | SOTA |
| CHM | 0.531 (0.247) | 0.670 (0.205) | SOTA |
| SM | 0.058 (0.058) | 0.078 (0.066) | SOTA |

### Mean per tool

| System | Cells | SM | ICP- | NED | CHM | CHD | IFN |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **MS corpus** | 86 | 0.058 | 0.114 | 0.511 | 0.531 | 0.522 | 3.41 |
| CoGCN | 12 | 0.122 | 0.140 | 0.675 | 0.813 | 0.743 | 2.26 |
| CARGO | 11 | 0.071 | 0.252 | 0.542 | 0.708 | 0.586 | 3.38 |
| MicroMiner | 12 | 0.097 | 0.271 | 0.554 | 0.805 | 0.730 | 1.79 |
| CHGNN | 11 | 0.142 | 0.415 | 0.270 | 0.479 | 0.341 | 4.84 |
| MonoEmbed | 2 | 0.014 | 0.478 | 0.633 | 0.891 | 0.601 | 1.49 |
| Triplet-Guided CHGNN | 12 | 0.065 | 0.501 | 0.450 | 0.553 | 0.389 | 8.97 |
| AE-K | 11 | 0.107 | 0.567 | 0.429 | 0.498 | 0.351 | 9.73 |
| FoSCI | 11 | 0.103 | 0.615 | 0.734 | 0.675 | 0.546 | 3.39 |
| VAE-C | 11 | 0.096 | 0.623 | 0.376 | 0.481 | 0.327 | 9.53 |
| MAGNET | 5 | 0.003 | 0.640 | 0.746 | 0.769 | 0.676 | 0.77 |
| Code2Vec | 12 | 0.020 | 0.655 | 0.772 | 0.812 | 0.763 | 1.89 |
| Mono2Micro | 12 | 0.016 | 0.669 | 0.646 | 0.639 | 0.524 | 2.28 |
| HyDec | 12 | 0.075 | 0.709 | 0.934 | 0.783 | 0.703 | 0.59 |

Rank of the corpus by mean among the 13 ranked rows (1 = best). ICP- **1**, NED 5, IFN 9, CHD 9, SM 10, CHM 10.

## Reading the results

1. **ICP- shows the largest difference.** The corpus median is 0.026 versus 0.534 for the pooled SOTA cells. The gap persists under the size cutoff (0.067 versus 0.506).
2. **IFN and NED favor the corpus in the size-restricted sample.** Their pooled effect sizes are negligible. Under the size cutoff both are small.
3. **CHM favors SOTA.** Its pooled delta is medium, and it becomes small under the size cutoff. CHD has negligible effects in both comparisons.
4. **SM has a small pooled effect favoring SOTA.** The effect is negligible in the size-restricted sample.

## Caveats

- **Different objects.** The corpus is a human-made split of full microservice systems. SOTA output is a tool's split of a monolith into a fixed K. This is a reference level, not a ranking of tools against the corpus.
- **ICP- is measured on different graphs.** Corpus ICP- counts calls found by the extraction against intra-service references from code. The two graph construction methods can contribute to the observed gap. A restriction on class count does not account for that difference.
- **Small SOTA sample.** 12 scored monoliths, one run set per tool, 2 to 12 cells per tool. Per-tool medians for MAGNET (5 cells) and MonoEmbed (2) are weak. Medians of tools on 11-12 cells are more reliable. Pairing tools and corpus on the same system is not possible because they do not share systems.
- **Dataset class counts** for the size restriction come from the earlier re-evaluation (`inputs/dataset_classes.csv`); `dataset.json` files are not committed in this repo. The class count of the 13th dataset (genapp) is unknown and it has no scored cells.
- **Corpus metrics are provisional** (see `benchmarks/metric_results/REPORT.md`, Limitations, in the metric-analysis repo).

## Files

| File | Content |
| :--- | :--- |
| `corpus_vs_sota.csv` | pooled comparison (table above) |
| `scale_matched.csv` | size-restricted comparison |
| `per_method.csv`, `corpus_rank.csv` | per-tool medians and the corpus rank |
| `corpus_vs_sota_mean.csv`, `per_method_mean.csv`, `corpus_rank_mean.csv` | the same by mean |
| `sota_long.csv`, `per_dataset_sota.csv` | SOTA cells used, and per-dataset medians |
| `excluded_trivial_cells.csv` | the verified single-service cell excluded from the comparison |
| `inputs/` | `corpus_summary.csv`, `dataset_classes.csv`, and `service_counts.csv` |
| `fig_means.png` | corpus mean against SOTA mean for each metric |
