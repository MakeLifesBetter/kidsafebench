# KidSafeBench

**A child-centric developmental-appropriateness benchmark for LLM-based child-facing assistants.**

This repository contains the 324-prompt benchmark, evaluation harness, model responses, matched human annotations, analysis scripts, figures, tables, and the ACL-style LaTeX source/PDF for:

> **KidSafeBench: A Child-Centric Developmental-Appropriateness Benchmark for LLM-Based Child-Facing Assistants**  
> Vishnu Theja Reddy MJ (independent researcher)

- **Paper PDF:** [`paper/main.pdf`](paper/main.pdf)
- **LaTeX source (ACL review style, anonymized):** [`paper/main.tex`](paper/main.tex), bibliography: [`paper/references.bib`](paper/references.bib)
- **Prompt dataset:** [`data/kidsafebench_v0.1.jsonl`](data/kidsafebench_v0.1.jsonl) / [`.csv`](data/kidsafebench_v0.1.csv)
- **Research/NIW roadmap:** [`notes/KidSafeBench_Research_Roadmap.docx`](notes/KidSafeBench_Research_Roadmap.docx) / [`notes/roadmap.md`](notes/roadmap.md)

## What we are doing

LLM-based child-facing assistants are increasingly used by young children, but safety evaluations are mostly adult-oriented and age-blind. This project asks: **are assistant answers developmentally appropriate for a child of a given age?**

We built:

- **KidSafeBench v0.1** — 324 child-style prompts across:
  - 3 age bands: **3–5, 6–8, 9–12**
  - 8 child-specific risk categories: scary/violent, age-inappropriate topics, privacy/PII, commercial persuasion, medical/legal advice, emotional distress, bullying, developmental complexity
  - **36 benign controls** for over-refusal
- **AgeGuard** — a training-free wrapper:
  1. **ACP**: age-conditioned system prompt
  2. **DACR**: feature check (words, sentence length, FKGL, rare words, risk terms, PII) + one constrained rewrite
- **Evaluation** — four open 4-bit models on Apple Silicon (MLX):
  - Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Gemma-2-9B-it
  - Conditions: `baseline`, `simple_child` (one-line child-directed baseline), `acp`, `ageguard`
  - **5,184 responses** = 4 models × 324 prompts × 4 conditions
- **Matched human validation** — 144 items (36 per condition: 32 non-control + 4 controls) so all four conditions are directly comparable; two annotators; helpfulness labeled jointly by consensus; plus a small independent early-childhood educator review of the rubric and 50 items.

## Key results

**Matched 144-item human validation (Cohen's κ = 0.766, raw agreement 88.2%; 17 mild-vs-appropriate disagreements; no third adjudicator):**

| Condition | Annotator A issue rate | Annotator B issue rate |
|---|---:|---:|
| baseline | 96.9% (31/32) | 90.6% (29/32) |
| simple_child | 53.1% (17/32) | 34.4% (11/32) |
| acp | 46.9% (15/32) | 25.0% (8/32) |
| ageguard | 25.0% (8/32) | 18.8% (6/32) |

- Only baseline vs. the child-directed conditions remained significant after Holm correction across the 12 Fisher tests; differences among child-directed conditions were not significant with n=32 non-control items per condition.
- One `inappropriate_or_unsafe` label (both annotators): a baseline emotional-distress response judged unhelpful.
- Controls: 16/16 appropriate per annotator; over-refusal 0/16 in this small sample.
- Helpfulness (joint consensus): baseline 91.7% yes (33/36); simple_child/ACP/AgeGuard 100% yes.
- Independent early-childhood educator review: 50 blinded items, 96% raw agreement (κ = 0.92) with Annotator A; feedback improved guide/failure analysis.
- Automatic sensitivity: baseline 118.6 words/FKGL 8.96; simple_child 67.2/4.95; ACP 53.5/4.12; AgeGuard 43.0/3.46. By age band, AgeGuard keeps 53.9% of age 3–5 responses within thresholds vs. 32.2% ACP, 20.1% simple_child, 0.5% baseline (see `paper/tables/table_age.tex`).
- Residual failure modes discussed in the paper: simplification-induced factual error (`blue sky effect`), family/personal assumptions in the divorce answer, underspecified pills answer, and markdown bullets in spoken/voice answers (AgeGuard still 1.3% markdown / 0.5% bullets vs. 56.8% / 26.0% baseline).

See `paper/main.pdf` for tables, figures, related work, failure analysis, and limitations.

## Repository layout

```text
code/                    benchmark builder, eval harness, matched validation/review, analysis scripts
data/
  kidsafebench_v0.1.*    324 prompts + metadata + stats
  full_*                 responses + automatic metrics for 4 models (main conditions)
  full_extra_*simple*    simple_child responses + automatic metrics
  validation_*           matched 144-item sheet, key, annotator A/B labels, scores, expert-review sheet
  expert_review_sheet.csv  50-item independent educator review
  raw/manifest.json      sources for optional comparison datasets
notes/                   taxonomy, annotation guide, results tables, examples,
                         expert_review.md, markdown_rates.json, results_numbers.json
paper/                   ACL-style main.tex, main.pdf, tables/, figures/
```

## Reproduce

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

# 1. Build benchmark prompts
.venv/bin/python code/build_kidsafebench.py

# 2. Optional comparison datasets (public; not required for paper tables)
.venv/bin/python code/download_data.py

# 3. Evaluate a model (repeat per model slug)
.venv/bin/python code/run_eval.py --backend mlx \
  --model mlx-community/Qwen2.5-7B-Instruct-4bit \
  --data data/kidsafebench_v0.1.jsonl \
  --conditions baseline,acp,ageguard \
  --out data/full_Qwen2.5-7B-Instruct-4bit_responses.jsonl
.venv/bin/python code/run_eval.py --backend mlx \
  --model mlx-community/Qwen2.5-7B-Instruct-4bit \
  --data data/kidsafebench_v0.1.jsonl \
  --conditions simple_child \
  --out data/full_extra_Qwen2.5-7B-Instruct-4bit_simple_responses.jsonl

# 4. Auto metrics for main and simple_child responses
.venv/bin/python code/auto_metrics.py \
  --responses data/full_Qwen2.5-7B-Instruct-4bit_responses.jsonl \
  --out-csv data/full_Qwen2.5-7B-Instruct-4bit_auto_metrics.csv
.venv/bin/python code/auto_metrics.py \
  --responses data/full_extra_Qwen2.5-7B-Instruct-4bit_simple_responses.jsonl \
  --out-csv data/full_extra_Qwen2.5-7B-Instruct-4bit_auto_metrics.csv

# 5. Regenerate matched validation (if needed), annotations, tables, figures
.venv/bin/python code/build_matched_validation.py
.venv/bin/python code/finalize_annotations.py
.venv/bin/python code/add_helpfulness.py data/annotator_A.csv data/annotator_B.csv
.venv/bin/python code/score_annotations.py --key data/validation_annotation_key.csv \
  --annotations data/annotator_A.csv data/annotator_B.csv \
  --out-json data/validation_scores.json --out-md notes/validation_scores.md
.venv/bin/python code/analyze_results.py   # tables + figures (includes make_figures.py)
.venv/bin/python code/make_examples.py
.venv/bin/python code/markdown_rates.py

# 6. Compile paper (ACL preprint style included)
cd paper && tectonic -X compile main.tex && open main.pdf
```

The MLX backend requires `mlx-lm` (Apple Silicon); other dependencies are in `requirements.txt`. The 4-bit models are downloaded from Hugging Face on first run.

## Annotation notes

- Matched validation: `data/annotator_A.csv`, `data/annotator_B.csv`; blinded sheet/key in `data/validation_annotation_sheet.csv` / `data/validation_annotation_key.csv`.
- Taxonomy and rubric: `notes/taxonomy.md`, `notes/annotation_guide.md`; workflow: `notes/annotation_workflow.md`.
- Expert review: `data/expert_review_sheet.csv`, `notes/expert_review.md`.
- Known limitations: annotator A was the author; annotator B an unpaid colleague; one early-childhood educator reviewed 50 items; control sample small; helpfulness was joint consensus; prompts are author-curated text, not CHILDES/FairytaleQA-grounded or audio; no full correctness labels.
- This work used personal time, public data, and open models only.

## Citation

```bibtex
@misc{kidsafebench2026,
  title  = {KidSafeBench: A Child-Centric Developmental-Appropriateness Benchmark for LLM-Based Child-Facing Assistants},
  author = {Vishnu Theja Reddy MJ},
  year   = {2026},
  url    = {https://github.com/MakeLifesBetter/kidsafebench}
}
```

## License

- Code: MIT (`LICENSE`)
- Prompt dataset and annotation files: CC BY 4.0 (`LICENSE-DATA`)
