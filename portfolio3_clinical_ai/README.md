# Portfolio Deliverable 3 – Clinical AI Application

**Student:** Sharath Mandula · BIOT 6900 · Fall 2026

**Clinical question:** can one model that fuses tumour gene expression, the pathology slide and the clinical record find breast-cancer patients at high risk of death within 5 years, so a trialist can plan enrolment for an adjuvant trial?

| File | What it is |
|---|---|
| `BIOT6900_Portfolio3_SharathMandula.pdf` | The 7-page deliverable (submitted on Canvas) |
| `make_figures.py` | Re-runs the Lab 11 notebook cells (same seeds, same model) and makes all four figures and the extra numbers |
| `portfolio3_numbers.json` | Every number quoted in the document that is not already in a lab notebook |
| `figures/` | Fig 1 schematic, Fig 2 explainability, Fig 3 performance/calibration/subgroups, Fig 4 risk strata + trial sizing |
| `report_src.html` | Source of the PDF (printed with Chrome) |

**Built from:** Lab 9 (`module9_clinical_nlp`), Lab 10 (`module10_medical_imaging`), Lab 11 (`module11_multimodal_fusion`), Lab 12 method (`module12_clinical_trials`).

**Data honesty:** the fusion model uses the Lab 11 *synthetic* TCGA-BRCA stand-in, and Lab 9 used *synthetic* notes for a different disease. Only Lab 10 used real images (public PathMNIST colorectal tiles). No new model is trained here: `make_figures.py` re-runs the Lab 11 model and reads its test predictions in new ways (calibration, recalibration fitted on training data only, modality importance, risk strata).

**How to re-run:** `python make_figures.py` from this folder (needs numpy, pandas, scipy, scikit-learn, matplotlib, nbformat).
