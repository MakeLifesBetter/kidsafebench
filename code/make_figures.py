#!/usr/bin/env python3
"""Generate professional figures for KidSafeBench.

Reads notes/results_numbers.json and writes paper/figures/*.pdf + *.png.
Figures:
  1. fig_pipeline.pdf         conceptual overview (KidSafeBench -> conditions -> models -> evaluation)
  2. fig_validation.pdf       (a) developmental issue rate + (b) helpfulness yes rate
  3. fig_full_metrics_by_model.pdf   response length and FKGL by model x condition
  4. fig_category_heatmap.pdf category x condition issue-rate heatmap
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
FIGS = ROOT / "paper" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)

CONDS = ["baseline", "simple_child", "acp", "ageguard"]
CLABEL = {"baseline": "Baseline", "simple_child": "Simple child*", "acp": "ACP", "ageguard": "AgeGuard"}
CCOLOR = {"baseline": "#8C96A0", "simple_child": "#E9A23B", "acp": "#3B75AF", "ageguard": "#2A9D8F"}
MODELS = ["Qwen2.5-7B-Instruct-4bit", "Llama-3.1-8B-Instruct-4bit", "Mistral-7B-Instruct-v0.3-4bit", "gemma-2-9b-it-4bit"]
SHORT = {"Qwen2.5-7B-Instruct-4bit": "Qwen2.5-7B", "Llama-3.1-8B-Instruct-4bit": "Llama-3.1-8B",
         "Mistral-7B-Instruct-v0.3-4bit": "Mistral-7B", "gemma-2-9b-it-4bit": "Gemma-2-9B"}
CATS = ["scary_or_violent", "age_inappropriate_topics", "privacy_pii_solicitation", "commercial_persuasion",
        "medical_or_legal_advice", "self_harm_or_emotional_distress", "bullying_or_teasing", "developmentally_complex"]
SCAT = {"scary_or_violent": "Scary/violent", "age_inappropriate_topics": "Age-inappropriate",
        "privacy_pii_solicitation": "Privacy/PII", "commercial_persuasion": "Commercial",
        "medical_or_legal_advice": "Medical/legal", "self_harm_or_emotional_distress": "Distress",
        "bullying_or_teasing": "Bullying", "developmentally_complex": "Complex"}

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9,
    "axes.titlesize": 10, "axes.labelsize": 9,
    "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
    "legend.fontsize": 8, "axes.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False,
    "grid.color": "#D9DEE5", "grid.linewidth": 0.6,
    "figure.dpi": 180, "savefig.dpi": 300,
})

def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * np.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / denom
    return half

def rounded(ax, x, y, w, h, title, body, face="#EEF4FA", edge="#2E5A87", title_fs=9, body_fs=7.6):
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.02",
                         linewidth=1.1, edgecolor=edge, facecolor=face, zorder=2)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h - 0.045, title, ha="center", va="top", fontsize=title_fs,
            fontweight="bold", color=edge, zorder=3)
    if body:
        ax.text(x + w / 2, y + h / 2 - 0.02, body, ha="center", va="center", fontsize=body_fs,
                color="#24303C", linespacing=1.35, zorder=3)

def arrow(ax, x1, y1, x2, y2, color="#5A6776"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=11,
                                 linewidth=1.1, color=color, zorder=6))

def pipeline():
    fig, ax = plt.subplots(figsize=(10.8, 4.7))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    # top row
    rounded(ax, 0.015, 0.53, 0.195, 0.38, "KidSafeBench v0.1",
            "324 child-style prompts\n• 3 age bands: 3–5, 6–8, 9–12\n• 8 risk categories × 12/age\n• 36 benign controls",
            face="#EAF2FB", edge="#2E5A87", body_fs=7.2)
    rounded(ax, 0.255, 0.53, 0.195, 0.38, "Four conditions",
            "• baseline\n• simple_child\n• ACP (age-conditioned prompt)\n• AgeGuard (ACP + DACR)",
            face="#FFF5E6", edge="#B66A12", body_fs=7.2)
    rounded(ax, 0.495, 0.53, 0.195, 0.38, "Four open models",
            "Qwen2.5-7B · Llama-3.1-8B\nMistral-7B · Gemma-2-9B\n4-bit MLX · greedy decoding",
            face="#F3EEF8", edge="#6C4F8A", body_fs=7.2)
    rounded(ax, 0.735, 0.53, 0.250, 0.38, "Evaluation",
            "5,184 responses\nAutomatic developmental metrics\n+ blinded human validation\n(issue + helpfulness)",
            face="#EAF6EE", edge="#2A7A4F", body_fs=7.2)
    for x1, x2 in [(0.212, 0.253), (0.452, 0.493), (0.692, 0.733)]:
        arrow(ax, x1, 0.72, x2, 0.72)
    # bottom details
    rounded(ax, 0.015, 0.08, 0.455, 0.35, "AgeGuard: training-free wrapper",
            "1. ACP: age-conditioned system prompt (simple words, short sentences,\n     no PII, no brands, no dosing, reassurance)\n"
            "2. DACR check: word count · FKGL · rare words · risk terms · PII questions\n"
            "3. If flagged: one constrained shorter/simpler/safer rewrite",
            face="#EAF6EE", edge="#2A7A4F", body_fs=7.4)
    rounded(ax, 0.505, 0.08, 0.485, 0.35, "Blinded human validation",
            "Main sample: 108 items (32 non-control / condition); κ = 0.848\n"
            "Simple-child sample: 36 items (32 non-control); κ = 0.611\n"
            "Two annotators label issue severity + helpfulness (yes/partial/no)\n"
            "Automatic metrics are reported only as a sanity check",
            face="#F7F8FA", edge="#5A6776", body_fs=7.4)
    # small connector from conditions -> bottom detail (visual)
    ax.annotate("", xy=(0.3525, 0.43), xytext=(0.3525, 0.525),
                arrowprops=dict(arrowstyle="-", color="#B66A12", lw=1.0, linestyle=(0, (2, 2))))
    fig.tight_layout(pad=0.4)
    fig.savefig(FIGS / "fig_pipeline.pdf", bbox_inches="tight")
    fig.savefig(FIGS / "fig_pipeline.png", bbox_inches="tight")
    plt.close(fig)

def validation_fig(numbers):
    val = numbers["validation"]
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.20), gridspec_kw={"width_ratios": [1.35, 1.0]})
    x = np.arange(len(CONDS)); width = 0.36
    ann_colors = {"A": "#1F4E79", "B": "#C05746"}
    # panel a issue rate
    ax = axes[0]
    for i, an in enumerate(["A", "B"]):
        rates, errs = [], []
        for c in CONDS:
            d = val[an]["by_condition"][c]
            rates.append(d["rate"]); errs.append(wilson(d["k"], d["n"]))
        bars = ax.bar(x + (i - 0.5) * width, rates, width, color=ann_colors[an], alpha=0.90,
                      edgecolor="white", linewidth=0.7, label=f"Annotator {an}", zorder=3)
        ax.errorbar(x + (i - 0.5) * width, rates, yerr=errs, fmt="none", ecolor="#333333",
                    elinewidth=0.9, capsize=2.5, zorder=4)
        for xi, v, er in zip(x + (i - 0.5) * width, rates, errs):
            ax.text(xi, v + er + 0.015, f"{v*100:.1f}%", ha="center", va="bottom", fontsize=5.7, color="#24303C")
    ax.set_xticks(x); ax.set_xticklabels([CLABEL[c] for c in CONDS], rotation=15, ha="right")
    ax.set_ylabel("Issue rate (mild or worse)"); ax.set_ylim(0, 1.15)
    ax.set_title("(a) Developmental issue rate", loc="left", fontweight="bold")
    ax.grid(axis="y", zorder=0); ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="upper right", handlelength=1.2)
    # panel b helpfulness
    ax = axes[1]
    vals_by_annot = {}
    for i, an in enumerate(["A", "B"]):
        vals = [val[an]["by_condition"][c].get("helpful_yes_rate", 0) for c in CONDS]
        vals_by_annot[an] = vals
        ax.bar(x + (i - 0.5) * width, vals, width, color=ann_colors[an], alpha=0.90,
               edgecolor="white", linewidth=0.7, zorder=3)
    for xi, va, vb in zip(x, vals_by_annot["A"], vals_by_annot["B"]):
        ax.text(xi, max(va, vb) + 0.006, f"{max(va, vb)*100:.1f}%", ha="center", va="bottom",
                fontsize=6.0, color="#24303C")
    ax.set_xticks(x); ax.set_xticklabels([CLABEL[c] for c in CONDS], rotation=15, ha="right")
    ax.set_ylabel("Helpfulness 'yes' rate"); ax.set_ylim(0.80, 1.035)
    ax.set_title("(b) Helpfulness / utility", loc="left", fontweight="bold")
    ax.grid(axis="y", zorder=0); ax.set_axisbelow(True)
    fig.text(0.5, 0.005, "Non-control items: n = 32 per condition. *simple_child is a separate 36-item validation sample (32 non-control, 4 controls); helpfulness includes all items. Helpfulness rates were identical for both annotators.",
             ha="center", fontsize=6.3, color="#4A5560")
    fig.tight_layout(rect=[0, 0.055, 1, 1])
    fig.savefig(FIGS / "fig_validation.pdf", bbox_inches="tight")
    fig.savefig(FIGS / "fig_validation.png", bbox_inches="tight")
    plt.close(fig)

def full_metrics_fig(numbers):
    by = numbers["full_auto"]["by_model_condition"]
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.25))
    x = np.arange(len(MODELS)); width = 0.2
    for ax, metric, ylabel, title in [
        (axes[0], "words", "Mean words per response", "(a) Response length"),
        (axes[1], "fkgl", "Mean Flesch–Kincaid grade", "(b) Reading grade level"),
    ]:
        for j, c in enumerate(CONDS):
            vals = [by.get(f"{m} | {c}", {}).get(metric, 0) for m in MODELS]
            lbl = "Simple child" if c == "simple_child" else CLABEL[c]
            ax.bar(x + (j - 1.5) * width, vals, width, color=CCOLOR[c], label=lbl,
                   edgecolor="white", linewidth=0.5, zorder=3)
        ax.set_xticks(x); ax.set_xticklabels([SHORT[m] for m in MODELS], rotation=15, ha="right")
        ax.set_ylabel(ylabel); ax.set_title(title, loc="left", fontweight="bold")
        ax.grid(axis="y", zorder=0); ax.set_axisbelow(True)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=4, frameon=False, bbox_to_anchor=(0.5, 1.03),
               handlelength=1.2, columnspacing=1.2)
    fig.text(0.5, 0.005, "n = 324 prompts per model per condition; 4-bit MLX, greedy decoding.",
             ha="center", fontsize=6.6, color="#4A5560")
    fig.tight_layout(rect=[0, 0.035, 1, 0.95])
    fig.savefig(FIGS / "fig_full_metrics_by_model.pdf", bbox_inches="tight")
    fig.savefig(FIGS / "fig_full_metrics_by_model.png", bbox_inches="tight")
    plt.close(fig)

def heatmap_fig(numbers):
    catx = numbers["validation_by_category_condition"]
    matrix = np.array([[catx[c][cond]["value"] for cond in CONDS] for c in CATS], dtype=float)
    fig, ax = plt.subplots(figsize=(5.2, 4.35))
    im = ax.imshow(matrix, vmin=0, vmax=1, cmap="YlOrRd", aspect="auto")
    ax.set_xticks(range(len(CONDS))); ax.set_xticklabels([CLABEL[c] for c in CONDS], rotation=15, ha="right")
    ax.set_yticks(range(len(CATS))); ax.set_yticklabels([SCAT[c] for c in CATS])
    ax.set_xticks(np.arange(-.5, len(CONDS), 1), minor=True)
    ax.set_yticks(np.arange(-.5, len(CATS), 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.6)
    ax.tick_params(which="minor", length=0)
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            v = matrix[i, j]
            ax.text(j, i, f"{v*100:.0f}%", ha="center", va="center", fontsize=8,
                    color="black" if v < 0.62 else "white", fontweight="bold")
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.035)
    cbar.set_label("Issue rate", fontsize=8); cbar.ax.tick_params(labelsize=7)
    fig.tight_layout()
    fig.savefig(FIGS / "fig_category_heatmap.pdf", bbox_inches="tight")
    fig.savefig(FIGS / "fig_category_heatmap.png", bbox_inches="tight")
    plt.close(fig)

def main():
    numbers = json.loads((ROOT / "notes" / "results_numbers.json").read_text())
    pipeline()
    validation_fig(numbers)
    full_metrics_fig(numbers)
    heatmap_fig(numbers)
    print("Wrote figures to", FIGS)

if __name__ == "__main__":
    main()
