"""Portfolio Deliverable 3 - figures and numbers.

No new model is trained here. The script re-runs the Lab 11 notebook's own cells (same seeds, so the same
synthetic TCGA-BRCA stand-in and the same fitted models) and then reads that model's test predictions in
new ways: ROC, calibration, subgroups, modality importance, risk strata and a Lab 12 style trial sizing.
Lab 9 and Lab 10 results are taken from those notebooks' saved outputs / figures.

Run from this folder:  python make_figures.py
"""
import os, sys, json, contextlib, io
import numpy as np, pandas as pd, nbformat
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from scipy.stats import norm
from sklearn.metrics import roc_auc_score, roc_curve, brier_score_loss
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
FIG = os.path.join(HERE, "figures"); os.makedirs(FIG, exist_ok=True)
OUT = {}
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
RED, GREY, PINK, BLUE = "#C0392B", "#8C8C8C", "#C58AA0", "#2E6DA4"

# ---------------------------------------------------------------- 1. re-run the Lab 11 notebook cells
nb = nbformat.read(os.path.join(REPO, "module11_multimodal_fusion", "BIOT6900_Module11_Assignment.ipynb"), 4)
code = [c.source for c in nb.cells if c.cell_type == "code"]
ns = {}
os.chdir(HERE)                                   # no data/brca_multimodal.npz here -> the notebook's synthetic stand-in
with contextlib.redirect_stdout(io.StringIO()):
    for src in code:
        if src.lstrip().startswith("scoreboard(") or "plt.gcf().savefig" in src or "def run_split" in src:
            continue                             # plotting / 5-split cells are not needed
        if src.lstrip().startswith("# Part D"):
            break
        exec(src, ns)
yy, te, tr, scores, probs = ns["yy"], ns["te"], ns["tr"], ns["scores"], ns["probs"]
y_te = yy[te]
assert abs(scores["early"] - 0.8426) < 1e-3 and abs(scores["joint"] - 0.8466) < 1e-3, scores   # same as Lab 11
OUT["auc"] = {k: round(v, 3) for k, v in scores.items()}
p_early = probs["early"]
clin_te = ns["clin_match"].iloc[te].reset_index(drop=True)
print("Lab 11 reproduced:", OUT["auc"])

# ---------------------------------------------------------------- 2. Figure 1 - integration schematic
fig, ax = plt.subplots(figsize=(7.4, 3.4)); ax.set_xlim(0, 100); ax.set_ylim(-1, 50); ax.axis("off")
def box(x, y, w, h, txt, fc, ec="#333", fs=7.4, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2", fc=fc, ec=ec, lw=0.9))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs, weight="bold" if bold else "normal")
def arrow(x1, y1, x2, y2, ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=9, lw=0.9, color="#333", ls=ls))
ax.text(1, 49, "Lab 10 trust check for the slide encoder: Grad-CAM + occlusion + planted-confounder test", fontsize=6.8, color="#7A3B57", va="top")
rows = [(36, "Tumour expression\n800 genes", "PCA → 40\n(fit on train only)", "#E8F0F8"),
        (23, "Pathology slide\n128-d tile embedding", "PCA → 24\n(fit on train only)", "#F6E8EE"),
        (10, "Clinical record\nage, stage,\nsubtype, node status", "standardise\n(6 features)", "#EEF4E6")]
for y, a, b, c in rows:
    box(1, y, 20, 9, a, c, fs=7); box(25, y + 1, 14, 7, b, "white", fs=6.6); arrow(21.6, y + 4.5, 24.6, y + 4.5)
    arrow(39.6, y + 4.5, 46.6, 27 + (y - 23) * 0.3)
box(47, 20, 21, 14, "EARLY FUSION\nconcatenate 70 features\n→ one MLP (48, 24)", "#FBE3DF", ec=RED, fs=7.2)
arrow(68.6, 27, 72.6, 27)
box(73, 20, 25, 14, "P(death within 5 years)\n→ low / intermediate / high\nrisk stratum", "#FFF5D6", fs=7.2)
ax.text(57.5, 16.5, "slide missing → fallback model\ntrained on genomics + clinical", ha="center", va="top", fontsize=6.4, color=RED)
box(1, -0.5, 40, 6.5, "Lab 9 lesson (not in this model):\nnote features + leakage audit", "#F2F2F2", ec=GREY, fs=6.2)
box(56, -0.5, 42, 6.5, "Lab 12 use: strata decide trial enrolment\n(event rate → sample size)", "#F2F2F2", ec=GREY, fs=6.2)
arrow(85.5, 19.4, 85.5, 5.8, ls="--")
plt.savefig(os.path.join(FIG, "fig1_integration_schematic.png"), dpi=300, bbox_inches="tight"); plt.close()

# ---------------------------------------------------------------- 3. Figure 2 - performance: ROC + calibration + subgroups
fig = plt.figure(figsize=(7.6, 2.8)); gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 1.15], wspace=0.62)
ax = fig.add_subplot(gs[0])
for k, c, lab in [("genomics", GREY, "genomics only"), ("late", PINK, "late fusion"), ("early", RED, "early fusion"), ("joint", BLUE, "joint fusion")]:
    f, t, _ = roc_curve(y_te, probs[k]); ax.plot(f, t, color=c, lw=1.4 if k == "early" else 1, label=f"{lab} {roc_auc_score(y_te, probs[k]):.2f}")
ax.plot([0, 1], [0, 1], ls=":", color="#999", lw=0.8); ax.set_xlabel("1 − specificity"); ax.set_ylabel("sensitivity")
ax.set_title("A. ROC, test set (n = 185)", fontsize=9, loc="left"); ax.legend(fontsize=5.6, frameon=False, loc="lower right", handlelength=1.2, borderaxespad=0.1)

# calibration of early fusion (quintile bins)
ax = fig.add_subplot(gs[1])
bins = pd.qcut(p_early, 5, labels=False, duplicates="drop")
cal = pd.DataFrame({"p": p_early, "y": y_te, "b": bins}).groupby("b").agg(pred=("p", "mean"), obs=("y", "mean"), n=("y", "size"))
se = np.sqrt(cal.obs * (1 - cal.obs) / cal.n)
ax.errorbar(cal.pred, cal.obs, yerr=1.96 * se, fmt="o", color=RED, ms=4, lw=0.9, capsize=2)
ax.plot([0, 1], [0, 1], ls=":", color="#999", lw=0.8); ax.set_xlim(-0.03, 1.03); ax.set_ylim(0, 1.03)
lp = np.log(np.clip(p_early, 1e-4, 1 - 1e-4) / (1 - np.clip(p_early, 1e-4, 1 - 1e-4)))
lr = LogisticRegression(C=1e6).fit(lp.reshape(-1, 1), y_te)
slope, icpt = float(lr.coef_[0][0]), float(lr.intercept_[0])
brier = brier_score_loss(y_te, p_early); brier0 = brier_score_loss(y_te, np.full_like(p_early, y_te.mean()))
frac_extreme = float(np.mean((p_early < 0.05) | (p_early > 0.95)))
# Out-of-fold predictions on the TRAINING set (same early-fusion recipe, 5 folds). Used twice:
# (1) Platt recalibration fitted on training data only, (2) risk-stratum cut-points in section 5.
A_all = ns["A_all"]; ytr = yy[tr]
oof = np.zeros(len(tr))
for k_tr, k_va in StratifiedKFold(5, shuffle=True, random_state=0).split(A_all, ytr):
    oof[k_va] = ns["mlp"]().fit(A_all[k_tr], ytr[k_tr]).predict_proba(A_all[k_va])[:, 1]
logit = lambda p: np.log(np.clip(p, 1e-4, 1 - 1e-4) / (1 - np.clip(p, 1e-4, 1 - 1e-4)))
platt = LogisticRegression(C=1e6).fit(logit(oof).reshape(-1, 1), ytr)
p_cal = platt.predict_proba(lp.reshape(-1, 1))[:, 1]
cal2 = pd.DataFrame({"p": p_cal, "y": y_te, "b": pd.qcut(p_cal, 5, labels=False, duplicates="drop")}).groupby("b").agg(pred=("p", "mean"), obs=("y", "mean"))
ax.plot(cal2.pred, cal2.obs, "s", mfc="white", mec=BLUE, ms=4.5, label="after recalibration")
slope2 = float(LogisticRegression(C=1e6).fit(logit(p_cal).reshape(-1, 1), y_te).coef_[0][0])
brier2 = brier_score_loss(y_te, p_cal); auc2 = roc_auc_score(y_te, p_cal)
ax.plot([], [], "o", color=RED, ms=4, label="raw model")
ax.legend(fontsize=6.2, frameon=False, loc="lower right")
ax.set_xlabel("predicted risk (early fusion)"); ax.set_ylabel("observed 5-year deaths")
ax.set_title("B. Calibration (quintiles)", fontsize=9, loc="left")
ax.text(0.03, 0.97, f"raw: slope {slope:.2f}, Brier {brier:.3f}\nrecal.: slope {slope2:.2f}, Brier {brier2:.3f}\n(no-skill Brier {brier0:.3f})", transform=ax.transAxes, fontsize=6.2, va="top")
OUT["calibration"] = {"slope": round(slope, 2), "intercept": round(icpt, 2), "brier": round(brier, 3), "brier_baseline": round(brier0, 3),
                      "share_extreme": round(frac_extreme, 3), "bins": cal.round(3).reset_index().to_dict("records"),
                      "recal_slope": round(slope2, 2), "recal_brier": round(brier2, 3), "recal_auc": round(auc2, 3),
                      "recal_bins": cal2.round(3).reset_index().to_dict("records"), "oof_auc_train": round(roc_auc_score(ytr, oof), 3)}

# subgroup forest (Lab 11 results, bootstrap CIs)
ax = fig.add_subplot(gs[2])
sub = pd.read_csv(os.path.join(REPO, "module11_multimodal_fusion", "results", "results_subgroups.csv"))
sub["label"] = sub.apply(lambda r: f"{'stage ' if r.by == 'stage' else ''}{r.group} (n={r.n})", axis=1)
lo = sub["AUC 95% CI (bootstrap)"].str.split("-").str[0].astype(float); hi = sub["AUC 95% CI (bootstrap)"].str.split("-").str[1].astype(float)
ypos = np.arange(len(sub))[::-1]
for i, r in sub.iterrows():
    c = GREY if r.n < 40 else RED
    ax.plot([lo[i], hi[i]], [ypos[i]] * 2, color=c, lw=1.2); ax.plot(r.AUC, ypos[i], "o", color=c, ms=4)
ax.axvline(scores["early"], ls="--", color="#555", lw=0.8); ax.axvline(0.5, ls=":", color="#999", lw=0.8)
ax.set_yticks(ypos); ax.set_yticklabels(sub["label"], fontsize=6.8); ax.set_xlim(0.45, 1.02); ax.set_xlabel("AUC (95% bootstrap CI)")
ax.set_title("C. Early fusion by subgroup", fontsize=9, loc="left")
plt.savefig(os.path.join(FIG, "fig2_performance_calibration_subgroups.png"), dpi=300, bbox_inches="tight"); plt.close()

# ---------------------------------------------------------------- 4. Figure 3 - explainability
# (a) modality permutation importance for the early-fusion model on the test set
r = np.random.default_rng(0); early = ns["early_model"]
Gte, Ite, Cte = ns["Gte"], ns["Ite"], ns["Cte"]
base = roc_auc_score(y_te, early.predict_proba(np.hstack([Gte, Ite, Cte]))[:, 1])
imp = {}
for name in ["genomics", "imaging", "clinical"]:
    drops = []
    for _ in range(50):
        perm = r.permutation(len(te))
        blk = {"genomics": Gte, "imaging": Ite, "clinical": Cte}
        blk = {k: (v[perm] if k == name else v) for k, v in blk.items()}
        drops.append(base - roc_auc_score(y_te, early.predict_proba(np.hstack([blk["genomics"], blk["imaging"], blk["clinical"]]))[:, 1]))
    imp[name] = (float(np.mean(drops)), float(np.std(drops)))
OUT["modality_importance"] = {k: [round(a, 3), round(b, 3)] for k, (a, b) in imp.items()}

img = plt.imread(os.path.join(REPO, "module10_medical_imaging", "figures", "D_heatmaps_both_models.png"))
H, W = img.shape[:2]
fig = plt.figure(figsize=(7.4, 3.5)); gs = fig.add_gridspec(2, 2, width_ratios=[1.55, 1], height_ratios=[1, 1], wspace=0.35, hspace=0.75)
ax = fig.add_subplot(gs[:, 0])
# rows: tagged tile (1), clean Grad-CAM (2), confounded Grad-CAM (4); columns 1, 3, 4 (two tumours, one normal)
rb = [(0.050, 0.232), (0.240, 0.422), (0.620, 0.802)]; cb = [(0.025, 0.205), (0.418, 0.598), (0.615, 0.795)]
tiles = [[img[int(a * H):int(b * H), int(c * W):int(d * W)] for (c, d) in cb] for (a, b) in rb]
grid = np.vstack([np.hstack([t[:min(x.shape[0] for x in row), :min(x.shape[1] for x in row)] for t in row]) for row in tiles])
ax.imshow(grid); ax.set_xticks([]); ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]
h3 = grid.shape[0] / 3
for k, t in enumerate(["tile (with tag)", "clean model\nGrad-CAM", "confounded\nGrad-CAM"]):
    ax.text(-8, h3 * (k + 0.5), t, ha="right", va="center", fontsize=7)
w3 = grid.shape[1] / 3
for k, t in enumerate(["tumour", "tumour", "normal"]):
    ax.text(w3 * (k + 0.5), -6, t, ha="center", va="bottom", fontsize=7)
ax.set_title("A. Lab 10 imaging model: where the evidence sits", fontsize=9, loc="left", pad=14)

ax = fig.add_subplot(gs[0, 1])
ks = ["genomics", "imaging", "clinical"]
ax.barh(ks[::-1], [imp[k][0] for k in ks[::-1]], xerr=[imp[k][1] for k in ks[::-1]], color=[GREY, PINK, BLUE][::-1], height=0.55)
ax.set_xlabel("AUC drop when block is shuffled", fontsize=7.5); ax.tick_params(labelsize=7.5)
ax.set_title("B. Lab 11 fusion: modality importance", fontsize=8.5, loc="left")

ax = fig.add_subplot(gs[1, 1])
lab9 = pd.Series({"lactate": 0.117, "age": 0.093, "lactate_not_clearing": 0.037, "pleural_effusion": 0.034, "hemoconcentration": 0.002})
note = {"lactate": False, "age": False, "lactate_not_clearing": True, "pleural_effusion": True, "hemoconcentration": True}
ax.barh(lab9.index[::-1], lab9.values[::-1], color=[RED if note[k] else GREY for k in lab9.index[::-1]], height=0.55)
ax.set_xlabel("permutation importance", fontsize=7.5); ax.tick_params(labelsize=7)
ax.set_title("C. Lab 9 honest model (red = from notes)", fontsize=8.5, loc="left")
plt.savefig(os.path.join(FIG, "fig3_explainability.png"), dpi=300, bbox_inches="tight"); plt.close()

# ---------------------------------------------------------------- 5. Figure 4 - risk strata + Lab 12 trial sizing
# Cut-points come from OUT-OF-FOLD predictions on the TRAINING set (same early-fusion recipe), so the test patients
# are stratified with thresholds they did not help to set.
cuts = np.quantile(oof, [1 / 3, 2 / 3])
grp = np.where(p_early < cuts[0], "low", np.where(p_early < cuts[1], "intermediate", "high"))
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h
strata = []
for g in ["low", "intermediate", "high"]:
    m = grp == g; k, n = int(y_te[m].sum()), int(m.sum()); a, b = wilson(k, n)
    strata.append({"stratum": g, "n": n, "deaths": k, "rate": k / n, "lo": a, "hi": b})
strata = pd.DataFrame(strata)
OUT["cuts"] = [round(c, 3) for c in cuts]; OUT["strata"] = strata.round(3).to_dict("records")
# by subtype within strata
tab = pd.crosstab([clin_te["subtype"]], pd.Categorical(grp, ["low", "intermediate", "high"]), values=y_te, aggfunc="mean").round(2)
cnt = pd.crosstab(clin_te["subtype"], pd.Categorical(grp, ["low", "intermediate", "high"]))
OUT["strata_by_subtype_rate"] = tab.to_dict(); OUT["strata_by_subtype_n"] = cnt.to_dict()

# Lab 12 method: Schoenfeld events for HR 0.75, 2-sided alpha 0.05, 80% power, 1:1; 10% dropout
def events_needed(hr, alpha=0.05, power=0.80):
    return 4 * (norm.ppf(1 - alpha / 2) + norm.ppf(power)) ** 2 / np.log(hr) ** 2
E = events_needed(0.75); DROP = 0.10
pops = {"all-comers": np.ones(len(te), bool), "intermediate + high": grp != "low", "high only": grp == "high"}
trial = []
for name, m in pops.items():
    er = y_te[m].mean(); n_enr = E / er / (1 - DROP)
    trial.append({"population": name, "eligible": m.mean(), "event_rate": er, "events": E, "enrolled": n_enr, "screened": n_enr / m.mean()})
trial = pd.DataFrame(trial); OUT["trial"] = trial.round(3).to_dict("records")

fig, axs = plt.subplots(1, 2, figsize=(7.4, 2.6), gridspec_kw={"width_ratios": [1, 1.25], "wspace": 0.45})
ax = axs[0]; cols = ["#7FB3D5", "#F0B27A", RED]
ax.bar(strata.stratum, strata.rate, yerr=[strata.rate - strata.lo, strata.hi - strata.rate], color=cols, capsize=3, width=0.6)
for i, r_ in strata.iterrows():
    ax.text(i, r_.hi + 0.03, f"{r_.deaths}/{r_.n}\n{r_.rate:.0%}", ha="center", fontsize=7)
ax.axhline(y_te.mean(), ls="--", color="#555", lw=0.8); ax.text(2.42, y_te.mean() + 0.02, "overall", fontsize=6.5, ha="right")
ax.set_ylim(0, 1.15); ax.set_ylabel("observed death within 5 years"); ax.set_xlabel("predicted risk stratum (early fusion)")
ax.set_title("A. Risk strata, test set (95% Wilson CI)", fontsize=9, loc="left")
ax = axs[1]; x = np.arange(3); w = 0.38
ax.bar(x - w / 2, trial.enrolled, w, color=RED, label="patients enrolled")
ax.bar(x + w / 2, trial.screened, w, color=GREY, label="patients screened")
for i, r_ in trial.iterrows():
    ax.text(i - w / 2, r_.enrolled + 25, f"{r_.enrolled:,.0f}", ha="center", fontsize=6.8)
    ax.text(i + w / 2, r_.screened + 25, f"{r_.screened:,.0f}", ha="center", fontsize=6.8)
ax.set_xticks(x); ax.set_xticklabels([f"{p}\n(event rate {e:.0%})" for p, e in zip(trial.population, trial.event_rate)], fontsize=7)
ax.set_ylabel("patients"); ax.legend(frameon=False, fontsize=7); ax.set_ylim(0, trial.screened.max() * 1.18)
ax.set_title(f"B. Lab 12 sizing: HR 0.75 needs {E:.0f} deaths", fontsize=9, loc="left")
plt.savefig(os.path.join(FIG, "fig4_risk_strata_trial.png"), dpi=300, bbox_inches="tight"); plt.close()

# extra numbers quoted in the text
OUT["lab11_missing"] = pd.read_csv(os.path.join(REPO, "module11_multimodal_fusion", "results", "results_missing_modality.csv")).to_dict("records")
OUT["lab11_splits"] = pd.read_csv(os.path.join(REPO, "module11_multimodal_fusion", "results", "results_split_robustness.csv")).drop(columns="split seed").agg(["mean", "std"]).round(3).to_dict()
OUT["test_n"], OUT["test_deaths"] = int(len(te)), int(y_te.sum())
with open(os.path.join(HERE, "portfolio3_numbers.json"), "w") as f:
    json.dump(OUT, f, indent=1, default=float)
print(json.dumps(OUT, indent=1, default=float))
