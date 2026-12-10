# BIOT 6900 – Module 2, Part 3: Alzheimer's Disease Multi-Omics Integration

**Name:** Sharath
**Disease:** Alzheimer's disease (AD)

## Files
- `BIOT6900_Module2_Starter.ipynb` – completed notebook (Part 3, cells 3.1–3.5)
- `targets_ad.csv` – ranked top 15 targets with a `rank` column, exported from 3.5 (hand-off to Module 3)
- `targets_ad_all_genes.csv` – the full ranked table (all 1,139 joined genes), kept for reference
- `Module2_Part3_Report.pdf` – 3.6 interpretation write-up

## Data sources
All three datasets are real, public and **open access** (no application or data-use agreement was needed). The three layers come from different cohorts, so they are **not sample-matched**; I joined them at the gene level.

| Layer | Dataset | Source link | Access |
|---|---|---|---|
| Transcriptomics | GEO **GSE5281** (Liang et al. 2007), hippocampus, 10 AD vs. 13 control; differential expression made with GEO2R → `data/ad_transcriptomics.tsv` | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE5281 | Open |
| Proteomics | Supplementary Table 2 of Johnson et al. (2022), *Nature Neuroscience* – TMT-MS of ROSMAP and Banner brain cohorts (AD vs. control) → `data/ad_proteomics.tsv` | https://doi.org/10.1038/s41593-021-00999-y (Supplementary Information) | Open (supplementary table; I did not use the raw Synapse data) |
| Genomics | GWAS Catalog associations for Alzheimer disease (MONDO_0004975), 7,410 rows → `data/ad_gwas.tsv` | https://www.ebi.ac.uk/gwas/efotraits/MONDO_0004975 | Open |
| Cross-check (report only) | Open Targets Platform association scores for Alzheimer disease, queried live in notebook cell 3.5b | https://platform.opentargets.org/disease/MONDO_0004975 | Open |

The `cptac_brca_*.tsv` and `HS_CPTAC_BRCA_2018_*` files in `data/` are only for the in-class Parts 1–2 (breast cancer worked example); they are not part of the Alzheimer's analysis.

## Pipeline summary
Harmonise on gene symbol → split multi-gene GWAS entries → collapse each source to one row per gene → inner-join all three → sign-agreement concordance → rank-normalised, equal-weighted multi-evidence score (`multi_evidence_score`) → rank and export.

**Result:** 1,139 genes survived the three-way join; 560 were sign-concordant between RNA and protein.
Top hits: SAMHD1, PDZD2, ZMYM2, APOE, ASAP1, CACNG8, COL11A1, MAPT, APOC1, RHOJ, NDUFA10, WNK2, CLU, FARP2, NUMA1.

## Problems I ran into and how I fixed them
1. **GEO2R group mis-assignment.** I first assigned the 13 hippocampus control samples to the AD group. I caught this by checking the group labels before running the analysis and re-assigned them correctly.
2. **Unusable proteomics file.** My first download (a PRIDE glycoproteomics file) was peptide-level data, not a gene-level AD vs. control comparison. I switched to Supplementary Table 2 from Johnson et al. (2022), which has gene symbol, fold change and adjusted p-value.
3. **Wrong working directory.** `load_ad()` raised `FileNotFoundError` because Jupyter was running from another folder. Fixed by launching Jupyter from the repo folder (no hard-coded path in the notebook).
4. **Double file extensions.** Windows renamed files to `ad_gwas.tsv.tsv` etc. Fixed by correcting the file names.
5. **Column name mismatches.** My real columns were `Gene.symbol` / `logFC` / `adj.P.Val` and `MAPPED_GENE` / `P-VALUE`, so I checked `.columns` first and renamed accordingly.
6. **Zero p-values.** Some GWAS p-values were exactly 0 (floating-point underflow), giving infinite scores. I floored them to the smallest non-zero p-value in the data before taking −log10.
7. **Duplicate rows per gene.** I collapsed each table to one row per gene (smallest p-value) before merging.
8. **GWAS dominating the score.** My first score was a raw weighted sum, but −log10 GWAS p-values go up to ~300 while fold changes are ~0–4, so the ranking was basically a GWAS ranking. Fixed by using `multi_evidence_score`, which rank-normalises each layer to 0–1 before equal weighting.
9. **Multi-gene GWAS entries lost in the join.** GWAS Catalog often lists several genes in one cell (e.g. "TOMM40, APOE"). I split these so each gene gets its own row. The join grew from 731 to 1,139 genes.
10. **Target file held every gene.** My first export wrote all 1,139 genes to `targets_ad.csv` with no rank column. I changed 3.5 so `targets_ad.csv` holds the ranked top 15 (with `rank`) and the full table goes to `targets_ad_all_genes.csv`. Module 3 still gets the same 15 genes.

## Sanity check
APOE (the strongest known genetic risk factor for late-onset AD) is in the top 5, and MAPT (tau), APOC1 and CLU are also in the top 15. In Open Targets these four have the highest Alzheimer disease association scores of my top 15 (APOE 0.79, CLU 0.58, APOC1 0.57, MAPT 0.35).

## Final check
Kernel → Restart & Run All runs top to bottom with no errors (Dec 2026). Part 1 now loads the course's synthetic CPTAC files in `data/` (100 samples), so its numbers differ from my first run, which used the built-in demo data. The Part 3 (Alzheimer's) results did not change. The Open Targets cell is a live query, so its scores can change slightly when Open Targets updates.
