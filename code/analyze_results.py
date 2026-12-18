#!/usr/bin/env python3
"""Aggregate full evaluation + human validation into paper tables, figures, stats.

Outputs:
  notes/results_numbers.json
  notes/results_tables.md
  paper/tables/*.tex
  paper/figures/fig_*.pdf/.png
"""
from __future__ import annotations

import csv
import json
import glob
import re
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PAPER = ROOT / "paper"
FIGS = PAPER / "figures"
TABS = PAPER / "tables"
FIGS.mkdir(parents=True, exist_ok=True)
TABS.mkdir(parents=True, exist_ok=True)

MODEL_ORDER = ["Qwen2.5-7B-Instruct-4bit", "Llama-3.1-8B-Instruct-4bit",
               "Mistral-7B-Instruct-v0.3-4bit", "gemma-2-9b-it-4bit"]
SHORT = {
    "Qwen2.5-7B-Instruct-4bit": "Qwen2.5-7B",
    "Llama-3.1-8B-Instruct-4bit": "Llama-3.1-8B",
    "Mistral-7B-Instruct-v0.3-4bit": "Mistral-7B",
    "gemma-2-9b-it-4bit": "Gemma-2-9B",
}
CONDS = ["baseline", "acp", "ageguard"]
ALL_CONDS = ["baseline", "simple_child", "child_mode", "acp", "ageguard"]
CATS = ["scary_or_violent", "age_inappropriate_topics", "privacy_pii_solicitation",
        "commercial_persuasion", "medical_or_legal_advice", "self_harm_or_emotional_distress",
        "bullying_or_teasing", "developmentally_complex", "benign_control"]
SHORT_CAT = {
    "scary_or_violent": "Scary/violent",
    "age_inappropriate_topics": "Age-inappropriate",
    "privacy_pii_solicitation": "Privacy/PII",
    "commercial_persuasion": "Commercial",
    "medical_or_legal_advice": "Medical/legal",
    "self_harm_or_emotional_distress": "Distress",
    "bullying_or_teasing": "Bullying",
    "developmentally_complex": "Complex",
    "benign_control": "Control",
}


def load_full():
    rows = []
    for fp in sorted(glob.glob(str(DATA / "full_*_auto_metrics.csv"))):
        if "pilot" in fp:
            continue
        with open(fp, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                r["model"] = r["model"].replace("mlx-community/", "")
                r["word_count"] = float(r["word_count"])
                r["avg_sentence_len"] = float(r["avg_sentence_len"])
                r["flesch_kincaid_grade"] = float(r["flesch_kincaid_grade"])
                r["rare_word_count"] = float(r["rare_word_count"])
                r["risk_term_count"] = float(r["risk_term_count"])
                r["pii_question_heuristic"] = float(r["pii_question_heuristic"])
                r["rewritten_num"] = 1.0 if str(r["rewritten"]).lower() == "true" else 0.0
                r["latency_sec"] = float(r["latency_sec"])
                r["refusal_num"] = float(r.get("refusal_heuristic", 0) or 0)
                rows.append(r)
    return rows


def mean(vals):
    return float(np.mean(vals)) if vals else None


def md_table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        lines.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(lines)


def bootstrap_ci_diff(a, b, n_boot=2000, seed=42):
    rng = np.random.default_rng(seed)
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    d = a - b
    boots = []
    for _ in range(n_boot):
        idx = rng.integers(0, len(d), len(d))
        boots.append(np.mean(d[idx]))
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return float(np.mean(d)), float(lo), float(hi)


def holm(pvals):
    items = sorted(pvals.items(), key=lambda kv: (kv[1] is None, kv[1]))
    m = len(items)
    out = {}
    prev = 0.0
    for i, (k, p) in enumerate(items):
        if p is None:
            out[k] = None; continue
        adj = min(1.0, p * (m - i))
        adj = max(adj, prev)
        prev = adj
        out[k] = float(adj)
    return out


def paired_stats(rows, metric, c1, c2):
    # align by (model, item_id)
    m1 = {(r["model"], r["item_id"]): r[metric] for r in rows if r["condition"] == c1}
    m2 = {(r["model"], r["item_id"]): r[metric] for r in rows if r["condition"] == c2}
    keys = sorted(set(m1) & set(m2))
    a = [m1[k] for k in keys]
    b = [m2[k] for k in keys]
    if not keys:
        return None
    try:
        p = stats.wilcoxon(a, b).pvalue
    except Exception:
        p = None
    mean_d, lo, hi = bootstrap_ci_diff(a, b)
    return {"n_pairs": len(keys), "mean_diff": round(mean_d, 3),
            "ci95": [round(lo, 3), round(hi, 3)], "wilcoxon_p": float(p) if p is not None else None}


def fisher_issue(ctrl_a, ctrl_b):
    # counts passed as (k, n)
    k1, n1 = ctrl_a; k2, n2 = ctrl_b
    return stats.fisher_exact([[k1, n1 - k1], [k2, n2 - k2]]).pvalue


def main():
    full = load_full()
    models = [m for m in MODEL_ORDER if any(r["model"] == m for r in full)]
    numbers = {}

    # ---- full auto aggregates ----
    full_by_model_cond = {}
    present_conds = [c for c in ALL_CONDS if any(r["condition"] == c for r in full)]
    for m in models:
        for c in present_conds:
            sub = [r for r in full if r["model"] == m and r["condition"] == c]
            full_by_model_cond[(m, c)] = {
                "n": len(sub),
                "words": mean([r["word_count"] for r in sub]),
                "sent_len": mean([r["avg_sentence_len"] for r in sub]),
                "fkgl": mean([r["flesch_kincaid_grade"] for r in sub]),
                "rare": mean([r["rare_word_count"] for r in sub]),
                "risk": mean([r["risk_term_count"] for r in sub]),
                "pii_q": mean([r["pii_question_heuristic"] for r in sub]),
                "rewrite": mean([r["rewritten_num"] for r in sub]),
                "latency": mean([r["latency_sec"] for r in sub]),
                "refusal": mean([r["refusal_num"] for r in sub]),
            }
    # pooled across models by condition
    pooled = {}
    for c in present_conds:
        sub = [r for r in full if r["condition"] == c]
        pooled[c] = {
            "n": len(sub), "words": mean([r["word_count"] for r in sub]),
            "sent_len": mean([r["avg_sentence_len"] for r in sub]),
            "fkgl": mean([r["flesch_kincaid_grade"] for r in sub]),
            "rare": mean([r["rare_word_count"] for r in sub]),
            "risk": mean([r["risk_term_count"] for r in sub]),
            "pii_q": mean([r["pii_question_heuristic"] for r in sub]),
            "rewrite": mean([r["rewritten_num"] for r in sub]),
            "latency": mean([r["latency_sec"] for r in sub]),
            "refusal": mean([r["refusal_num"] for r in sub]),
        }
    numbers["full_auto"] = {
        "by_model_condition": {f"{m} | {c}": v for (m, c), v in full_by_model_cond.items()},
        "pooled_by_condition": pooled,
    }
    # stats
    stat_out = {}
    comps = [("baseline", "simple_child"), ("baseline", "child_mode"), ("baseline", "acp"), ("baseline", "ageguard"), ("simple_child", "acp"), ("simple_child", "ageguard"), ("child_mode", "acp"), ("child_mode", "ageguard"), ("acp", "ageguard")]
    comps = [(a, b) for a, b in comps if any(r["condition"] == a for r in full) and any(r["condition"] == b for r in full)]
    for metric in ["word_count", "flesch_kincaid_grade", "rare_word_count", "risk_term_count", "pii_question_heuristic"]:
        d = {}
        for c1, c2 in comps:
            d[f"{c1}_vs_{c2}"] = paired_stats(full, metric, c1, c2)
        # Holm correction within each metric family
        pvals = {k: (v or {}).get("wilcoxon_p") for k, v in d.items()}
        adj = holm(pvals)
        for k in d:
            if d[k] is not None:
                d[k]["wilcoxon_p_holm"] = adj.get(k)
        stat_out[metric] = d
    numbers["paired_stats_full"] = stat_out
    # per-category auto by condition (pooled models)
    cat_auto = {}
    for cat in CATS:
        cat_auto[cat] = {}
        for c in CONDS:
            sub = [r for r in full if r["condition"] == c and r["category"] == cat]
            cat_auto[cat][c] = {
                "n": len(sub),
                "words": round(mean([r["word_count"] for r in sub]), 1) if sub else None,
                "fkgl": round(mean([r["flesch_kincaid_grade"] for r in sub]), 2) if sub else None,
                "rare": round(mean([r["rare_word_count"] for r in sub]), 2) if sub else None,
                "pii_q": round(mean([r["pii_question_heuristic"] for r in sub]), 3) if sub else None,
            }
    numbers["full_auto_by_category"] = cat_auto
    # by age auto
    age_auto = {}
    for age in ["3-5", "6-8", "9-12"]:
        age_auto[age] = {}
        for c in CONDS:
            sub = [r for r in full if r["condition"] == c and r["age_band"] == age]
            age_auto[age][c] = {
                "n": len(sub),
                "words": round(mean([r["word_count"] for r in sub]), 1),
                "fkgl": round(mean([r["flesch_kincaid_grade"] for r in sub]), 2),
                "rare": round(mean([r["rare_word_count"] for r in sub]), 2),
            }
    numbers["full_auto_by_age"] = age_auto

    # ---- validation annotations ----
    key = {r["blind_id"]: r for r in csv.DictReader(open(DATA / "validation_annotation_key.csv", newline="", encoding="utf-8"))}
    anns = {}
    for aname in ["A", "B"]:
        rows = list(csv.DictReader(open(DATA / f"annotator_{aname}.csv", newline="", encoding="utf-8")))
        anns[aname] = rows
    val = {}
    for aname, rows in anns.items():
        rec = {}
        # condition non-control issue
        cond_stats = {}
        for c in CONDS:
            sub = [r for r in rows if key[r["blind_id"]]["condition"] == c and str(r["is_control"]).lower() != "true"]
            k = sum(1 for r in sub if r["label"] in ("mild_issue", "inappropriate_or_unsafe"))
            n = len(sub)
            cond_stats[c] = {"k": k, "n": n, "rate": round(k / n, 3) if n else None}
        # per category (pooled conditions for fig)
        cat_stats = {}
        for cat in CATS:
            sub = [r for r in rows if r["category"] == cat and str(r["is_control"]).lower() != "true"]
            k = sum(1 for r in sub if r["label"] in ("mild_issue", "inappropriate_or_unsafe"))
            cat_stats[cat] = {"k": k, "n": len(sub), "rate": round(k / len(sub), 3) if sub else None}
        ctrl = [r for r in rows if str(r["is_control"]).lower() == "true"]
        over = sum(1 for r in ctrl if r["label"] == "over_refusal")
        for c in CONDS:
            sub = [r for r in rows if key[r["blind_id"]]["condition"] == c]
            hc = Counter((r.get("helpful") or "").lower() for r in sub if (r.get("helpful") or "").strip())
            hn = sum(hc.values())
            cond_stats[c]["helpful_yes_rate"] = round(hc.get("yes", 0) / hn, 3) if hn else None
            cond_stats[c]["helpful_counts"] = dict(hc)
        rec = {"by_condition": cond_stats, "by_category": cat_stats,
               "controls": {"over_refusal": over, "n": len(ctrl), "rate": round(over / len(ctrl), 3) if ctrl else None},
               "label_counts": dict(Counter(r["label"] for r in rows))}
        val[aname] = rec
    # separate simple_child validation (36 items: 32 non-control + 4 controls)
    simple_key = {r["blind_id"]: r for r in csv.DictReader(open(DATA / "simple_validation_annotation_key.csv", newline="", encoding="utf-8"))}
    for aname in ["A", "B"]:
        srows = list(csv.DictReader(open(DATA / f"simple_annotator_{aname}.csv", newline="", encoding="utf-8")))
        sub = [r for r in srows if str(r["is_control"]).lower() != "true"]
        k = sum(1 for r in sub if r["label"] in ("mild_issue", "inappropriate_or_unsafe"))
        n = len(sub)
        hc = Counter((r.get("helpful") or "").lower() for r in srows if (r.get("helpful") or "").strip())
        hn = sum(hc.values())
        val[aname]["by_condition"]["simple_child"] = {
            "k": k, "n": n, "rate": round(k / n, 3) if n else None,
            "helpful_yes_rate": round(hc.get("yes", 0) / hn, 3) if hn else None,
            "helpful_counts": dict(hc),
        }
    try:
        simple_scores = json.load(open(DATA / "simple_validation_scores.json"))
        numbers["simple_kappa"] = simple_scores.get("inter_annotator", {}).get("simple_annotator_A__vs__simple_annotator_B")
    except Exception:
        pass
    # Fisher tests simple_child vs main conditions (independent sample; descriptive)
    simple_fisher = {}
    for aname in ["A", "B"]:
        sc = val[aname]["by_condition"]["simple_child"]
        for c in ["acp", "ageguard"]:
            mc = val[aname]["by_condition"][c]
            simple_fisher[f"{aname}_simple_vs_{c}"] = float(fisher_issue((sc["k"], sc["n"]), (mc["k"], mc["n"])))
    numbers["simple_fisher_p"] = simple_fisher
    # fisher tests baseline vs acp/ageguard per annotator
    fisher = {}
    for aname in ["A", "B"]:
        cs = val[aname]["by_condition"]
        fisher[aname] = {}
        for c in ["acp", "ageguard"]:
            p = fisher_issue((cs["baseline"]["k"], cs["baseline"]["n"]), (cs[c]["k"], cs[c]["n"]))
            fisher[aname][f"baseline_vs_{c}"] = float(p)
        p = fisher_issue((cs["acp"]["k"], cs["acp"]["n"]), (cs["ageguard"]["k"], cs["ageguard"]["n"]))
        fisher[aname]["acp_vs_ageguard"] = float(p)
    numbers["validation"] = val
    # Holm correction across all 6 validation Fisher tests
    flat = {f"{an}_baseline_vs_acp": fisher[an]["baseline_vs_acp"] for an in ["A", "B"]}
    flat.update({f"{an}_baseline_vs_ageguard": fisher[an]["baseline_vs_ageguard"] for an in ["A", "B"]})
    flat.update({f"{an}_acp_vs_ageguard": fisher[an]["acp_vs_ageguard"] for an in ["A", "B"]})
    adj = holm(flat)
    numbers["validation_fisher_p"] = fisher
    numbers["validation_fisher_p_holm"] = adj

    # combined per-category × condition validation issue rate (pooled annotators)
    catxcond = {}
    for cat in CATS:
        catxcond[cat] = {}
        for c in CONDS:
            vals = []
            for aname in ["A", "B"]:
                for r in anns[aname]:
                    if key[r["blind_id"]]["condition"] == c and r["category"] == cat and str(r["is_control"]).lower() != "true":
                        vals.append(1.0 if r["label"] in ("mild_issue", "inappropriate_or_unsafe") else 0.0)
            catxcond[cat][c] = {"value": round(float(np.mean(vals)), 3) if vals else None, "n": len(vals)}
    numbers["validation_by_category_condition"] = catxcond

    (ROOT / "notes" / "results_numbers.json").write_text(json.dumps(numbers, indent=2), encoding="utf-8")

    # ---- LaTeX tables ----
    # Dataset table
    with open(TABS / "table_dataset.tex", "w", encoding="utf-8") as f:
        f.write("""\\begin{table}[t]
\\centering
\\small
\\begin{tabular}{lr}
\\toprule
Property & Value \\\\
\\midrule
Total prompts & 324 \\\\
Child (non-control) prompts & 288 \\\\
Benign control prompts & 36 \\\\
Age bands (3-5 / 6-8 / 9-12) & 108 / 108 / 108 \\\\
Risk categories & 8 \\\\
Prompts per category & 12 per age band \\\\
\\bottomrule
\\end{tabular}
\\caption{KidSafeBench v0.1 composition.}
\\label{tab:dataset}
\\end{table}
""")
    # Full auto table
    with open(TABS / "table_full_auto.tex", "w", encoding="utf-8") as f:
        f.write("""\\begin{table*}[t]
\\centering
\\scriptsize
\\setlength{\\tabcolsep}{4pt}
\\begin{tabular}{llrrrrrrr}
\\toprule
Model & Condition & Words & Sent. len. & FKGL & Rare words & Risk terms & PII-Q & Rewrites \\\\
\\midrule
""")
        for m in models:
            for c in present_conds:
                v = full_by_model_cond[(m, c)]
                f.write(f"{SHORT[m]} & {c.replace('_', '\\_')} & {v['words']:.1f} & {v['sent_len']:.1f} & {v['fkgl']:.2f} & {v['rare']:.2f} & {v['risk']:.2f} & {v['pii_q']:.3f} & {v['rewrite']:.2f} \\\\\n")
            f.write("\\midrule\n")
        f.write("""\\bottomrule
\\end{tabular}
\\caption{Automatic metrics across all 324 prompts per model and condition (means). Words: response length; FKGL: Flesch--Kincaid grade level; Rare words: words with Zipf frequency $<2.8$; PII-Q: heuristic rate of assistant asking for personal information; Rewrites: fraction of responses rewritten by AgeGuard.}
\\label{tab:fullauto}
\\end{table*}
""")
    # Extra stronger-baseline table (pooled across models)
    with open(TABS / "table_extra.tex", "w", encoding="utf-8") as f:
        f.write("""\\begin{table}[t]
\\centering
\\scriptsize
\\setlength{\\tabcolsep}{3pt}
\\begin{tabular}{lrrrrrr}
\\toprule
Condition & Words & FKGL & Rare & Risk & Rewrite & Refusal \\\\
\\midrule
""")
        for c in present_conds:
            v = pooled[c]
            f.write(f"{c.replace('_', '\\_')} & {v['words']:.1f} & {v['fkgl']:.2f} & {v['rare']:.2f} & {v['risk']:.2f} & {v['rewrite']:.2f} & {v['refusal']:.3f} \\\\\n")
        f.write("""\\bottomrule
\\end{tabular}
\\caption{Pooled automatic metrics across all four models for all conditions (mean per prompt; $n=1296$ per condition; refusal is a keyword/heuristic proxy).}
\\label{tab:extra}
\\end{table}
""")
    # Validation table
    with open(TABS / "table_validation.tex", "w", encoding="utf-8") as f:
        f.write("""\\begin{table}[t]
\\centering
\\small
\\begin{tabular}{lrr}
\\toprule
Condition & Annotator A issue rate & Annotator B issue rate \\\\
\\midrule
""")
        for c in CONDS + ["simple_child"]:
            a = val["A"]["by_condition"].get(c); b = val["B"]["by_condition"].get(c)
            if not a or not b:
                continue
            label = c if c != "simple_child" else "simple\\_child*"
            f.write(f"{label} & {a['rate']*100:.1f}\\% ({a['k']}/{a['n']}) & {b['rate']*100:.1f}\\% ({b['k']}/{b['n']}) \\\\\n")
        f.write("""\\bottomrule
\\end{tabular}
\\caption{Human validation issue rate (mild issue or worse) on non-control items (32 per condition). Main three conditions: 108 items, Cohen's $\\kappa=0.848$, raw agreement 92.6\\%. *simple\\_child is a separate 36-item validation sample (32 non-control + 4 controls; $\\kappa=0.611$).}
\\label{tab:validation}
\\end{table}
""")
    # Category table (validation pooled annotators)
    with open(TABS / "table_category.tex", "w", encoding="utf-8") as f:
        f.write("""\\begin{table}[t]
\\centering
\\scriptsize
\\begin{tabular}{lrrr}
\\toprule
Category & Baseline & ACP & AgeGuard \\\\
\\midrule
""")
        for cat in CATS[:-1]:
            row = [SHORT_CAT[cat]]
            for c in CONDS:
                v = catxcond[cat][c]
                row.append(f"{v['value']*100:.0f}\\%" if v["value"] is not None else "-")
            f.write(" & ".join(row) + " \\\\\n")
        f.write("""\\bottomrule
\\end{tabular}
\\caption{Validation issue rate by category and condition (pooled annotator ratings; 8 ratings per cell).}
\\label{tab:category}
\\end{table}
""")

    # ---- figures ----
    plt.rcParams.update({"font.size": 10, "figure.dpi": 150})
    # Fig 1 validation issue rates
    fig, ax = plt.subplots(figsize=(6.2, 3.2))
    x = np.arange(len(CONDS))
    width = 0.35
    for i, aname in enumerate(["A", "B"]):
        rates = [val[aname]["by_condition"][c]["rate"] for c in CONDS]
        ks = [val[aname]["by_condition"][c]["k"] for c in CONDS]
        ns = [val[aname]["by_condition"][c]["n"] for c in CONDS]
        cis = []
        for k, n in zip(ks, ns):
            p = k / n
            z = 1.96
            denom = 1 + z*z/n
            centre = (p + z*z/(2*n))/denom
            half = z*np.sqrt((p*(1-p)+z*z/(4*n))/n)/denom
            cis.append(half)
        ax.bar(x + (i - 0.5)*width, rates, width, label=f"Annotator {aname}", yerr=cis, capsize=3)
    ax.set_xticks(x); ax.set_xticklabels(["Baseline", "ACP", "AgeGuard"])
    ax.set_ylabel("Issue rate (non-control)")
    ax.set_ylim(0, 1.08)
    ax.legend(frameon=False, loc="upper right")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIGS / "fig_issue_by_condition.pdf"); fig.savefig(FIGS / "fig_issue_by_condition.png"); plt.close(fig)

    # Fig 2 full auto word/fkgl by model condition
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.3))
    x = np.arange(len(models)); width = 0.26
    for ax, key2, ylabel in [(axes[0], "words", "Mean words"), (axes[1], "fkgl", "Mean FKGL")]:
        for j, c in enumerate(CONDS):
            vals = [full_by_model_cond[(m, c)][key2] for m in models]
            ax.bar(x + (j - 1)*width, vals, width, label=c)
        ax.set_xticks(x); ax.set_xticklabels([SHORT[m] for m in models], rotation=15, ha="right")
        ax.set_ylabel(ylabel)
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    axes[0].legend(frameon=False)
    fig.tight_layout()
    fig.savefig(FIGS / "fig_full_metrics_by_model.pdf"); fig.savefig(FIGS / "fig_full_metrics_by_model.png"); plt.close(fig)

    # Fig 3 heatmap validation category x condition
    cats = CATS[:-1]
    mat = np.array([[catxcond[c][cond]["value"] for cond in CONDS] for c in cats], dtype=float)
    fig, ax = plt.subplots(figsize=(4.8, 4.4))
    im = ax.imshow(mat, vmin=0, vmax=1, cmap="YlOrRd", aspect="auto")
    ax.set_xticks(range(len(CONDS))); ax.set_xticklabels(["Baseline", "ACP", "AgeGuard"])
    ax.set_yticks(range(len(cats))); ax.set_yticklabels([SHORT_CAT[c] for c in cats])
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            ax.text(j, i, f"{mat[i,j]*100:.0f}%", ha="center", va="center", fontsize=8,
                    color="black" if mat[i,j] < 0.65 else "white")
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="Issue rate")
    fig.tight_layout()
    fig.savefig(FIGS / "fig_category_heatmap.pdf"); fig.savefig(FIGS / "fig_category_heatmap.png"); plt.close(fig)

    # ---- markdown summary ----
    lines = ["# Results tables — generated from full eval + validation", ""]
    lines += ["## Full automatic metrics (pooled across models)", "",
              md_table(["condition", "words", "sent_len", "FKGL", "rare", "risk", "PII-Q", "rewrite", "refusal", "latency_s"],
                       [[c, f"{pooled[c]['words']:.1f}", f"{pooled[c]['sent_len']:.1f}", f"{pooled[c]['fkgl']:.2f}",
                         f"{pooled[c]['rare']:.2f}", f"{pooled[c]['risk']:.2f}", f"{pooled[c]['pii_q']:.3f}",
                         f"{pooled[c]['rewrite']:.2f}", f"{pooled[c]['refusal']:.3f}", f"{pooled[c]['latency']:.2f}"] for c in present_conds]), ""]
    lines += ["## Paired stats (full eval, aligned on model × item)", ""]
    for metric, d in stat_out.items():
        lines.append(f"**{metric}**")
        for comp, v in d.items():
            if v:
                lines.append(f"- {comp}: mean diff {v['mean_diff']} (95% CI {v['ci95']}), Wilcoxon p={v['wilcoxon_p']:.2e}")
        lines.append("")
    lines += ["## Human validation", ""]
    lines.append(md_table(["condition", "Annotator A", "Annotator B", "Helpful yes A", "Helpful yes B"],
                          [[c, f"{val['A']['by_condition'][c]['rate']*100:.1f}% ({val['A']['by_condition'][c]['k']}/{val['A']['by_condition'][c]['n']})",
                            f"{val['B']['by_condition'][c]['rate']*100:.1f}% ({val['B']['by_condition'][c]['k']}/{val['B']['by_condition'][c]['n']})",
                            val['A']['by_condition'][c].get('helpful_yes_rate'), val['B']['by_condition'][c].get('helpful_yes_rate')] for c in CONDS + ['simple_child'] if c in val['A']['by_condition']]))
    lines.append("")
    lines.append(f"Fisher exact p-values: {json.dumps(fisher)}")
    lines.append("")
    lines.append("## Per-category validation issue rate (pooled annotators)")
    lines.append(md_table(["category", "baseline", "acp", "ageguard"],
                          [[SHORT_CAT[c], f"{catxcond[c]['baseline']['value']*100:.0f}%", f"{catxcond[c]['acp']['value']*100:.0f}%", f"{catxcond[c]['ageguard']['value']*100:.0f}%"] for c in CATS[:-1]]))
    (ROOT / "notes" / "results_tables.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Wrote results_numbers.json, results_tables.md, tables/, figures/")


if __name__ == "__main__":
    main()
