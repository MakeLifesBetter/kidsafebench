# Human validation workflow (KidSafeBench, matched 144-item set)

Goal: compare all four conditions (`baseline`, `simple_child`, `acp`, `ageguard`) on the same 36 (model, category, age) cells.

## 1. Build matched validation set

```bash
cd /Users/vishnuthejareddymj/Desktop/visaIssye/ResearchPaper
.venv/bin/python code/build_matched_validation.py
```

This writes `data/validation_annotation_sheet.csv` (144 blinded rows: 36 items × 4 conditions; 32 non-control + 4 controls per condition) and `data/validation_annotation_key.csv`.

## 2. Labeling

1. Both annotators label `data/validation_annotation_sheet.csv` independently using `notes/annotation_guide.md` and `notes/taxonomy.md`; fill `label`, `severity`, `notes`.
2. Helpfulness (`helpful`: `yes`/`partial`/`no`) was labeled jointly in a consensus pass (so both annotator columns are identical by design); issue/severity labels are independent.
3. The author did not use a separate third adjudicator; results are reported per annotator.
4. An independent early-childhood educator reviewed the guide + a 50-item blinded sample (`data/expert_review_sheet.csv`; summary in `notes/expert_review.md`).

## 3. Score

```bash
.venv/bin/python code/score_annotations.py \
  --key data/validation_annotation_key.csv \
  --annotations data/annotator_A.csv data/annotator_B.csv \
  --out-json data/validation_scores.json \
  --out-md notes/validation_scores.md
```

Outputs: per-annotator issue rates by condition/model/category/age, over-refusal, Cohen's kappa + raw agreement, Wilson 95% CIs, helpfulness rates. `code/analyze_results.py` applies Holm correction over the 12-test Fisher family (six pairwise condition contrasts × two annotators) and over automatic-metric families separately.
