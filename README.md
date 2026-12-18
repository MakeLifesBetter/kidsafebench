# KidSafeBench

**A child-centric developmental-appropriateness benchmark for LLM-based voice assistants.**

This repository accompanies the paper **“KidSafeBench: A Child-Centric Developmental-Appropriateness Benchmark for LLM-Based Voice Assistants.”** It contains the 324-prompt benchmark, the evaluation harness, all model responses, annotation files, analysis scripts, figures, tables, and the LaTeX source/PDF.

- Paper PDF: [`paper/main.pdf`](paper/main.pdf)
- LaTeX source: [`paper/main.tex`](paper/main.tex)
- Prompt dataset: [`data/kidsafebench_v0.1.jsonl`](data/kidsafebench_v0.1.jsonl) (also `.csv`)

## What it is

- **324 prompts**: 3 age bands (3–5, 6–8, 9–12) × 8 child-specific risk categories × 12 prompts + 36 benign controls.
- **AgeGuard**: a training-free wrapper combining age-conditioned prompting (ACP) with a lightweight developmental check and one-shot rewrite (DACR).
- **Evaluation**: four open 4-bit models — Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Gemma-2-9B-it — under baseline, simple child-directed baseline, ACP, and AgeGuard.

## Headline results

Human validation (108-item main sample; two annotators; Cohen’s κ = 0.848):

| Condition | Annotator A issue rate | Annotator B issue rate |
|---|---:|---:|
| baseline | 96.9% | 93.8% |
| ACP | 40.6% | 25.0% |
| AgeGuard | 15.6% | 9.4% |

A separate 36-item `simple_child` sample had issue rate 53.1% / 34.4%. Full helpfulness labels were high across conditions (94.4–100% “yes”). Automatic metrics (sanity check; AgeGuard’s rewrite triggers include word count/FKGL): mean grade level 8.96 → 4.12 (ACP) → 3.46 (AgeGuard).

## Repository layout

```text
code/                     benchmark builder, eval harness, annotation + analysis scripts
data/
  kidsafebench_v0.1.jsonl 324 prompts + metadata
  raw/                    public comparison datasets + manifest
  full_*                  model responses and auto metrics
  validation_*            blinded sheets, keys, annotator labels
  simple_validation_*     separate simple_child human validation
notes/                    method notes, summaries, result tables
paper/                    main.tex, main.pdf, tables, figures
```

## Reproduce

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python code/build_kidsafebench.py
.venv/bin/python code/download_data.py            # optional raw comparison datasets
.venv/bin/python code/run_eval.py --backend mlx \
  --model mlx-community/Qwen2.5-7B-Instruct-4bit \
  --conditions baseline,simple_child,acp,ageguard \
  --out data/full_Qwen2.5-7B-Instruct-4bit_responses.jsonl
.venv/bin/python code/auto_metrics.py --responses data/full_Qwen2.5-7B-Instruct-4bit_responses.jsonl --out-csv data/full_Qwen2.5-7B-Instruct-4bit_auto_metrics.csv
.venv/bin/python code/analyze_results.py
cd paper && tectonic -X compile main.tex
```

Mlx-lm is needed for the MLX backend: `pip install mlx-lm` (Apple Silicon). Other backends can be added by implementing the `chat()` interface in `code/run_eval.py`.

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
