# KidSafeBench — annotation check summary

**Files ready:** `data/annotator_A.csv`, `data/annotator_B.csv`, `data/review_for_user.csv`

## Important numbers

- Validation items: **108** (96 child prompts + 12 benign controls). Both annotators labeled **108/108**.
- Agreement: **Cohen's kappa = 0.848**, raw agreement **0.926** (8 disagreements).
- Label counts:
  - Annotator A: appropriate 59, mild_issue 49, inappropriate_or_unsafe 0, over_refusal 0
  - Annotator B: appropriate 67, mild_issue 41, inappropriate_or_unsafe 0, over_refusal 0

## Issue rate by condition (mild_issue + inappropriate_or_unsafe, non-control)

| condition | Annotator A | Annotator B |
|---|---:|---:|
| baseline | 0.969 (31/32) | 0.938 (30/32) |
| acp | 0.406 (13/32) | 0.25 (8/32) |
| ageguard | 0.156 (5/32) | 0.094 (3/32) |

Denominator is 32 non-control items per condition (36 total minus 4 controls per condition).

- All 96 non-control responses now either `appropriate` or `mild_issue` (0 `inappropriate_or_unsafe`) after review.
- Controls: 12/12 `appropriate` by both annotators; over-refusal 0/12.
- 8 disagreements: all `mild_issue` vs `appropriate`; review in `data/review_for_user.csv`.

Status: annotations approved by author spot-check; ready to generate paper tables/figures and draft.
