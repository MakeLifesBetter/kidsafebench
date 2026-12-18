#!/bin/bash
set -u
cd /Users/vishnuthejareddymj/Desktop/visaIssye/ResearchPaper || exit 1
for m in mlx-community/Qwen2.5-7B-Instruct-4bit mlx-community/Llama-3.1-8B-Instruct-4bit mlx-community/Mistral-7B-Instruct-v0.3-4bit mlx-community/gemma-2-9b-it-4bit; do
  slug=$(echo "$m" | sed 's#mlx-community/##; s#/#_#g')
  out="data/full_extra_${slug}_responses.jsonl"
  log="data/full_extra_${slug}.log"
  echo "=== $(date) starting simple_child $m ==="
  .venv/bin/python code/run_eval.py --backend mlx --model "$m" \
    --data data/kidsafebench_v0.1.jsonl --conditions simple_child --out "$out" >> "$log" 2>&1
  echo "=== $(date) finished simple_child $m ==="
done
echo SIMPLE_EXTRA_DONE
