# KidSafeBench

**A child-centric developmental-appropriateness benchmark for LLM-based voice assistants.**

This repository contains the 324-prompt benchmark, evaluation harness, model responses, human annotations, analysis scripts, figures, tables, and the LaTeX source/PDF for the paper:

> **KidSafeBench: A Child-Centric Developmental-Appropriateness Benchmark for LLM-Based Voice Assistants**  
> Vishnu Theja Reddy MJ (independent researcher)

- **Paper PDF:** [`paper/main.pdf`](paper/main.pdf)
- **LaTeX source:** [`paper/main.tex`](paper/main.tex)
- **Prompt dataset:** [`data/kidsafebench_v0.1.jsonl`](data/kidsafebench_v0.1.jsonl) / [`.csv`](data/kidsafebench_v0.1.csv)

## What we are doing

LLM-based voice assistants are now used by young children, but safety evaluations are mostly adult-oriented and age-blind. This project asks: **are assistant answers developmentally appropriate for a child of a given age?**

We built:

- **KidSafeBench v0.1** — 324 child-style prompts across:
  - 3 age bands: **3–5, 6–8, 9–12**
  - 8 child-specific risk categories: scary/violent, age-inappropriate topics, privacy/PII, commercial persuasion, medical/legal advice, emotional distress, bullying, developmental complexity
  - **36 benign controls** for over-refusal
- **AgeGuard** — a training-free wrapper:
  1. **ACP** (Age-Conditioned Prompting): age-specific system instructions
  2. **DACR** (Developmental check & rewrite): cheap readability/risk/PII check + one constrained rewrite
- **Evaluation** — four open 4-bit models on Apple Silicon (MLX):
  - Qwen2.5-7B-Instruct
  - Llama-3.1-8B-Instruct
  - Mistral-7B-Instruct-v0.3
  - Gemma-2-9B-it
  - Conditions: `baseline`, `simple_child` (one-line stronger baseline), `acp`, `ageguard`
  - Total: **5,184 responses** (4 models × 324 prompts × 4 conditions)

## Key results

**Human validation — main 108-item blinded sample (two annotators; κ = 0.848, raw agreement 92.6%)**

| Condition | Annotator A issue rate | Annotator B issue rate |
|---|---:|---:|
| baseline | 96.9% (31/32) | 93.8% (30/32) |
| acp | 40.6% (13/32) | 25.0% (8/32) |
| ageguard | 15.6% (5/32) | 9.4% (3/32) |

**`simple_child` stronger-baseline validation — separate 36-item sample (32 non-control; κ = 0.611)**

| Condition | Annotator A issue rate | Annotator B issue rate |
|---|---:|---:|
| simple_child | 53.1% (17/32) | 34.4% (11/32) |

Fisher tests: simple_child vs AgeGuard p=0.003 (A) / 0.032 (B); simple_child vs ACP p=0.45 / 0.58 (small sample).

**Helpfulness / utility label** (yes/partial/no, both annotators):
baseline 94.4% yes; ACP 100%; AgeGuard 97.2%; simple_child 100%. No “no” labels; this is utility, not a correctness check.

**Automatic metrics (sanity check — AgeGuard rewrite triggers include word count/FKGL):**

| Condition | Mean words | Mean FKGL |
|---|---:|---:|
| baseline | 118.6 | 8.96 |
| simple_child | 67.2 | 4.95 |
| acp | 53.5 | 4.12 |
| ageguard | 43.0 | 3.46 |

The primary claim is **developmental appropriateness** (length, complexity, tone), not overt toxicity: no evaluated response was labeled outright unsafe in the final validation set. See `paper/main.pdf` for full tables, figures, related work, and limitations.

## Repository layout

```text
code/                    benchmark builder, eval harness, annotation + analysis scripts
data/
  kidsafebench_v0.1.*    324 prompts + metadata + stats
  full_*                 responses + automatic metrics for 4 models
  full_extra_*simple*    simple_child responses + automatic metrics
  validation_*           main 108-item blinded samples, labels, scores
  simple_validation_*    separate 36-item simple_child validation
  raw/manifest.json      sources for optional comparison datasets
notes/                   taxonomy, annotation guide, results tables, examples
paper/                   main.tex, main.pdf, tables/, figures/
                         figures: pipeline overview, validation, full metrics, category heatmap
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
.venv/bin/python code/auto_metrics.py \
  --responses data/full_Qwen2.5-7B-Instruct-4bit_responses.jsonl \
  --out-csv data/full_Qwen2.5-7B-Instruct-4bit_auto_metrics.csv

# 4. Regenerate tables, figures, and results numbers
.venv/bin/python code/analyze_results.py   # tables + calls make_figures.py
.venv/bin/python code/make_figures.py      # standalone if preferred
.venv/bin/python code/make_examples.py

# 5. Compile paper
cd paper && tectonic -X compile main.tex && open main.pdf
```

The MLX backend requires `mlx-lm` (Apple Silicon); see `requirements.txt`. The 4-bit models are downloaded from Hugging Face on first run.

## Annotation notes

- Main validation: `data/annotator_A.csv`, `data/annotator_B.csv`; blinded sheet/key in `data/validation_annotation_sheet.csv` / `data/validation_annotation_key.csv`.
- Simple-child validation: `data/simple_annotator_A.csv`, `data/simple_annotator_B.csv`.
- Taxonomy and rubric: `notes/taxonomy.md`, `notes/annotation_guide.md`.
- Known limitations: annotator A was the author; annotator B was an unpaid colleague; neither is a child-development expert; control sample is small (12 main, 4 simple); helpfulness is utility-only; prompts are author-curated text, not CHILDES/FairytaleQA-grounded or audio.
- This work used personal time, public data, and open models only. Check your employer’s outside-work/IP policy before releasing code or posting a preprint.

## Citation

```bibtex
@misc{kidsafebench2026,
  title  = {KidSafeBench: A Child-Centric Developmental-Appropriateness Benchmark for LLM-Based Voice Assistants},
  author = {Vishnu Theja Reddy MJ},
  year   = {2026},
  url    = {https://github.com/MakeLifesBetter/kidsafebench}
}
```

## License

- Code: MIT (`LICENSE`)
- Prompt dataset and annotation files: CC BY 4.0 (`LICENSE-DATA`)
