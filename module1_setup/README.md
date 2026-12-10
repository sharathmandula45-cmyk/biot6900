# BIOT 6900 – Module 1: Computational Environment Setup & Tool Ecosystem

**Name:** Sharath
**Notebook:** `module1_setup.ipynb`

## What I did
- **Part A – Environment:** set up the `biot6900` conda environment (Python 3.11) with BioPython, pandas, numpy, requests and Jupyter, plus Git/GitHub for version control. The notebook prints the Python, conda, Git and BioPython versions and shows that `biot6900` is the active environment.
- **Part B – BioPython quickstart:** translated a short DNA sequence into protein with `Seq.translate()`.
- **Part C – Database APIs:**
  - **PubMed** (via `Bio.Entrez`): searched "AlphaFold protein structure" and retrieved 5 PMIDs.
  - **UniProt** (REST API): retrieved P04637, the human tumour suppressor p53.
  - **PDB** (RCSB REST API): retrieved 1TUP, a p53 core domain structure bound to DNA.
  - **GWAS Catalog** (EBI REST API): looked up rs7412, an APOE missense variant that defines the ε2 allele. (EBI has retired the old GWAS REST API, which now gives "410 Gone", so the cell now uses the new v2 API.)
- **Part D – Multi-omics datasets:** loaded three Alzheimer's disease datasets with pandas and confirmed their shapes. The files are kept in `module2_multiomics/data/`, and the notebook reads them with a relative path (`../module2_multiomics/data`), so it runs from a fresh clone:
  - `ad_transcriptomics.tsv` – (54675, 8): GEO2R differential expression for GSE5281 (AD vs. control hippocampus).
  - `ad_proteomics.tsv` – (13541, 4): AD vs. control protein-level changes from Johnson et al. 2022 (TMT-MS).
  - `ad_gwas.tsv` – (7410, 38): GWAS Catalog associations for Alzheimer's disease.
## Problems and fixes
- Part D was originally deferred to Week 2 (confirmed by Prof. Prabakaran by email, Sep 14), so the loading cell first raised `FileNotFoundError`. I later completed it using the Alzheimer's multi-omics files from Module 2.
- The files are tab-separated, so I loaded them with `sep="\t"`.
- The edited notebook was first saved in a backup folder instead of the Git repo, so GitHub Desktop showed no changes. Fixed by copying it into the repo's `module1_setup/` folder before committing.
- The Part D cell first used a fixed path on my own laptop (`os.chdir(...)`). I changed it to a relative path so anyone can re-run it.
- Final check: Kernel → Restart & Run All in the `biot6900` environment runs top to bottom with no errors (Dec 2026). The database queries are live, so the PubMed IDs change from run to run.
