# Q&A prep: 3-minute question period

Short answers (about 20 seconds each), with the number to quote.

## Methods

**Why test per donor and not per cell?**
Nuclei from one person are not independent. Per-cell tests treat 40,000 nuclei as 40,000 samples and give tiny p-values that do not replicate (Squair et al., 2021). Pseudobulk makes each donor count once, so n = 84.

**Why a Spearman trend instead of High vs Not AD?**
There are only 9 Not AD donors. The four-stage trend uses all 84 donors and the ordering of ADNC. High vs Not AD is reported as support (APOE +49%, p = 0.029).

**How did you choose the PVM rule, and does it matter?**
By markers, not names: MRC1/LYVE1/F13A1 in at least 40% of nuclei and above the microglia markers. Only Micro-PVM_1 met it. Removing it changed nothing (APOE FDR 0.046 both ways).

**Isn't your clustering just copying SEA-AD's labels?**
No. I clustered independently (HVG → PCA → Leiden) and named clusters from markers only. Then I compared: 99.8% agreement, ARI 0.997.

**How sure are you about the trajectory?**
A single start cell was unstable (donor rho from −0.08 to 0.44), so I averaged 40 start cells. Two independent halves agree (rho 0.94). AD labels were never used to build it. Limits: it orders snapshots rather than tracking time, and DPT assumes one main path.

**Did you use synthetic data?**
Only to test the code: a labelled planted TREM2 signal was recovered (rho 0.91). No reported result uses synthetic data.

## Results

**Why did TREM2 fail as a positive control?**
I ruled out technical causes first (integer counts, label mapping, planted signal). Biologically, TREM2 rises only inside the expanding DAM-like subtype (rho 0.27, p 0.028, FDR 0.17), and human microglia respond more weakly than mouse DAM (Zhou et al., 2020).

**And GFAP?**
Flat in astrocytes on average, because the high-GFAP subtype Astro_3 shrinks from 27% to 13% (FDR 0.002). This is the same state-shift lesson as in microglia. The GFAP rises in neurons are probably ambient RNA.

**Is the APOE result solid?**
It is significant in MTG (FDR 0.046) and robust to PVM removal and to sex and age. In DLPFC it goes the same direction but is not significant (rho 0.15, FDR 0.34). I describe it as MTG-significant and directionally consistent, not replicated.

**What did replicate?**
The DAM-like state expansion: MTG rho 0.56, DLPFC rho 0.54 (FDR 1 × 10⁻⁶). The SAMHD1 null also replicated.

**So where does the bulk SAMHD1 drop come from?**
Not from any single cell type: it falls in none of 8 broad types, in no microglial subtype, and in neither region. More likely sources are differences between the two bulk cohorts (donors, region, platform), or it is an RNA-only effect. The next test is protein in tissue plus a second cohort.

**Why only 30 nuclei per donor in the atlas?**
Memory and time on a laptop. It is enough for large, per-donor effects, so CLU and CACNG8 nulls are weak evidence. That is stated as a limitation.

## Interpretation and impact

**What would change your ranking?**
Two things: a second-cohort replication where APOE fails, or a protein study showing SAMHD1 loss in a specific cell type.

**How does this connect to the course?**
- Part I (bulk) gave the targets and the RNA vs protein puzzle.
- Part II (genetics) gave APOE as the top GWAS/PRS signal.
- Part III (single-cell) tested both: APOE's genetic signal now matches a cell-level change, and the SAMHD1 dilution idea is rejected.

**Is this causal?**
No. It is post-mortem and correlational. Microglial APOE may respond to plaques rather than drive disease.

**How would a company use this?**
As a target-triage step before committing to a programme: any gene list runs through the four notebooks and comes back with where it is expressed, whether it changes per donor, controls, and a second-region check.

**What would you do with more time?**
An independent cohort (Mathys et al., 2019). SEA-AD MERFISH spatial data, to test whether Micro-PVM_3 sits near plaques. A branch-aware trajectory.
