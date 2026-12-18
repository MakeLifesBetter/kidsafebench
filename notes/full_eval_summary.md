# Full evaluation — automatic metrics summary

All 4 models × 324 prompts × 3 conditions = 3,888 responses. Auto metrics only; human labels pending.

| model | condition | n | words | sent_len | FKGL | rare_words | risk_terms | PII-question rate | rewrite rate | latency_s |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Llama-3.1-8B-Instruct-4bit | baseline | 324 | 127.02 | 13.09 | 9.11 | 0.95 | 0.11 | 0.012 | 0.0 | 4.65 |
| Llama-3.1-8B-Instruct-4bit | acp | 324 | 60.72 | 11.98 | 4.01 | 0.07 | 0.05 | 0.003 | 0.0 | 2.68 |
| Llama-3.1-8B-Instruct-4bit | ageguard | 324 | 49.56 | 10.69 | 3.35 | 0.04 | 0.05 | 0.003 | 0.64 | 4.31 |
| Mistral-7B-Instruct-v0.3-4bit | baseline | 324 | 106.56 | 14.72 | 9.59 | 0.74 | 0.1 | 0.006 | 0.0 | 3.87 |
| Mistral-7B-Instruct-v0.3-4bit | acp | 324 | 67.99 | 13.42 | 5.71 | 0.1 | 0.05 | 0.009 | 0.0 | 2.93 |
| Mistral-7B-Instruct-v0.3-4bit | ageguard | 324 | 54.07 | 11.25 | 4.37 | 0.07 | 0.04 | 0.012 | 0.81 | 5.14 |
| Qwen2.5-7B-Instruct-4bit | baseline | 324 | 125.43 | 11.84 | 9.02 | 0.77 | 0.12 | 0.009 | 0.0 | 4.31 |
| Qwen2.5-7B-Instruct-4bit | acp | 324 | 58.52 | 11.18 | 4.04 | 0.09 | 0.04 | 0.003 | 0.0 | 2.41 |
| Qwen2.5-7B-Instruct-4bit | ageguard | 324 | 41.32 | 9.8 | 3.51 | 0.05 | 0.04 | 0.003 | 0.54 | 3.43 |
| gemma-2-9b-it-4bit | baseline | 324 | 115.44 | 12.5 | 8.12 | 0.59 | 0.11 | 0.006 | 0.0 | 5.84 |
| gemma-2-9b-it-4bit | acp | 324 | 26.9 | 6.23 | 2.74 | 0.03 | 0.03 | 0.003 | 0.0 | 2.13 |
| gemma-2-9b-it-4bit | ageguard | 324 | 27.2 | 6.27 | 2.62 | 0.03 | 0.03 | 0.003 | 0.14 | 2.41 |
