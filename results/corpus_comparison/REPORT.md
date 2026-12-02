# Microservice corpus vs SOTA decomposition tools

SM, ICP-, NED, CHM, CHD and IFN of the **86 multi-service corpus systems** (`inputs/corpus_summary.csv`, copied from the metric-analysis repo's `benchmarks/metric_results/claude_code/summary.csv`) compared with the SOTA results in `results/benchmark.csv` (PR #6, #7 and the metric-formula refresh PR #10).

Reproduce: `python scripts/compare_corpus.py`, then `python scripts/plot_corpus_means.py` for `fig_means.png`. All tables and the figure are in this directory.

## What is being compared

| | MS corpus | SOTA tools |
| :--- | :--- | :--- |
| What was scored | The real microservice split of each system, read from the `claude-code` extraction | A tool's decomposition of a monolith into K services |
| Units | 86 systems (those with two or more services) | 132 tool x dataset cells: 12 tools on 13 monoliths (see below) |
| NED | `NED_EmbedFlow`: share of services outside 5-47 classes, lower is better | same definition and bounds |
| ICP- | share of distinct call edges that cross services (unweighted) | `ICP_minus`, the same unweighted definition (PR #7) |
| Directions | CHD, CHM, SM higher is better. NED, IFN, ICP- lower is better | same |

Tools: AE-K, CARGO, CHGNN, Code2Vec, CoGCN, FoSCI, HyDec, MAGNET, MicroMiner, Mono2Micro, Triplet-Guided CHGNN, VAE-C, plus MonoEmbed (2 cells, shown but not ranked). Each cell is the mean over its saved runs.

RLDec is not part of this comparison. Other cells left out: missing, failed, 5 older-traces FoSCI, and **3 degenerate cells** (`excluded_trivial_cells.csv`: one each for Code2Vec, CoGCN and MAGNET). Each has ICP- = 0, IFN = 0 and CHM = CHD = 1, which is the score of a single-service partition, not a decomposition. Leaving them in would make those tools look perfect.

## Headline: corpus against all SOTA cells

Cliff's delta is signed so that a positive value means the corpus is **better** than SOTA. The p-value is a two-sided Mann-Whitney test.

| Metric | Corpus median (IQR) | SOTA median (IQR) | Delta (corpus better) | Effect | p |
| :--- | :--- | :--- | ---: | :--- | ---: |
| ICP- (lower) | 0.026 (0.001-0.080) | 0.541 (0.297-0.688) | **+0.80** | **large** | <0.001 |
| IFN (lower) | 1.29 (0.30-2.75) | 1.59 (0.85-3.13) | +0.16 | small | 0.051 |
| NED (lower) | 0.50 (0.20-0.92) | 0.63 (0.40-0.80) | +0.12 | negligible | 0.15 |
| CHD (higher) | 0.526 (0.30-0.70) | 0.551 (0.34-0.75) | -0.07 | negligible | 0.36 |
| CHM (higher) | 0.581 (0.34-0.68) | 0.702 (0.49-0.82) | -0.32 | small (borderline medium) | <0.001 |
| SM (higher) | 0.058 (0.019-0.090) | 0.076 (0.030-0.117) | -0.17 | small | 0.038 |

![mean comparison](fig_means.png)

## Size-matched check

SOTA datasets run from 24 to 534 classes. Restricting both sides to **120 classes or fewer** (34 corpus systems, 110 SOTA cells) removes the size effect:

| Metric | Corpus median | SOTA median | Delta (corpus better) | Effect | p |
| :--- | ---: | ---: | ---: | :--- | ---: |
| ICP- | 0.067 | 0.513 | +0.59 | large | <0.001 |
| IFN | 0.90 | 1.38 | +0.33 | small (borderline medium) | 0.004 |
| NED | 0.42 | 0.63 | +0.25 | small | 0.028 |
| CHM | 0.606 | 0.721 | -0.29 | small | 0.012 |
| CHD | 0.647 | 0.623 | +0.01 | negligible | 0.95 |
| SM | 0.078 | 0.078 | -0.04 | negligible | 0.75 |

At matched size the corpus is clearly better on ICP-, IFN and NED, equal on SM and CHD, and behind only on CHM. The SM gap in the headline table was a size effect.

## Per tool (median over datasets)

| System | Cells | SM | ICP- | NED | CHM | CHD | IFN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **MS corpus** | 86 | 0.058 | **0.026** | 0.500 | 0.581 | 0.526 | 1.29 |
| CoGCN | 11 | 0.092 | 0.145 | 0.700 | 0.786 | 0.712 | 1.27 |
| MicroMiner | 12 | 0.085 | 0.246 | 0.546 | 0.805 | 0.714 | 1.32 |
| CARGO | 11 | 0.064 | 0.280 | 0.549 | 0.756 | 0.678 | 1.20 |
| CHGNN | 11 | **0.151** | 0.411 | 0.325 | 0.480 | 0.335 | 2.17 |
| MonoEmbed | 2 | 0.014 | 0.478 | 0.633 | 0.891 | 0.601 | 1.49 |
| Triplet-Guided CHGNN | 12 | 0.039 | 0.570 | 0.500 | 0.530 | 0.327 | 3.27 |
| AE-K | 11 | 0.117 | 0.574 | 0.429 | 0.486 | 0.340 | 2.94 |
| FoSCI | 11 | 0.113 | 0.657 | 0.767 | 0.690 | 0.490 | 1.38 |
| VAE-C | 11 | 0.110 | 0.662 | **0.204** | 0.481 | 0.304 | 3.16 |
| HyDec | 12 | 0.071 | 0.674 | 0.941 | 0.783 | 0.729 | **0.54** |
| Mono2Micro | 12 | 0.024 | 0.702 | 0.667 | 0.641 | 0.517 | 1.35 |
| Code2Vec | 11 | 0.017 | 0.756 | 0.789 | **0.816** | **0.755** | 1.69 |
| MAGNET | 5 | -0.002 | 0.759 | 0.778 | 0.728 | 0.643 | 0.69 |

Bold marks the best value in each column (MonoEmbed's CHM of 0.891 comes from 2 cells and is not counted).

Rank of the corpus among the 13 ranked rows (12 tools with at least 5 cells, plus the corpus; 1 = best): ICP- **1**, NED 4, IFN 5, CHD 7, SM 9, CHM 9.


## Formula check: are the two sides the same metric?

Compared line by line: `src/fyp_cdq/metrics/*.py` of the metric-analysis repo (corpus) against `metrics/*/metric.py` of this repo (SOTA).

| Metric | Core formula | Differences found |
| :--- | :--- | :--- |
| SM | identical (`calculate_sm` is the same code) | none |
| CHM | identical (mean pairwise Jaccard of return types and parameter sets over published operations; 1.0 if fewer than 2 operations) | none |
| CHD | identical (`f_dom` = Jaccard of domain terms; same identifier-splitting regex) | none. The SOTA stop-word list now also drops `bool, str, any, dict, tuple, none, unit, term` (PR #10). |
| IFN | identical (distinct target classes called from other services, averaged over services) | none. The SOTA side now accepts `CALL` and `STATIC_CALL` edges (PR #10). |
| NED | identical to `NED_EmbedFlow` (share of non-empty services outside 5-47 classes, each service counted once) | none. The corpus bounds 5-47 (`ned_bounds.json`) equal the SOTA bounds, although the code default in `config.py` is 4-42. |
| ICP- | identical (share of distinct (caller, callee) call pairs that cross services, frequency ignored) | none. The SOTA side now deduplicates pairs, drops self-edges and skips unassigned endpoints (PR #10). |

Before PR #10 the two sides differed in the CHD stop words, the IFN edge types and the ICP- self-edge handling. These are now aligned in `sota-benchmarking`, and its `results/benchmark.csv` was re-scored with them, so the two sides use the same formulas. I compared the code line by line and did not re-score either side with the other's code. What cannot be made equal is the graph the metrics run on: the corpus uses the extraction, the SOTA tools use the static `dataset.json` of the monolith.

## Means

Means are more sensitive to outliers than medians. The corpus IFN has a maximum of 65 and its standard deviation (8.3) is larger than its mean, so read IFN by the median first.

| Metric | Corpus mean (sd) | SOTA mean (sd) | Better side by mean |
| :--- | :--- | :--- | :--- |
| ICP- (lower) | 0.114 (0.229) | 0.505 (0.240) | **corpus**, 4.4x lower |
| NED (lower) | 0.511 (0.363) | 0.588 (0.270) | corpus |
| IFN (lower) | 3.41 (8.30) | 4.24 (8.68) | corpus, but within one sd |
| CHD (higher) | 0.522 (0.247) | 0.549 (0.257) | SOTA, within one sd |
| SM (higher) | 0.058 (0.058) | 0.079 (0.066) | SOTA |
| CHM (higher) | 0.531 (0.247) | 0.665 (0.202) | SOTA |

SOTA here is the mean over all 132 cells; the mean of the 12 tool means is almost the same (see `corpus_vs_sota_mean.csv`).

Mean per tool, with the corpus for reference:

| System | SM | ICP- | NED | CHM | CHD | IFN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **MS corpus** | 0.058 | **0.114** | 0.511 | 0.531 | 0.522 | 3.41 |
| CoGCN | 0.127 | 0.152 | 0.670 | 0.796 | 0.719 | 2.47 |
| CARGO | 0.071 | 0.252 | 0.542 | 0.708 | 0.586 | 3.38 |
| MicroMiner | 0.097 | 0.271 | 0.554 | **0.805** | 0.730 | 1.79 |
| CHGNN | **0.142** | 0.415 | **0.270** | 0.479 | 0.341 | 4.84 |
| MonoEmbed (2 cells) | 0.014 | 0.478 | 0.633 | 0.891 | 0.601 | 1.49 |
| Triplet-Guided CHGNN | 0.065 | 0.501 | 0.450 | 0.553 | 0.389 | 8.97 |
| AE-K | 0.107 | 0.567 | 0.429 | 0.498 | 0.351 | 9.73 |
| FoSCI | 0.103 | 0.615 | 0.734 | 0.675 | 0.546 | 3.39 |
| VAE-C | 0.096 | 0.623 | 0.376 | 0.481 | 0.327 | 9.53 |
| MAGNET | 0.003 | 0.640 | 0.746 | 0.769 | 0.676 | 0.77 |
| Mono2Micro | 0.016 | 0.669 | 0.646 | 0.639 | 0.524 | 2.28 |
| HyDec | 0.075 | 0.709 | 0.934 | 0.783 | 0.703 | **0.59** |
| Code2Vec | 0.021 | 0.714 | 0.763 | 0.795 | **0.741** | 2.06 |

Rank of the corpus by mean among the 13 ranked rows (1 = best): ICP- **1**, NED 5, IFN 9, CHD 9, SM 10, CHM 10 (`corpus_rank_mean.csv`). By median the ranks were ICP- 1, NED 4, IFN 5, CHD 7, SM 9, CHM 9.

The conclusion does not change: ICP- is the only metric where the corpus is clearly best, NED is mid-table, and cohesion (CHM, CHD) and SM are behind the best tools. IFN moves from mid-table by median to lower-middle by mean because a few corpus systems have very large IFN (65), so IFN should be read by median. The per-tool means of AE-K, Triplet-Guided CHGNN and VAE-C IFN (9-10) are also pulled up by their big-monolith cells.

## Reading the results

1. **Coupling is the decisive difference.** The corpus median ICP- (0.026) is 5x lower than the best tool (CoGCN 0.145) and 21x lower than the SOTA median (0.541). The advantage holds at matched size (0.067 against 0.513). No tool comes close.
2. **Interfaces and size balance favour the corpus at matched size.** IFN is lower than 9 of 12 tools; only HyDec (0.54), MAGNET (0.69) and CARGO (1.20)/CoGCN (1.27) are in the same range. NED (0.50) is better than the SOTA median but several tools (VAE-C 0.20, CHGNN 0.33, AE-K 0.43) balance sizes better.
3. **Cohesion is where SOTA is ahead.** CHM is 0.12 higher in SOTA (0.70 against 0.58), and tools built on lexical or embedding features (MicroMiner 0.81, Code2Vec 0.82, CoGCN 0.79, HyDec 0.78) reach 0.73-0.82 on both CHM and CHD. These tools cluster on the same vocabulary these two metrics measure, so they are rewarded by construction. CHD is a tie.
4. **SM is a tie once size is matched.** CHGNN is the only tool that is clearly ahead on SM (0.151 against 0.058).
5. **A usable target for a new method:** beat the corpus on ICP- and IFN (which only the corpus achieves together) while reaching the 0.75-0.80 CHM/CHD level of the lexical tools. No SOTA tool does both: those with low ICP- (CoGCN, MicroMiner, CARGO) have good cohesion but ICP- 5-10x the corpus, and the lowest-IFN tools (HyDec, MAGNET) have ICP- above 0.67.

## Caveats

- **Different objects.** The corpus is a human-made split of full microservice systems. SOTA output is a tool's split of a monolith into a fixed K. This is a reference level, not a ranking of tools against the corpus.
- **ICP- is measured on different graphs.** Corpus ICP- counts calls found by the extraction against intra-service references from code. Monolith class dependency graphs are denser, which pushes tool ICP- up, so the 21x pooled gap overstates the true difference. The matched-size gap (about 8x) is the safer number.
- **Small SOTA sample.** 13 monoliths, one run set per tool, 2 to 12 cells per tool. Per-tool medians for MAGNET (5 cells) and MonoEmbed (2) are weak. Medians of tools on 11-12 cells are more reliable. Pairing tools and corpus on the same system is not possible because they do not share systems.
- **Dataset class counts** for size matching come from the earlier re-evaluation (`inputs/dataset_classes.csv`); `dataset.json` files are not committed in this repo. The class count of the 13th dataset (genapp) is unknown and it has no scored cells.
- **Corpus metrics are provisional** (see `benchmarks/metric_results/REPORT.md`, Limitations, in the metric-analysis repo).

## Files

| File | Content |
| :--- | :--- |
| `corpus_vs_sota.csv` | pooled comparison (table above) |
| `scale_matched.csv` | size-matched comparison |
| `per_method.csv`, `corpus_rank.csv` | per-tool medians and the corpus rank |
| `corpus_vs_sota_mean.csv`, `per_method_mean.csv`, `corpus_rank_mean.csv` | the same by mean |
| `sota_long.csv`, `per_dataset_sota.csv` | SOTA cells used, and per-dataset medians |
| `excluded_trivial_cells.csv` | the 3 degenerate single-service cells that were dropped |
| `inputs/` | `corpus_summary.csv` (corpus metric scores) and `dataset_classes.csv` |
| `fig_means.png` | corpus mean against SOTA mean for each metric |
