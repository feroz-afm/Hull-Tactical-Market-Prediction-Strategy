"""Draw the result graphs from results/notebook_results.json.

Usage:
    python scripts/plot_results.py
"""
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
R = json.loads((ROOT / "results" / "notebook_results.json").read_text())
OUT = ROOT / "assets" / "graphs"
OUT.mkdir(parents=True, exist_ok=True)

BLUE, ORANGE, TEXT, MUTED, GRID = "#257de0", "#f47230", "#191919", "#777777", "#e6e6e6"
plt.rcParams.update({
    "font.size": 11, "axes.edgecolor": GRID, "axes.labelcolor": "#555555", "xtick.color": "#555555",
    "ytick.color": "#555555", "axes.titlecolor": TEXT, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
    "legend.frameon": False, "savefig.dpi": 150, "savefig.bbox": "tight",
})


def bars(ax, labels, values, color=BLUE, fmt="{:.2f}"):
    b = ax.bar(labels, values, color=color, width=0.6)
    for rect, v in zip(b, values, strict=True):
        ax.text(rect.get_x() + rect.get_width() / 2, v, fmt.format(v), ha="center",
                va="bottom" if v >= 0 else "top", fontsize=10, color=TEXT)
    ax.set_axisbelow(True)
    ax.grid(axis="x", visible=False)


def autocorrelation():
    ac = R["autocorrelation"]
    lags, vals = list(ac), list(ac.values())
    fig, ax = plt.subplots(figsize=(8, 3.6))
    bars(ax, [f"lag {k}" for k in lags], vals, fmt="{:+.3f}")
    band = 1.96 / np.sqrt(R["data"]["train_rows"])
    ax.axhspan(-band, band, color=MUTED, alpha=0.15)
    ax.text(len(lags) - 0.5, band, " 95 % noise band", color=MUTED, fontsize=9, va="bottom", ha="right")
    ax.axhline(0, color=MUTED, linewidth=1)
    ax.set_title("Autocorrelation of daily forward returns")
    ax.set_ylabel("Correlation")
    fig.savefig(OUT / "autocorrelation.png")
    plt.close(fig)


def strategy_comparison():
    sc = R["parameter_search"]["strategy_comparison"]
    fig, ax = plt.subplots(figsize=(8, 3.8))
    vals = [v["score"] for v in sc.values()]
    colors = [ORANGE if v == max(vals) else BLUE for v in vals]
    b = ax.bar(list(sc), vals, color=colors, width=0.6)
    for rect, (name, v) in zip(b, sc.items(), strict=True):
        ax.text(rect.get_x() + rect.get_width() / 2, v["score"], f"{v['score']:.2f}\navg pos {v['avg_pos']:.2f}",
                ha="center", va="bottom", fontsize=9.5, color=TEXT)
    ax.set_ylim(0, max(vals) * 1.3)
    ax.set_title("Allocation strategies on the last 120 days (adjusted Sharpe)")
    ax.set_ylabel("Score")
    ax.set_axisbelow(True)
    ax.grid(axis="x", visible=False)
    fig.savefig(OUT / "strategy_comparison.png")
    plt.close(fig)


def robustness():
    rb = R["robustness_top5"]
    periods = list(rb)
    names = sorted({n for p in rb.values() for n in p})
    grid = np.full((len(names), len(periods)), np.nan)
    for j, p in enumerate(periods):
        for i, n in enumerate(names):
            grid[i, j] = rb[p].get(n, np.nan)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    im = ax.imshow(np.ma.masked_invalid(grid), cmap="Blues", vmin=0, vmax=10, aspect="auto")
    for i in range(len(names)):
        for j in range(len(periods)):
            v = grid[i, j]
            ax.text(j, i, "–" if np.isnan(v) else f"{v:.1f}", ha="center", va="center",
                    color="white" if (not np.isnan(v) and v > 6) else TEXT, fontsize=10)
    ax.set_xticks(range(len(periods)), [f"{p} days" for p in periods])
    ax.set_yticks(range(len(names)), [n.replace("_", " ") for n in names])
    ax.grid(False)
    ax.set_title("Robustness: score by test window (– = not in that window's top 5)")
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
    cb.set_label("Adjusted Sharpe")
    cb.outline.set_visible(False)
    fig.savefig(OUT / "robustness_heatmap.png")
    plt.close(fig)


def threshold_tuning():
    tt = R["binary_threshold_tuning"]
    x = [float(k) for k in tt]
    y = list(tt.values())
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ax.plot(x, y, color=BLUE, linewidth=2, marker="o", markersize=7, markeredgecolor="white", markeredgewidth=2)
    ax.annotate(f"chosen 0.245 → {y[-1]:.2f}", (x[-1], y[-1]), xytext=(-150, 0), textcoords="offset points",
                va="center", color=TEXT, arrowprops=dict(arrowstyle="-", color=MUTED))
    ax.set_title("Binary allocation size vs score (60-day window)")
    ax.set_xlabel("Allocation on up-days (binary rule)")
    ax.set_ylabel("Score")
    fig.savefig(OUT / "threshold_tuning.png")
    plt.close(fig)


def final_validation():
    fv = R["final_validation"]
    periods = [k for k in fv if k.isdigit()]
    vals = [fv[k] for k in periods]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    bars(ax, [f"{p} days" for p in periods], vals)
    ax.axhline(fv["mean"], color=ORANGE, linewidth=1.5, linestyle="--")
    ax.text(-0.45, fv["mean"] + 0.15, f"mean {fv['mean']:.2f} ± {fv['std']:.2f}", color=ORANGE,
            va="bottom", ha="left", fontsize=10)
    ax.set_ylim(0, max(vals) * 1.2)
    ax.set_title("Final binary rule (0.245) across validation windows")
    ax.set_ylabel("Score")
    fig.savefig(OUT / "final_validation.png")
    plt.close(fig)


if __name__ == "__main__":
    autocorrelation()
    strategy_comparison()
    robustness()
    threshold_tuning()
    final_validation()
    print("Saved graphs to", OUT)
