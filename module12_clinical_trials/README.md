# Module 12: Computational Analysis of Clinical Trial Data

**Name:** Sharath Mandula
**Course:** BIOT 6900 · AI-Powered Biotech Workflows · Computational Lab 12 (Notebook 3, graded) · Fall 2026
**Disease:** Alzheimer's disease (amyloid-positive MCI, progression to AD dementia)
**Signature:** my Module 6 genetic risk score (APOE ε4/ε2 dose + PGS000334 polygenic score)

> **Data labels.** The **patient cohort is a SYNTHETIC STAND-IN** (`data/cohort.csv`, 900 simulated amyloid-positive MCI patients),
> because no public Alzheimer's survival cohort can be downloaded without a data-use agreement (for example, ADNI).
> The notebook builds it in Part A and labels it synthetic everywhere. The **ClinicalTrials.gov landscape is REAL**,
> pulled live from the API v2 (`ctgov_cache.csv` is the saved copy, used as a fallback if the API is offline).

## Files
| File | What it is |
|---|---|
| `BIOT6900_Module12_Graded_ClinicalTrials.ipynb` | Completed notebook, all TODOs done, run from start to finish with outputs saved |
| `BIOT6900_Module12_TrialDesign_SharathMandula.pdf` | 4-page trial design document |
| `data/cohort.csv` | Synthetic AD cohort (regenerated automatically if deleted) |
| `ctgov_cache.csv` | Live ClinicalTrials.gov pull for "Alzheimer Disease" (600 studies) |
| `figures/` | Kaplan-Meier by risk group, registry landscape, accrual simulation, sensitivity plot |
| `results/` | Risk groups, treatment HR by group, threshold vs sample size, registry summary, sensitivity grid, summary numbers |

## Key results
- **Stratification:** signature tertiles separate clearly (log-rank p = 4.6e-8). 36-month progression is 26% / 40% / 55%. HR 1.47 per SD, C-index 0.61, so the signature is **prognostic**.
- **Predictive?** No. The treatment × signature interaction HR is 1.04 (p = 0.71). **Design: stratified** (randomisation and analysis stratified by tertile), not enrichment.
- **Power:** time to dementia, target HR 0.75, which needs **379 events → ~1,360 patients** (event rate 0.35, 20% dropout).
- **Registry:** 600 AD trials; 24 phase 2/3 trials recruiting (competitors); 10% stopped, mostly for poor enrolment or funding.
- **Accrual:** 60 sites at 0.5 patients/site/month takes a median of 45 months. About **165 sites** are needed to finish within 18 months (95th percentile).

## What did not run / notes
Everything ran. The only substitution is the synthetic cohort described above. The registry numbers can change slightly
if the notebook is re-run on a later day, because the pull is live.
Requirements: numpy, pandas, scipy, matplotlib, lifelines, requests.
