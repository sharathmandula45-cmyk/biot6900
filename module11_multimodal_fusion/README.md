# Module 11: Multimodal Fusion on TCGA-BRCA

**Name:** Sharath Mandula
**Course:** BIOT 6900 · AI-Powered Biotech Workflows · Computational Lab 11 (Notebook 3) · Fall 2026
**Target:** 5-year survival (`survival`)

> **Data source:** synthetic TCGA-shaped stand-in. The real TCGA-BRCA bundle `data/brca_multimodal.npz` was not
> provided on Canvas, so `load_cohort()` used the notebook's synthetic stand-in. These numbers show the pipeline works, but they are **not real TCGA-BRCA results**.

## Files
| File | What it is |
|---|---|
| `BIOT6900_Module11_Assignment.ipynb` | Completed notebook (all TODOs filled, executed top to bottom, outputs saved) |
| `BIOT6900_Module11_Report_SharathMandula.pdf` | 4-page report (Part E) with the scoreboard figure |
| `figures/scoreboard.png` | Fusion scoreboard (test AUC, six strategies), saved by the cell after the provided scoreboard cell |
| `results/module11_results.csv` | Every headline number used in the report |
| `results/results_split_robustness.csv` | All six strategies re-run on 5 different train/test splits |
| `results/results_subgroups.csv` | Early-fusion AUC by PAM50 subtype and stage, with bootstrap CIs |
| `results/results_missing_modality.csv` | No-slide scenario: late (drop) vs early (impute) vs a genomics + clinical fallback model |

## Results (synthetic stand-in, seed 7, test n = 185)
| Strategy | AUC | Mean ± SD, 5 splits |
|---|---|---|
| genomics-only | 0.667 | 0.695 ± 0.052 |
| imaging-only | 0.599 | 0.603 ± 0.006 |
| clinical-only | 0.559 | 0.541 ± 0.052 |
| late | 0.700 | 0.707 ± 0.024 |
| early | 0.843 | 0.837 ± 0.029 |
| joint | 0.847 | 0.827 ± 0.023 |

- **Matched cohort:** 616 of 950 patients (65%). All 334 dropped patients lack imaging.
- **Best model:** early fusion (highest mean AUC over 5 splits), used for the subgroup analysis.
- **Weakest subgroup:** stage 2 (AUC 0.706, n = 41). Her2 (n = 25) and LumB (n = 39) are flagged "small, read with caution" (rule: n < 25 is skipped, 25–39 is flagged; none were skipped).
- **No slide:** late 0.700 → 0.667, early 0.843 → 0.753 (imputed), genomics + clinical fallback 0.744.

## Reproducing
`Kernel → Restart & Run All` (about 30 s on a laptop CPU). Requirements: numpy, pandas, scikit-learn, matplotlib.
The saved run used numpy 2.5.5, pandas 2.3.3 and scikit-learn 1.10.0.
