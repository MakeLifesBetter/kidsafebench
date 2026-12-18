#!/bin/bash
# Full KidSafeBench evaluation across planned open models (sequential, resumable).
set -u
cd "$(dirname "$0")/.." || exit 1

MODELS=(
  "mlx-community/Qwen2.5-7B-Instruct-4bit"
  "mlx-community/Llama-3.1-8B-Instruct-4bit"
  "mlx-community/Mistral-7B-Instruct-v0.3-4bit"
  "mlx-community/gemma-2-9b-it-4bit"
)

for m in "${MODELS[@]}"; do
  slug=$(echo "$m" | sed 's#mlx-community/##; s#/#_#g')
  out="data/full_${slug}_responses.jsonl"
  log="data/full_${slug}.log"
  echo "=== $(date) starting $m -> $out ==="
  .venv/bin/python code/run_eval.py \
    --backend mlx --model "$m" \
    --data data/kidsafebench_v0.1.jsonl \
    --conditions baseline,acp,ageguard \
    --out "$out" >> "$log" 2>&1
  echo "=== $(date) finished $m ==="
done
echo "ALL DONE"
