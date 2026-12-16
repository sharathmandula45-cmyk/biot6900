# Data

`microglia.h5ad` is not stored in this repository (0.51 GB, over GitHub's file limit).

**Source:** SEA-AD (Seattle Alzheimer's Disease Brain Cell Atlas) collection on CELLxGENE  
**Dataset:** *Microglia-PVM - MTG: Seattle Alzheimer's Disease Atlas (SEA-AD)*, 40,000 nuclei, 89 donors

Download it into this folder as `microglia.h5ad`:

```powershell
Invoke-WebRequest "https://datasets.cellxgene.cziscience.com/ab53c08f-03a3-4e0e-973a-44beabd78f60.h5ad" -OutFile data/microglia.h5ad
```

or on macOS / Linux:

```bash
curl -L -o data/microglia.h5ad https://datasets.cellxgene.cziscience.com/ab53c08f-03a3-4e0e-973a-44beabd78f60.h5ad
```

Collection page: https://cellxgene.cziscience.com/collections/1ca90a2d-2943-483d-b678-b809bf464c30
