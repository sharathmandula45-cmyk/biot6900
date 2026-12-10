"""
Module 8 - extra step added after review: plot the Harmony UMAP.

The notebook ran Harmony (section 1.5) and scored it (1.6) but never drew its UMAP.
The notebook itself was run on Google Colab (T4 GPU), so this script re-does only the
CPU steps needed for the Harmony plot, using the notebook's own code and seed:
  1.1 Census pull (same query, same rng seed 0, Census release pinned to 2025-11-08,
      which was the "stable" release used in the notebook run)
  1.2 QC / normalise / batch-aware HVG / PCA
  1.5 Harmony on the PCA, by donor
  1.6 the same silhouette scores (as a check that this re-run matches the notebook)
then plots the Harmony UMAP coloured by donor and by broad cell type, the same way as
the scVI UMAP in 1.4. scVI is NOT re-run here (it needs the GPU run).

Run (Linux/WSL/Colab; Python 3.13 or earlier):
  pip install cellxgene-census==1.18.0 tiledbsoma==2.3.0 scanpy==1.13.0 harmonypy==2.1.0 scikit-misc
  python harmony_umap.py
Writes harmony_umap.png and harmony_umap_log.txt next to this script.
"""
import os, sys
import numpy as np
import pandas as pd
import scanpy as sc
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
log_lines = []
def log(*a):
    s = " ".join(str(x) for x in a)
    print(s); log_lines.append(s)

sc.settings.verbosity = 1
sc.settings.n_jobs = 1
sc.settings.set_figure_params(dpi=80, facecolor="white")

# ---- 1.1 Pull the breast-cancer data (same code as the notebook) ----
import cellxgene_census
census = cellxgene_census.open_soma(census_version="2025-11-08")
obs = cellxgene_census.get_obs(
    census, "Homo sapiens",
    value_filter="disease == 'breast cancer' and is_primary_data == True",
    column_names=["soma_joinid", "donor_id", "assay", "cell_type"],
)
log(f"matching cells in the Census: {len(obs):,}")
rng = np.random.default_rng(0)
cells_per_donor = 2000
donor_sizes = obs["donor_id"].value_counts()
big_donors = donor_sizes[donor_sizes >= cells_per_donor].index.to_numpy()
donors = rng.choice(big_donors, size=min(10, len(big_donors)), replace=False)
sel = np.concatenate([
    rng.choice(obs.loc[obs["donor_id"] == d, "soma_joinid"].to_numpy(), size=cells_per_donor, replace=False)
    for d in donors
])
adata = cellxgene_census.get_anndata(
    census, "Homo sapiens", obs_coords=np.sort(sel),
    obs_column_names=["donor_id", "assay", "cell_type", "disease", "sex"],
    var_column_names=["feature_id", "feature_name"],
)
census.close()
adata.var_names = adata.var["feature_name"].astype(str)
adata.var_names_make_unique()

def broad_type(ct):
    ct = str(ct).lower()
    if "malignant" in ct or "carcinoma" in ct: return "Epithelial/Tumor"
    if "cd4" in ct or "cd8" in ct or "t cell" in ct or "thymocyte" in ct: return "T"
    if "plasma" in ct or "b cell" in ct: return "B"
    if "natural killer" in ct or "innate lymphoid" in ct: return "NK"
    if "monocyte" in ct: return "Monocyte"
    if "dendritic" in ct: return "DC"
    if "macrophage" in ct: return "Macrophage"
    if "epithel" in ct or "luminal" in ct or "basal" in ct or "carcinoma" in ct or "malignant" in ct or "tumor" in ct: return "Epithelial/Tumor"
    if "fibroblast" in ct or "stromal" in ct: return "Fibroblast"
    if "endothel" in ct: return "Endothelial"
    return "Other"
adata.obs["cell_type_broad"] = adata.obs["cell_type"].map(broad_type).astype("category")
log(f"{adata.n_obs:,} cells from {len(donors)} donors")

# ---- 1.2 Standard pipeline (same code as the notebook) ----
sc.pp.filter_genes(adata, min_cells=3)
sc.pp.filter_cells(adata, min_genes=200)
adata.layers["counts"] = adata.X.copy()
adata.var["mt"] = adata.var_names.str.startswith("MT-")
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], percent_top=None, log1p=False, inplace=True)
adata = adata[(adata.obs.n_genes_by_counts < 6000) & (adata.obs.pct_counts_mt < 15)].copy()
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata
try:
    sc.pp.highly_variable_genes(adata, n_top_genes=2000, flavor="seurat_v3", layer="counts",
                                batch_key="donor_id", span=0.5)
    log("HVG flavor: seurat_v3")
except ValueError as e:
    log("seurat_v3 failed (", e, ") -> using flavor='seurat'")
    sc.pp.highly_variable_genes(adata, n_top_genes=2000, flavor="seurat", batch_key="donor_id")
adata = adata[:, adata.var.highly_variable].copy()
sc.pp.scale(adata, max_value=10)
sc.tl.pca(adata, svd_solver="arpack")
log("cells after QC:", adata.n_obs, "(notebook: 18388)")
log("broad cell types:\n" + adata.obs["cell_type_broad"].value_counts().to_string())

# ---- 1.5 Harmony (same code as the notebook) ----
import harmonypy
ho = harmonypy.run_harmony(adata.obsm["X_pca"].astype(np.float64), adata.obs, "donor_id")
Z = np.asarray(ho.Z_corr)
adata.obsm["X_pca_harmony"] = Z if Z.shape[0] == adata.n_obs else Z.T

# ---- 1.6 check: same silhouette scores as the notebook (same rng stream) ----
from sklearn.metrics import silhouette_score
idx = rng.choice(adata.n_obs, size=min(5000, adata.n_obs), replace=False)
for name, key in {"No integration": "X_pca", "Harmony": "X_pca_harmony"}.items():
    emb = adata.obsm[key][idx]
    b = silhouette_score(emb, adata.obs["donor_id"].values[idx])
    c = silhouette_score(emb, adata.obs["cell_type_broad"].values[idx])
    log(f"{name}: batch_silhouette {b:.3f}, bio_silhouette {c:.3f}")
log("(notebook: No integration 0.095 / -0.016; Harmony -0.082 / 0.006)")

# ---- NEW: Harmony UMAP, coloured like the scVI UMAP in 1.4 ----
sc.pp.neighbors(adata, n_neighbors=15, use_rep="X_pca_harmony")
sc.tl.umap(adata)
adata.obsm["X_umap_harmony"] = adata.obsm["X_umap"].copy()
sc.pl.embedding(adata, basis="umap_harmony", color=["donor_id", "cell_type_broad"], wspace=0.5,
                title=["Harmony UMAP: donor", "Harmony UMAP: broad cell type"], show=False)
plt.savefig(os.path.join(HERE, "harmony_umap.png"), dpi=150, bbox_inches="tight")
log("saved harmony_umap.png")
log("versions: scanpy", sc.__version__, "| harmonypy", harmonypy.__version__ if hasattr(harmonypy, "__version__") else "?",
    "| python", sys.version.split()[0])
open(os.path.join(HERE, "harmony_umap_log.txt"), "w").write("\n".join(log_lines) + "\n")
