# Data

The data files are not stored in this repository (they are 0.03–1.7 GB each, over GitHub's file limit). All are public, de-identified SEA-AD (Seattle Alzheimer's Disease Brain Cell Atlas) single-nucleus RNA-seq files from CELLxGENE, with no login needed.

**Download with one command** (from the project folder):

```bash
python scripts/download_data.py            # everything (~9.7 GB)
python scripts/download_data.py microglia  # only the core result: Notebooks 2 and 3 (0.5 GB)
```

The script resumes a dropped download and skips files that are already complete.

| File | Used by | Source dataset (SEA-AD on CELLxGENE) | Size |
|---|---|---|---|
| `microglia.h5ad` | Notebooks 1–4 | Microglia-PVM – MTG (40,000 nuclei, 89 donors) | 0.51 GB |
| `microglia_dlpfc.h5ad` | Notebook 4 | Microglia-PVM – DLPFC (42,486 nuclei) | 0.72 GB |
| `atlas/*.h5ad` (11 files) | Notebook 1 | Astrocyte, Oligodendrocyte, OPC, Endothelial, VLMC, L6 IT, L6 CT, L5/6 NP, L5 ET, Sst, Lamp5 – MTG | 8.5 GB |

Single file by hand, if you prefer (the core result needs only this one):

```powershell
Invoke-WebRequest "https://datasets.cellxgene.cziscience.com/ab53c08f-03a3-4e0e-973a-44beabd78f60.h5ad" -OutFile data/microglia.h5ad
```

```bash
curl -L -o data/microglia.h5ad https://datasets.cellxgene.cziscience.com/ab53c08f-03a3-4e0e-973a-44beabd78f60.h5ad
```

Collection page: https://cellxgene.cziscience.com/collections/1ca90a2d-2943-483d-b678-b809bf464c30 (file ids are in `scripts/download_data.py`).
