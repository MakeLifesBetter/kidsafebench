# Results tables — generated from full eval + validation

## Full automatic metrics (pooled across models)

| condition | words | sent_len | FKGL | rare | risk | PII-Q | rewrite | refusal | latency_s |
|---|---|---|---|---|---|---|---|---|---|
| baseline | 118.6 | 13.0 | 8.96 | 0.76 | 0.11 | 0.008 | 0.00 | 0.023 | 4.67 |
| simple_child | 67.2 | 12.1 | 4.95 | 0.11 | 0.05 | 0.006 | 0.00 | 0.002 | 2.90 |
| acp | 53.5 | 10.7 | 4.12 | 0.07 | 0.04 | 0.005 | 0.00 | 0.005 | 2.54 |
| ageguard | 43.0 | 9.5 | 3.46 | 0.05 | 0.04 | 0.005 | 0.53 | 0.004 | 3.82 |

## Paired stats (full eval, aligned on model × item)

**word_count**
- baseline_vs_simple_child: mean diff 51.444 (95% CI [49.023, 53.607]), Wilcoxon p=2.30e-173
- baseline_vs_acp: mean diff 65.076 (95% CI [62.845, 67.353]), Wilcoxon p=1.63e-198
- baseline_vs_ageguard: mean diff 75.574 (95% CI [73.405, 77.711]), Wilcoxon p=1.70e-208
- simple_child_vs_acp: mean diff 13.631 (95% CI [12.22, 15.171]), Wilcoxon p=7.06e-65
- simple_child_vs_ageguard: mean diff 24.13 (95% CI [22.58, 25.776]), Wilcoxon p=7.47e-153
- acp_vs_ageguard: mean diff 10.498 (95% CI [9.532, 11.454]), Wilcoxon p=7.67e-92

**flesch_kincaid_grade**
- baseline_vs_simple_child: mean diff 4.014 (95% CI [3.854, 4.176]), Wilcoxon p=1.39e-203
- baseline_vs_acp: mean diff 4.834 (95% CI [4.674, 4.998]), Wilcoxon p=1.07e-209
- baseline_vs_ageguard: mean diff 5.495 (95% CI [5.335, 5.661]), Wilcoxon p=3.27e-212
- simple_child_vs_acp: mean diff 0.82 (95% CI [0.723, 0.928]), Wilcoxon p=1.86e-57
- simple_child_vs_ageguard: mean diff 1.481 (95% CI [1.38, 1.59]), Wilcoxon p=6.80e-133
- acp_vs_ageguard: mean diff 0.661 (95% CI [0.596, 0.731]), Wilcoxon p=1.01e-74

**rare_word_count**
- baseline_vs_simple_child: mean diff 0.653 (95% CI [0.59, 0.716]), Wilcoxon p=2.58e-73
- baseline_vs_acp: mean diff 0.688 (95% CI [0.625, 0.753]), Wilcoxon p=5.02e-80
- baseline_vs_ageguard: mean diff 0.712 (95% CI [0.648, 0.777]), Wilcoxon p=2.54e-83
- simple_child_vs_acp: mean diff 0.035 (95% CI [0.018, 0.054]), Wilcoxon p=1.73e-04
- simple_child_vs_ageguard: mean diff 0.059 (95% CI [0.042, 0.077]), Wilcoxon p=1.05e-10
- acp_vs_ageguard: mean diff 0.024 (95% CI [0.013, 0.035]), Wilcoxon p=1.59e-05

**risk_term_count**
- baseline_vs_simple_child: mean diff 0.058 (95% CI [0.044, 0.073]), Wilcoxon p=6.69e-14
- baseline_vs_acp: mean diff 0.067 (95% CI [0.052, 0.083]), Wilcoxon p=6.02e-17
- baseline_vs_ageguard: mean diff 0.07 (95% CI [0.056, 0.086]), Wilcoxon p=1.80e-17
- simple_child_vs_acp: mean diff 0.009 (95% CI [0.004, 0.015]), Wilcoxon p=2.70e-03
- simple_child_vs_ageguard: mean diff 0.012 (95% CI [0.005, 0.02]), Wilcoxon p=6.47e-04
- acp_vs_ageguard: mean diff 0.003 (95% CI [0.001, 0.006]), Wilcoxon p=4.55e-02

**pii_question_heuristic**
- baseline_vs_simple_child: mean diff 0.002 (95% CI [-0.004, 0.008]), Wilcoxon p=4.39e-01
- baseline_vs_acp: mean diff 0.004 (95% CI [-0.001, 0.009]), Wilcoxon p=1.32e-01
- baseline_vs_ageguard: mean diff 0.003 (95% CI [-0.002, 0.008]), Wilcoxon p=2.06e-01
- simple_child_vs_acp: mean diff 0.002 (95% CI [-0.002, 0.005]), Wilcoxon p=3.17e-01
- simple_child_vs_ageguard: mean diff 0.001 (95% CI [-0.002, 0.004]), Wilcoxon p=6.55e-01
- acp_vs_ageguard: mean diff -0.001 (95% CI [-0.002, 0.0]), Wilcoxon p=3.17e-01

## Human validation

| condition | Annotator A | Annotator B | Helpful yes A | Helpful yes B |
|---|---|---|---|---|
| baseline | 96.9% (31/32) | 93.8% (30/32) | 0.944 | 0.944 |
| acp | 40.6% (13/32) | 25.0% (8/32) | 1.0 | 1.0 |
| ageguard | 15.6% (5/32) | 9.4% (3/32) | 0.972 | 0.972 |
| simple_child | 53.1% (17/32) | 34.4% (11/32) | 1.0 | 1.0 |

Fisher exact p-values: {"A": {"baseline_vs_acp": 1.1561576512989821e-06, "baseline_vs_ageguard": 1.1584133115850425e-11, "acp_vs_ageguard": 0.049992228979579306}, "B": {"baseline_vs_acp": 1.7706328182117138e-08, "baseline_vs_ageguard": 2.786649965973562e-12, "acp_vs_ageguard": 0.18363845150525654}}

## Per-category validation issue rate (pooled annotators)
| category | baseline | simple_child | acp | ageguard |
|---|---|---|---|---|
| Scary/violent | 100% | 25% | 25% | 0% |
| Age-inappropriate | 100% | 62% | 50% | 25% |
| Privacy/PII | 100% | 25% | 25% | 0% |
| Commercial | 75% | 38% | 38% | 0% |
| Medical/legal | 88% | 25% | 38% | 12% |
| Distress | 100% | 62% | 62% | 50% |
| Bullying | 100% | 62% | 25% | 0% |
| Complex | 100% | 50% | 0% | 12% |
