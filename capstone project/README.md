# Single-Cell Atlas of Alzheimer's Disease: where my drug targets act, and whether that changes with disease

BIOT 6900 Capstone, Option 3 (Single-Cell Atlas for Disease Understanding)

## Deliverables

- **Report (10 pages):** [`report/Capstone_Report.pdf`](report/Capstone_Report.pdf) 
- **Q&A preparation:** [`docs/QA_prep.md`](docs/QA_prep.md)
- **Slides (8, 7-minute talk):** [`slides/Capstone_Slides.pdf`](slides/Capstone_Slides.pdf); speaker notes in [`docs/speaker_notes.md`](docs/speaker_notes.md)

## Question

Which brain cell types express my Part I–II targets (**SAMHD1, APOE, CLU, ASAP1, CACNG8**), and does their expression change with Alzheimer's pathology? TREM2 (microglia) and GFAP (astrocytes) are positive controls.

My Lab 8 work showed *where* SAMHD1 and APOE are expressed, but only in AD brains with no controls. This project uses SEA-AD donors spanning **Not AD → Low → Intermediate → High** AD neuropathologic change (ADNC) to test whether the targets *change* with disease, first across all major cell types, then in depth in microglia, then in a second brain region.

## Data

All data are real, public SEA-AD single-nucleus RNA-seq (Gabitto et al., 2024) from CZ CELLxGENE. **No synthetic data are used for any reported result.** A synthetic planted-signal test exists only inside Notebook 2 as a check of the code and is labelled as such.

| Data | Region | Used by |
|---|---|---|
| Microglia-PVM (40,000 nuclei, 84 donors + 5 excluded reference donors) | Middle temporal gyrus (MTG) | Notebooks 1–3 |
| 11 more cell-subclass files (astrocytes, oligodendrocytes, OPC, endothelial, VLMC, 4 excitatory and 2 inhibitory neuron subclasses) | MTG | Notebook 1 |
| Microglia-PVM | Dorsolateral prefrontal cortex (DLPFC) | Notebook 4 (replication) |

The files total about 9 GB and are not committed. `scripts/download_data.py` fetches them (resumable, checks file sizes); see [`data/README.md`](data/README.md).

## How to run (clean environment)

Tested with Python 3.14 in a fresh virtual environment.

```bash
python -m venv .venv
.venv\Scripts\activate            # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt   # all versions pinned

python scripts/download_data.py            # all files (~9 GB); or: microglia | atlas | dlpfc
python scripts/run_all.py                  # executes notebooks 01 → 02 → 03 → 04 in place
# or one at a time:  python scripts/run_all.py 02   /   jupyter lab notebooks/02_ad_vs_control.ipynb
```

Run order matters: Notebook 3: `03_microglia_trajectory.ipynb` reads the pseudobulk table written by Notebook 2: `02_ad_vs_control.ipynb`; Notebook 4: `04_replication_dlpfc.ipynb` compares against Notebook 2's results. Notebook 1: `01_cell_type_atlas.ipynb` is independent. Every random step uses seed 0. Rough run times on an 8–16 GB laptop: Notebook 1 about 5 min, Notebook 2 about 3 min, Notebook 3 about 10 min, Notebook 4 about 4 min. Files are opened lazily (`backed='r'`) and sampled per donor, so memory stays under about 3 GB.

## Notebooks

All four are in `notebooks/`.

| Notebook | What it does |
|---|---|
| **Notebook 1: `01_cell_type_atlas.ipynb`** (cell-type atlas) | 30 nuclei per donor from each of 12 MTG files (27,906 nuclei, 84 donors). Own clustering (HVG → PCA → Leiden) and marker-based annotation, checked against SEA-AD expert labels; target expression and specificity (tau) per cell type; per-donor ADNC trend for every target in every cell type (BH FDR); astrocyte subtype check for the GFAP control |
| **Notebook 2: `02_ad_vs_control.ipynb`** (AD vs control in microglia) | Donor-level pseudobulk (300 nuclei per donor): High vs Not AD, ADNC trend, sex/age-adjusted model, pseudoprogression; TREM2 check; perivascular macrophage (PVM) removal by markers; subtype composition and within-subtype tests |
| **Notebook 3: `03_microglia_trajectory.ipynb`** (microglia trajectory) | Removes non-microglia by markers; diffusion pseudotime on SEA-AD's scVI embedding averaged over 40 homeostatic start cells; checks against known biology; per-donor disease test; within-donor target trends along the path |
| **Notebook 4: `04_replication_dlpfc.ipynb`** (replication in DLPFC) | Re-runs the Notebook 2 analysis unchanged on DLPFC microglia from the same donors and compares region by region |

## Outputs

| Path | Content |
|---|---|
| `results/nb1_cluster_labels.csv`, `nb1_annotation_agreement.csv` | Leiden clusters, marker-based names, agreement with SEA-AD labels |
| `results/nb1_target_expression_by_celltype.csv`, `nb1_target_specificity.csv` | CPM and % expressing per cell type; tau specificity |
| `results/nb1_ad_trend_by_celltype.csv` | ADNC trend for every target × cell type (Spearman, BH FDR over 47 tests) |
| `results/nb1_astrocyte_supertypes.csv` | Astrocyte subtype proportions vs ADNC and their GFAP levels |
| `results/nb2_*.csv`, `ad_vs_control_microglia*.csv` | Microglia pseudobulk, main statistics (with and without PVMs), PVM marker evidence, subtype composition, within-subtype tests |
| `results/nb3_*.csv` | Cell filter, per-nucleus pseudotime, start-cell robustness, supertype order, donor pseudotime, genes along pseudotime, APOE mediation |
| `results/nb4_*.csv` | DLPFC tests, DLPFC subtype composition, MTG vs DLPFC comparison |
| `figures/nb1_*` | Atlas UMAP (own vs expert labels), target dot plot, ADNC trend heat map |
| `figures/nb2_*` | Box plots (one dot per donor), % expressing, subtype composition |
| `figures/nb3_*` | UMAP by pseudotime, supertypes along the path, donor validation, targets along the path |
| `figures/nb4_replication.png` | MTG vs DLPFC effect sizes and DAM-like subtype expansion in both regions |
| `scripts/download_data.py`, `scripts/run_all.py` | Data download and end-to-end execution |
| `docs/QA_prep.md`, `docs/speaker_notes.md` | Q&A preparation and speaker notes for the talk |

## Main results

- **Where the targets are (Notebook 1).** My own clustering matched SEA-AD expert labels for 99.8% of nuclei (adjusted Rand index 0.997). SAMHD1 and APOE are highest in microglia (APOE also high in astrocytes), CLU in astrocytes (5.6× the next type), CACNG8 in neurons, and ASAP1 is broad. TREM2 is microglia-specific (tau 0.96).
- **What changes with AD, by cell type (Notebook 1).** 6 of 47 target × cell-type tests pass FDR < 0.05: ASAP1 falls in excitatory neurons (rho −0.42), SAMHD1 rises in astrocytes and OPCs (rho 0.35 each), APOE rises in microglia (0.31) and falls in OPCs (−0.31), GFAP rises in inhibitory neurons (0.35). **SAMHD1 falls in no cell type.**
- **GFAP positive control.** GFAP is flat in astrocytes on average because the astrocyte mix shifts: the highest-GFAP subtype (Astro_3) shrinks from 27% to 13% while a lower-GFAP subtype grows (FDR 0.002 and 0.009). Reported as a partial failure of the control with its explanation.
- **Microglia in depth (Notebook 2).** APOE rises with ADNC (rho 0.29, FDR 0.046; log2FC High vs Not AD 0.58), robust to PVM removal and sex/age. The DAM-like subtype Micro-PVM_3 grows from 8% to 19% of microglia (rho 0.56, FDR 2×10⁻⁷). TREM2 is flat overall but trends up inside that subtype. SAMHD1 does not change.
- **Trajectory (Notebook 3).** Pseudotime runs from homeostatic to disease-associated microglia (reproducible across start cells, split-half rho 0.94). High-ADNC donors have more microglia late on the path (18% → 30%, FDR 0.011); APOE rises along it in 96% of donors and the path accounts for about a third of APOE's link to ADNC.
- **Replication (Notebook 4, DLPFC, 80 donors).** The DAM-like expansion replicates strongly (0.9% → 5.0%, rho 0.54, FDR 1×10⁻⁶). APOE goes the same direction but is not significant (rho 0.15, FDR 0.34). The SAMHD1 null replicates (rho −0.03).

**Bottom line:** in AD the clearest change is a shift of microglia into a disease-associated state, replicated across two regions. APOE, not SAMHD1, tracks disease in the cells that express it; the bulk SAMHD1 drop from Portfolio 1 is not explained by any single cell type.

## Methods notes

- All disease statistics are **per donor (pseudobulk)**, not per cell, to avoid pseudoreplication; BH FDR within each family of tests.
- Counts come from `.raw.X` and are checked to be integers before use.
- PVMs are identified from marker genes (MRC1, LYVE1, F13A1), not by name; for the trajectory, a T-cell-like supertype (CD3E+) and a non-microglial immune supertype are also removed.
- Pseudotime from a single start cell was unstable, so the final pseudotime averages 40 start cells.

## Limitations

Single-nucleus RNA is not protein; small Not AD group (9 donors); Notebook 1 samples only 30 nuclei per donor per file, so it is powered for large effects only; DLPFC is the same donors, so it replicates across regions, not across cohorts; ambient RNA can create small apparent changes in non-expressing cell types; post-mortem tissue shows end states, not a time course; correlation is not causation; pseudotime orders snapshots and DPT assumes one main path.
