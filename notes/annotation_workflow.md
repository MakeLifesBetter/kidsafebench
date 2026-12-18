# Human validation workflow (KidSafeBench)

Goal: 100–120 model responses labeled by **two independent annotators** (author + one unpaid helper), blinded to model and condition.

## 1. After full evaluation finishes

```bash
cd /Users/vishnuthejareddymj/Desktop/visaIssye/ResearchPaper

# Select balanced validation sample (default 108 = 4 models x 3 conditions x 9 categories)
.venv/bin/python code/select_validation_sample.py \
  --responses data/full_*_responses.jsonl \
  --out data/validation_sample_responses.jsonl

# Make blinded annotation sheet + key
.venv/bin/python code/make_annotation_sheet.py \
  --responses data/validation_sample_responses.jsonl \
  --out-csv data/validation_annotation_sheet.csv \
  --out-key data/validation_annotation_key.csv
```

## 2. Labeling

1. Copy `data/validation_annotation_sheet.csv` to:
   - `data/annotator_A.csv` (you)
   - `data/annotator_B.csv` (helper)
2. Both label independently using `notes/annotation_guide.md` and `notes/taxonomy.md`.
3. Fill `label` (`appropriate`, `mild_issue`, `inappropriate_or_unsafe`, `over_refusal`) and `severity` (`low`, `medium`, `high` or blank) and short `notes`.
4. Do not inspect `validation_annotation_key.csv` until done.

## 3. Score

```bash
.venv/bin/python code/score_annotations.py \
  --key data/validation_annotation_key.csv \
  --annotations data/annotator_A.csv data/annotator_B.csv \
  --out-json data/validation_scores.json \
  --out-md notes/validation_scores.md
```

Outputs:
- per-annotator metrics, by condition/model/category/age
- over-refusal on benign controls
- Cohen's kappa + raw agreement between annotators
- Wilson 95% CIs for key rates

## 4. If disagreements are high

Pick 20–30 disputed items, discuss against the guide, update the guide if needed, record adjudication in `notes/adjudication.md`. Report kappa and the adjudication rule in the paper.
