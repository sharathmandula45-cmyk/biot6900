# BIOT 6900 – AI-Powered Biotech Workflows (Fall 2026)

**Student:** Sharath Mandula · Northeastern University

This repo has all my computational labs and portfolio work for BIOT 6900.
My course disease is **Alzheimer's disease**. Most modules build on each other: the targets found in Module 2 are carried into Modules 3, 4 and 7, and the genetic risk score from Module 6 is used again in Module 12.
Each module folder has its own README with the data used, how to run it, and anything that did not work.

| Module | Folder | What it does |
|---|---|---|
| 1 | [module1_setup](module1_setup) | Set up the Python/conda environment and tested database access (PubMed, UniProt, PDB, GWAS Catalog) |
| 2 | [module2_multiomics](module2_multiomics) | Multi-omics target ranking for Alzheimer's: GWAS + brain RNA (GEO) + brain proteomics, combined into one score |
| 3 | [module3_plm](module3_plm) | Protein language model (ESM) re-ranking of the Module 2 targets: druggability priors, nearest drug targets, variant effects |
| 4 | [module4_structure](module4_structure) | AlphaFold structures, pLDDT/PAE, comparison with PDB, and fpocket pockets for SAMHD1 and APOE |
| 5 | [module5_variants](module5_variants) | Pharmacogenomic variant interpretation for CYP2C19 (frequency filter, score calibration, VUS reclassification) |
| 6 | [module6_prs](module6_prs) | Published Alzheimer's polygenic risk score applied to real 1000 Genomes genotypes, checked across ancestries (phenotype simulated) |
| 7 | [module7_knowledge_graph](module7_knowledge_graph) | Neo4j knowledge graph of genes, drugs, pathways and phenotypes, with a drug-repurposing path query |
| 8 | [module8_single_cell_spatial](module8_single_cell_spatial) | Single-cell (scVI vs Harmony) and spatial transcriptomics analysis of breast cancer, target ERBB2 |
| 9 | [module9_clinical_nlp](module9_clinical_nlp) | Clinical NLP on synthetic notes (severe acute pancreatitis), with a hidden-leakage check |
| 10 | [module10_medical_imaging](module10_medical_imaging) | DenseNet121 on pathology tiles, Grad-CAM/occlusion, and a planted confounder experiment |
| 11 | [module11_multimodal_fusion](module11_multimodal_fusion) | Late, early and joint fusion of genomics, imaging and clinical data (synthetic TCGA-BRCA stand-in) |
| 12 | [module12_clinical_trials](module12_clinical_trials) | Alzheimer's trial design: signature stratification, power, ClinicalTrials.gov landscape, accrual simulation |
| P1 | [portfolio1_target_discovery](portfolio1_target_discovery) | Portfolio 1: multi-omics target discovery package for Alzheimer's |
| P2 | [portfolio2_precision_medicine](portfolio2_precision_medicine) | Portfolio 2: precision-medicine case for SAMHD1 and APOE in Alzheimer's (variant to cell type) |
| P3 | [portfolio3_clinical_ai](portfolio3_clinical_ai) | Portfolio 3: multimodal risk model for 5-year survival in breast cancer, framed for trial enrolment (Labs 9–12) |
| Capstone | [capstone project](capstone%20project) | Capstone (Option 3): single-cell atlas of Alzheimer’s disease from SEA-AD snRNA-seq, where my targets are expressed across 12 brain cell types, how they change with AD pathology (donor-level pseudobulk), a microglia trajectory, and replication in a second brain region |

## Notes
- Where real data was not available (Modules 9, 11 and the Module 12 cohort), the notebooks use a **synthetic stand-in**. This is labelled clearly in the code, the README and the report of that module.
