# Speaker notes: 7-minute talk

## Slide 1: Which brain cells use my Alzheimer’s targets, and does that change with disease?

0:00–0:20. The decision: which of my five Alzheimer’s targets deserves more investment. I judge that by whether each target changes with disease in the cells that actually express it. The answer serves a target-discovery team choosing where to spend validation effort.

## Slide 2: Bulk data blended my targets; single cells can separate them

0:20–0:45. Microglia are only 5 to 10 percent of brain cells, so a microglial change could be diluted in bulk. That gives a testable prediction: SAMHD1 should drop inside microglia, or some other cell type, when AD and control donors are compared. APOE, my second target, is the strongest AD GWAS hit. TREM2 and GFAP are positive controls.

## Slide 3: Four notebooks, every disease test done per donor

0:45–2:00. SEA-AD stages each donor by ADNC, which combines amyloid spread, tau spread and plaque density. Per-donor testing is the key choice: thousands of nuclei from one person are not independent, so per-cell tests give fake tiny p-values. Only 9 Not AD donors, so the trend across all four stages is the main test. The pipeline reran in a clean environment from requirements.txt with identical results.

## Slide 4: SAMHD1 falls in no cell type; ASAP1 falls in neurons

2:00–3:00. First, where are the targets? My own clustering reproduced the expert labels almost perfectly, so I am not just trusting their annotation. SAMHD1 and APOE are highest in microglia, CLU in astrocytes, CACNG8 in neurons. Across 47 tests, 6 pass FDR. The key result for my prediction: SAMHD1 does not fall in any cell type; if anything it rises in astrocytes and OPCs. GFAP, my astrocyte control, is flat on average because the astrocyte mix shifts away from the high-GFAP subtype, the same state-shift story as microglia. Atlas uses 30 nuclei per donor per file, so it only sees large effects.

## Slide 5: A disease-associated state doubles, and APOE rises

3:00–3:50. In microglia, the biggest change is not a single gene but a shift in the mix of states: Micro-PVM_3 more than doubles, FDR 2 times 10 to the minus 7, one dot per donor. It expresses GPNMB, a disease-associated microglia marker. Of my targets only APOE trends up, 49 percent, robust to macrophage removal and covariates. SAMHD1 is in 65 percent of microglia, so flat is real. TREM2 failed at first; I ruled out technical causes, and it trends up only inside the expanding state.

## Slide 6: Microglia follow one path from resting to disease-associated

3:50–4:30. Subtypes cut a continuum, so I ordered microglia with diffusion pseudotime from the most homeostatic cells; AD labels were not used to build it. Homeostatic genes fall, DAM genes rise. High donors have 30% of microglia in the late quarter versus 18%. APOE rises along the path in 96% of donors. Q&A: one start cell gave unstable answers, so I averaged 40; I removed T-cell-like nuclei first.

## Slide 7: The state shift replicates; APOE moves up, SAMHD1 down

4:30–6:00. Same code, prefrontal cortex, 80 of the same donors. The state shift replicates almost exactly. APOE goes the same way but is weaker, so I call it MTG-significant and directionally consistent, not replicated. My prediction failed, and that is the finding: SAMHD1’s bulk drop is not explained by any cell type, which also removes the first link of my Portfolio 2 interferon and baricitinib idea. APOE is now the target where genetics and cell-level change agree. ASAP1 moves up as a neuronal story. Because donors are shared, this is cross-region, not cross-cohort replication.

## Slide 8: Takeaway

6:00–7:00. Be clear: these results support that a DAM-like state expands in two regions and that APOE rises with AD in MTG microglia. They do not show that changing APOE changes disease. Deployment: any target list runs through the four notebooks with two commands. Then the one-line takeaway, and stop. Backup facts: TREM2 inside Micro-PVM_3 rho 0.27, p 0.028, FDR 0.17; GFAP flat because Astro_3 shrinks; 30 nuclei per donor in atlas.
