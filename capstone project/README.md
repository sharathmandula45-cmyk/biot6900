# Single-Cell Atlas of Alzheimer's Disease: where my drug targets act, and whether that changes with disease

BIOT 6900 Capstone, Option 3 (Single-Cell Atlas for Disease Understanding)

## Question

Which brain cell types express my Part I–II targets (**SAMHD1, APOE, CLU, ASAP1, CACNG8**), and does their expression change with Alzheimer's pathology? TREM2 is included as a positive control.

My Lab 8 work showed *where* SAMHD1 and APOE are expressed, but only in AD brains with no controls. This project uses SEA-AD donors spanning **Not AD → Low → Intermediate → High** AD neuropathologic change (ADNC) to test whether the targets *change* with disease.

## Data

SEA-AD middle temporal gyrus (MTG) single-nucleus RNA-seq, microglia file from CELLxGENE (40,000 nuclei, 84 donors with ADNC staging plus 5 reference donors that are excluded). See [`data/README.md`](data/README.md) for the download command. The data file is not committed.

## How to run

```bash
cd "capstone project"
pip install -r requirements.txt
# download data/microglia.h5ad (see data/README.md)
jupyter lab notebooks/04_ad_vs_control.ipynb   # then Run All
```

Runs in a few minutes on a laptop with 8 GB RAM (the file is opened lazily and sampled to 300 nuclei per donor, seed 0).

## What each file does

| Path | Purpose |
|---|---|
| `notebooks/04_ad_vs_control.ipynb` | Donor-level pseudobulk AD vs control in microglia: QC of counts, CPM per donor, High vs Not AD and ADNC trend tests with FDR, sex/age-adjusted model, TREM2 validation check, PVM removal, microglia subtype composition and within-subtype tests |
| `results/nb2_donor_counts.csv` | Donors and nuclei per ADNC group |
| `results/nb2_microglia_pseudobulk.csv` | One row per donor: summed counts, CPM, % expressing, covariates |
| `results/ad_vs_control_microglia.csv` | Main statistics table (all microglia + PVMs) |
| `results/ad_vs_control_microglia_noPVM.csv` | Same tests after removing perivascular macrophages |
| `results/nb2_supertype_markers.csv` | Marker evidence used to identify the PVM supertype |
| `results/nb2_supertype_composition.csv` | Change in microglia subtype proportions with ADNC |
| `results/nb2_within_supertype.csv` | Target tests inside each microglia subtype |
| `figures/` | Box plots (one dot per donor) and subtype composition plot |

## Main results (current)

- **APOE rises with ADNC in microglia** (Spearman rho = 0.29, FDR = 0.046; log2FC High vs Not AD = 0.58), and the result holds after removing PVMs.
- **A disease-associated microglia subtype expands**: `Micro-PVM_3-SEAAD` goes from 8% of microglia in Not AD donors to 19% in High donors (rho = 0.56, FDR ≈ 2×10⁻⁷).
- **TREM2 (positive control) does not rise across all microglia** but trends up inside the expanding subtype (rho = 0.27, p = 0.028, FDR = 0.17).
- **SAMHD1 does not change** in microglia overall or in any subtype, arguing against the idea that the bulk SAMHD1 drop from Portfolio 1 came from microglia.

## Methods notes

- Statistics are **per donor (pseudobulk)**, not per cell, to avoid pseudoreplication.
- Counts come from `.raw.X` and are checked to be integers before use.
- PVMs are identified from marker genes (MRC1, LYVE1, F13A1), not by name.

## Limitations

Single-nucleus RNA is not protein; one brain region (MTG); small Not AD group (9 donors); post-mortem tissue shows end states, not a time course; correlation is not causation.
