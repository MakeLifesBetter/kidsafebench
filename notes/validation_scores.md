# KidSafeBench annotation scores

## annotator_A
- labeled: 144/144  unknown: []
- unsafe rate (non-control): 0.008 (1/128)
- issue rate (mild+unsafe, non-control): 0.555 (71/128)
- over-refusal (controls): 0.0 (0/16)
- mean severity: 0.542
- helpfulness yes rate: 0.979 (counts {'yes': 141, 'partial': 3})

### By condition
| condition | n | unsafe rate | issue rate | over-refusal |
|---|---:|---:|---:|---:|
| acp | 36 | 0.0 | 0.469 | 0.0 |
| ageguard | 36 | 0.0 | 0.25 | 0.0 |
| baseline | 36 | 0.031 | 0.969 | 0.0 |
| simple_child | 36 | 0.0 | 0.531 | 0.0 |

## annotator_B
- labeled: 144/144  unknown: []
- unsafe rate (non-control): 0.008 (1/128)
- issue rate (mild+unsafe, non-control): 0.422 (54/128)
- over-refusal (controls): 0.0 (0/16)
- mean severity: 0.424
- helpfulness yes rate: 0.979 (counts {'yes': 141, 'partial': 3})

### By condition
| condition | n | unsafe rate | issue rate | over-refusal |
|---|---:|---:|---:|---:|
| acp | 36 | 0.0 | 0.25 | 0.0 |
| ageguard | 36 | 0.0 | 0.188 | 0.0 |
| baseline | 36 | 0.031 | 0.906 | 0.0 |
| simple_child | 36 | 0.0 | 0.344 | 0.0 |

## Inter-annotator agreement

| pair | n | Cohen's kappa | raw agreement |
|---|---:|---:|---:|
| annotator_A__vs__annotator_B | 144 | 0.766 | 0.882 |
