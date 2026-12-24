"""Generate all final figures for B5 from the result CSV files (no manual editing).

Usage:  python scripts/make_figures.py [--results results] [--out figures]
Reads:  results/results_v1.csv, results/ablation_size.csv, results/ablation_bits.csv, results/ablation_window.csv
Writes: figures/fig1_main_accuracy_vs_k.png, fig2_model_size.png, fig3_bit_width.png, fig4_window_length.png, fig5_per_subject.png
"""
import argparse, os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ap = argparse.ArgumentParser()
ap.add_argument("--results", default="results")
ap.add_argument("--out", default="figures")
args = ap.parse_args()
os.makedirs(args.out, exist_ok=True)

plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.alpha": 0.25})
C = {"scratch": "#444444", "raw": "#d95f02", "norm": "#1b6ca8", "src": "#7fb3d5"}

def load(name): return pd.read_csv(os.path.join(args.results, name))

def mean_std(df, keys):
    """accuracy: mean over subjects per seed, then mean and std over seeds"""
    a = df[df.metric == "accuracy"]
    ps = a.groupby(keys + ["seed"]).value.mean().reset_index()
    return ps.groupby(keys).value.agg(["mean", "std"]).fillna(0)

# ---- Figure 1: main result (experiment 2, 5 seeds)
v1 = load("results_v1.csv")
e2 = v1[v1.task == "B5_exp2"]
ms = mean_std(e2, ["model", "norm", "k"])
raw0 = v1[(v1.task == "B5_main1") & (v1.model == "RF_source_only") & (v1.norm == "raw")]
raw0 = mean_std(raw0, ["k"]).loc[0, "mean"]
fig, ax = plt.subplots(figsize=(6.8, 4.2))
ax.axhline(raw0, color="gray", ls="--", lw=1.1, label=f"source only, raw ({raw0:.3f})")
for (model, norm), label, col in [(("RF_scratch", "raw"), "scratch (k windows only)", C["scratch"]),
                                  (("RF_source+cal", "raw"), "source + k windows, raw", C["raw"]),
                                  (("RF_source+cal", "subject_k"), "source + k windows, per-subject norm.", C["norm"]),
                                  (("RF_source_only", "subject_k"), "source only, per-subject norm.", C["src"])]:
    t = ms.loc[(model, norm)]
    ax.errorbar(t.index, t["mean"], yerr=t["std"], marker="o", capsize=3, lw=2, color=col, label=label)
ax.set_xlabel("calibration windows per gesture (k)"); ax.set_ylabel("accuracy (12 gestures, chance 0.083)")
ax.set_xticks([1, 3, 5, 10]); ax.legend(fontsize=8, frameon=False, loc="upper left"); ax.set_ylim(0.2, 0.62)
ax.set_title("Few-shot calibration, leave-one-subject-out (Random Forest, 5 seeds)")
fig.tight_layout(); fig.savefig(os.path.join(args.out, "fig1_main_accuracy_vs_k.png"), dpi=200); plt.close(fig)

# ---- Figure 2: model size vs accuracy (ablation A)
size = load("ablation_size.csv")
acc = mean_std(size[size.model == "RF_source+cal"], ["setting", "k"])
nodes = (size[(size.metric == "n_nodes") & (size.model == "RF_source+cal")].groupby(["setting", "k"]).value.mean())
fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.0), sharey=True)
for ax, k in zip(axes, [5, 10]):
    for setting in acc.index.get_level_values(0).unique():
        depth = setting.split("_depth")[1]
        col = {"6": "#1b6ca8", "8": "#2ca02c", "none": "#d62728"}[depth]
        ax.scatter(nodes.loc[(setting, k)], acc.loc[(setting, k), "mean"], color=col, s=34)
    ax.set_xscale("log"); ax.set_xlabel("model size, tree nodes (log scale)"); ax.set_title(f"k = {k} windows per gesture")
axes[0].set_ylabel("accuracy (source + k windows)")
for col, lab in [("#1b6ca8", "max depth 6"), ("#2ca02c", "max depth 8"), ("#d62728", "no depth limit")]:
    axes[1].scatter([], [], color=col, label=lab)
axes[1].legend(frameon=False, fontsize=8, loc="lower right")
fig.suptitle("Model size vs accuracy: depth-limited forests are much smaller (points: 5 to 60 trees)", fontsize=10)
fig.tight_layout(); fig.savefig(os.path.join(args.out, "fig2_model_size.png"), dpi=200); plt.close(fig)

# ---- Figure 3: bit-width (ablation B)
bits = load("ablation_bits.csv")
order = ["float", "8bit", "6bit", "4bit"]
t = mean_std(bits[bits.model == "RF_source+cal"], ["setting", "k"])
fig, ax = plt.subplots(figsize=(6.2, 3.8))
for k, col in zip([1, 5, 10], ["#7fb3d5", "#1b6ca8", "#08306b"]):
    m = [t.loc[(s, k), "mean"] for s in order]; sd = [t.loc[(s, k), "std"] for s in order]
    ax.errorbar(range(len(order)), m, yerr=sd, marker="o", capsize=3, color=col, label=f"k = {k}")
ax.set_xticks(range(len(order))); ax.set_xticklabels(order); ax.set_xlabel("feature precision"); ax.set_ylabel("accuracy (source + k windows)")
ax.legend(frameon=False, fontsize=8); ax.set_title("Feature quantization (simulated, 5 seeds)")
fig.tight_layout(); fig.savefig(os.path.join(args.out, "fig3_bit_width.png"), dpi=200); plt.close(fig)

# ---- Figure 4: window length (ablation C)
win = load("ablation_window.csv")
order = ["100ms", "200ms", "400ms"]
t = mean_std(win, ["model", "setting", "k"])
fig, axes = plt.subplots(1, 3, figsize=(10, 3.6), sharey=True)
for ax, k in zip(axes, [1, 5, 10]):
    for model, label, col in [("RF_scratch", "scratch", C["scratch"]), ("RF_source+cal", "source + k windows", C["norm"])]:
        m = [t.loc[(model, s, k), "mean"] for s in order]; sd = [t.loc[(model, s, k), "std"] for s in order]
        ax.errorbar(range(3), m, yerr=sd, marker="o", capsize=3, color=col, label=label)
    ax.set_xticks(range(3)); ax.set_xticklabels(order); ax.set_title(f"k = {k}"); ax.set_xlabel("window length")
axes[0].set_ylabel("accuracy"); axes[0].legend(frameon=False, fontsize=8)
fig.suptitle("Window length: longer windows are more accurate (same method order in the means at each k)", fontsize=10)
fig.tight_layout(); fig.savefig(os.path.join(args.out, "fig4_window_length.png"), dpi=200); plt.close(fig)

# ---- Figure 5: per subject (experiment 2, k = 5)
a = e2[(e2.metric == "accuracy") & (e2.k == 5)]
ps = a.groupby(["model", "norm", "subject"]).value.mean().reset_index()
def pick(model, norm): return ps[(ps.model == model) & (ps.norm == norm)].set_index("subject").value
tab = pd.DataFrame({"scratch": pick("RF_scratch", "raw"), "source + k windows (norm.)": pick("RF_source+cal", "subject_k")})
fig, ax = plt.subplots(figsize=(7.2, 3.6))
tab.plot(kind="bar", ax=ax, color=[C["scratch"], C["norm"]], width=0.75)
ax.set_xlabel("held-out subject"); ax.set_ylabel("accuracy"); ax.set_title("Per-subject accuracy at k = 5"); ax.legend(frameon=False, fontsize=8)
plt.xticks(rotation=0); fig.tight_layout(); fig.savefig(os.path.join(args.out, "fig5_per_subject.png"), dpi=200); plt.close(fig)

print("saved 5 figures to", args.out)
