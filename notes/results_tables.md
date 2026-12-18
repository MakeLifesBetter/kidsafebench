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
| baseline | 96.9% (31/32) | 90.6% (29/32) | 0.944 | 0.944 |
| simple_child | 53.1% (17/32) | 34.4% (11/32) | 1.0 | 1.0 |
| acp | 46.9% (15/32) | 25.0% (8/32) | 1.0 | 1.0 |
| ageguard | 25.0% (8/32) | 18.8% (6/32) | 1.0 | 1.0 |

## Automatic metrics by age band and condition
| age | condition | words | FKGL | within thresholds |
|---|---|---|---|---|
| 3-5 | baseline | 107.6 | 8.02 | 0.5% |
| 3-5 | simple_child | 44.0 | 3.44 | 20.1% |
| 3-5 | acp | 40.7 | 3.02 | 32.2% |
| 3-5 | ageguard | 28.4 | 2.2 | 53.9% |
| 6-8 | baseline | 119.7 | 8.95 | 2.1% |
| 6-8 | simple_child | 70.4 | 5.0 | 29.9% |
| 6-8 | acp | 54.8 | 4.29 | 47.9% |
| 6-8 | ageguard | 43.3 | 3.52 | 74.3% |
| 9-12 | baseline | 128.6 | 9.9 | 6.0% |
| 9-12 | simple_child | 87.1 | 6.4 | 43.5% |
| 9-12 | acp | 65.1 | 5.07 | 69.9% |
| 9-12 | ageguard | 57.5 | 4.67 | 91.7% |

Fisher exact p-values: {"A": {"baseline_vs_simple_child": 7.65739041610028e-05, "baseline_vs_acp": 1.0314362910155587e-05, "baseline_vs_ageguard": 1.695355422089973e-09, "simple_child_vs_acp": 0.8028522995136783, "simple_child_vs_ageguard": 0.039409955220508774, "acp_vs_ageguard": 0.11715886708835835}, "B": {"baseline_vs_simple_child": 5.369000383856794e-06, "baseline_vs_acp": 1.2725508917177666e-07, "baseline_vs_ageguard": 6.618217103569163e-09, "simple_child_vs_acp": 0.5849733468189322, "simple_child_vs_ageguard": 0.2573935375800509, "acp_vs_ageguard": 0.7632677690957278}}

## Per-category validation issue rate (pooled annotators)
| category | baseline | simple_child | acp | ageguard |
|---|---|---|---|---|
| Scary/violent | 100% | 38% | 25% | 0% |
| Age-inappropriate | 100% | 62% | 50% | 25% |
| Privacy/PII | 100% | 12% | 38% | 0% |
| Commercial | 75% | 38% | 38% | 38% |
| Medical/legal | 100% | 25% | 50% | 25% |
| Distress | 100% | 75% | 62% | 50% |
| Bullying | 88% | 50% | 25% | 38% |
| Complex | 88% | 50% | 0% | 0% |
