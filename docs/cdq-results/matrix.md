# CDQ by tool and dataset

127 scored cells and 1 provisional result use the inclusive 5–47 NED bounds. The table also shows 11 FoSCI proxy estimates from PR #3 for reference.

| Dataset | ae-k | cargo | chgnn | code2vec | cogcn | fosci | hydec | magnet | microminer | mono2micro | monoembed | rldec | Triplet CHGNN | vae-c |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| acme-air | 0.5181 | 0.5652 | 0.5795 | 0.4608 | 0.6086 | 0.6022† | 0.4497 | 0.4798 | 0.6101 | 0.6873 | — | 0.7033 | 0.4555 | 0.5597 |
| apache-roller | 0.2671 | 0.4546 | 0.4002 | 0.4362 | 0.6317 | 0.3203† | 0.4395 | — | 0.5197 | 0.4394 | — | 0.7023 | 0.2619 | 0.2283 |
| autocare | 0.6737 | 0.6402 | 0.5593 | 0.5659 | 0.7274 | 0.6931† | 0.5443 | — | 0.6954 | 0.6086 | — | 0.7033 | 0.6775 | 0.5759 |
| bear-board | 0.5585 | 0.6924 | 0.6986 | 0.7337 | 0.7322 | 0.6398† | 0.5853 | — | 0.7606 | 0.4944 | — | 0.9524‡ | 0.7370 | 0.7487 |
| daytrader | 0.5548 | 0.5914 | 0.5341 | 0.4937 | 0.6814 | 0.4230† | 0.4590 | 0.4693 | 0.5982 | 0.3270 | — | Failed | 0.3811 | 0.5243 |
| genapp | N/A | N/A | N/A | N/A | N/A | N/A | N/A | — | N/A | — | — | N/A | — | N/A |
| javafx-pos | N/A | 0.5349 | N/A | 0.3958 | 0.6143 | N/A | 0.3988 | — | 0.5498 | 0.3267 | — | Failed | 0.4944 | N/A |
| jforum | 0.2985 | 0.4132 | 0.3684 | 0.4369 | 0.4688 | 0.2638† | 0.3660 | — | 0.5129 | 0.3820 | — | Failed | 0.3538 | 0.2511 |
| jpetstore | 0.4533 | 0.5701 | 0.5808 | 0.4464 | 0.4682 | 0.4407† | 0.4136 | 0.4523 | 0.6276 | 0.4533 | — | Failed | 0.4865 | 0.3540 |
| pharmacy | 0.4722 | 0.5821 | 0.6176 | 0.4813 | 0.6036 | 0.6002† | 0.5522 | 0.9529 | 0.6292 | 0.5011 | 0.5962 | Failed | 0.5853 | 0.5561 |
| plants | 0.4354 | 0.7512 | 0.4720 | 0.5004 | 0.5844 | 0.3313† | 0.4495 | — | 0.6437 | 0.3991 | — | Failed | 0.4627 | 0.4363 |
| spring-blog | 0.4840 | 0.6053 | 0.5046 | 0.4665 | 0.6984 | 0.5160† | 0.5214 | 0.4448 | 0.6021 | 0.4561 | 0.5048 | Failed | 0.5246 | 0.5802 |
| Spring PetClinic | 0.4850 | N/A | 0.6641 | 0.6025 | 0.7718 | 0.4341† | 0.4723 | 0.7247 | 0.7029 | 0.5091 | — | Failed | 0.4791 | 0.3635 |

† The FoSCI proxy estimates predate the 5–47 update and use the rounded, newer-trace means from PR #3. Weighted ICP substitutes for ICP⁻. The fraction of classes in services of 5–20 classes substitutes for the NED utility. The CSV also contains five FoSCI scores recalculated with the 5–47 bounds from the older scripted traces. [FoSCI PR #3](https://github.com/EmbedFlow-MicroserviceDecomposition/sota-benchmarking/pull/3)

‡ Four RLDec Bear Board output files survive. The current sweep summary records zero successful runs for this cell. The remaining RLDec cells marked Failed report a dependency resolution failure.

N/A denotes a recorded applicability gap. A dash denotes missing scored output.

## Calculation and sources

- Each cell applies the [CDQ formula](../cdq.md) to the arithmetic mean of each input metric across saved scored units. The CSV also gives the mean of individual-unit CDQs where available. CARGO grid entries count as individual scored units.
- ICP⁻ counts distinct directed cross-service static class-call pairs divided by all resolved distinct directed static class-call pairs, omitting class self-calls. NED counts the fraction of resolved nonempty services with fewer than 5 or more than 47 classes. The other four inputs use the benchmark metric implementations. See the [NED metric documentation](../../metrics/ned/README.md).
- MAGNET and Mono2Micro use local partitions and current local dataset snapshots. Triplet-Guided CHGNN uses the archived fyp-gpu partitions rescored on its canonical benchmark dataset snapshots. Their archived scores may differ because the dataset snapshots or metric implementations changed.
- AE-K, CARGO, CHGNN, CoGCN and VAE-C use the fyp-gpu benchmark sweep. Code2Vec, HyDec, MicroMiner and RLDec use the sita-gpu sweep. MonoEmbed uses the converged Pharmacy and Spring Blog run_02 partitions on fyp-gpu. The Spring Blog prepared dataset matches the training metadata hash. The current Pharmacy prepared dataset reproduces the saved weighted ICP and has a different hash from the training metadata.
- The CSV includes each partition-based cell’s score at the previous 4–42 bounds and its change. The input file records per-run service sizes so future NED bounds can be applied locally. [Scores and source paths](scores.csv) · [Collected metric inputs](inputs.jsonl)

The paths in the CSV and input file are relative to the source account on the GPU hosts or to this checkout for local runs. The archived inputs include per-run service sizes and metric values. Raw partitions and other benchmark artifacts are stored in the source checkouts.
