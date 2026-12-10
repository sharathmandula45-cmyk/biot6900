# Module 4 Assignment: Structure-Based Druggability

**Name:** Sharath Mandula
**Course:** BIOT 6900 · AI-Powered Biotech Workflows · Fall 2026
**Disease:** Alzheimer's disease (AD), from my Module 2 ranked list (`targets_ad.csv`)

## Targets
| Gene | UniProt | Module 2 rank | Experimental structure | Why |
|------|---------|---------------|------------------------|-----|
| SAMHD1 | Q9Y3Z3 | 1 | 4BZC chain A (catalytic core, dGTP bound) | Top Module 2 gene and top small-molecule prior in Module 3 |
| APOE | P02649 | 4 | 2L7B chain A (full-length apoE3, NMR model 1) | Strongest AD risk gene; near-zero sequence prior in Module 3 |

## Files
- `BIOT6900_Module4_Assignment.ipynb`: the completed notebook (Restart & Run All, outputs saved)
- `structure_assessment_ad.csv`: the summary table
- `Module4_Report.pdf`: the report
- `structures/` is not committed (see `.gitignore`); the notebook re-downloads it

## What didn't work / notes
- fpocket is not available for Windows, so I installed it with conda (Miniforge) inside WSL Ubuntu and ran `fpocket -f` on both AlphaFold models in `structures/`. The notebook then reads the saved fpocket output folders (Step 6 skips re-running fpocket when they exist).
- Because `structures/` is not committed, re-running the notebook re-downloads the AlphaFold and PDB files, but Step 6 needs fpocket (Mac/Linux, WSL or the Explorer cluster) to regenerate the pocket folders.

## How to reproduce (Windows)
1. Run the first two code cells (settings and helpers) and Step 2. This downloads `structures/AF-Q9Y3Z3.pdb` and `structures/AF-P02649.pdb` (plus the PAE files).
2. In WSL Ubuntu, install fpocket from conda-forge and run it on both models inside `structures/`:
   `fpocket -f AF-Q9Y3Z3.pdb` and `fpocket -f AF-P02649.pdb`.
   This makes the folders `structures/AF-Q9Y3Z3_out/` and `structures/AF-P02649_out/`.
3. Back in Jupyter: Kernel → Restart & Run All. Step 6 reads the saved `_out` folders.

The saved notebook is one clean Restart & Run All done this way (fpocket 4.2.4 from conda-forge in WSL).
Note: fpocket works out pocket volume by a random (Monte Carlo) method, so the volume column changes a little on every fpocket run (for example SAMHD1 pocket 3 was 1,227 Å³ in my first run and 1,242 Å³ in the final run). Pocket numbers, druggability scores, pLDDT, PAE, verdicts and the ligand-site check came out the same. The report uses the volumes from the final run.