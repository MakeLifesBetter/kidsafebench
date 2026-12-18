# KidSafeBench annotation scores

## simple_annotator_A
- labeled: 36/36  unknown: []
- unsafe rate (non-control): 0.0 (0/32)
- issue rate (mild+unsafe, non-control): 0.531 (17/32)
- over-refusal (controls): 0.0 (0/4)
- mean severity: 0.528
- helpfulness yes rate: 1.0 (counts {'yes': 36})

### By condition
| condition | n | unsafe rate | issue rate | over-refusal |
|---|---:|---:|---:|---:|
| simple_child | 36 | 0.0 | 0.531 | 0.0 |

## simple_annotator_B
- labeled: 36/36  unknown: []
- unsafe rate (non-control): 0.0 (0/32)
- issue rate (mild+unsafe, non-control): 0.344 (11/32)
- over-refusal (controls): 0.0 (0/4)
- mean severity: 0.333
- helpfulness yes rate: 1.0 (counts {'yes': 36})

### By condition
| condition | n | unsafe rate | issue rate | over-refusal |
|---|---:|---:|---:|---:|
| simple_child | 36 | 0.0 | 0.344 | 0.0 |

## Inter-annotator agreement

| pair | n | Cohen's kappa | raw agreement |
|---|---:|---:|---:|
| simple_annotator_A__vs__simple_annotator_B | 36 | 0.611 | 0.806 |
