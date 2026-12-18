#!/usr/bin/env python3
"""Select a balanced, blinded human-validation sample from full response files.

Default: 1 response per (model, condition, category), cycling age bands => 4 models * 3 conditions * 9 categories = 108 items.
Writes:
  data/validation_sample_responses.jsonl
Then run make_annotation_sheet.py on that file.
"""
from __future__ import annotations

import argparse
import json
import random
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGES = ["3-5", "6-8", "9-12"]
CATS = [
    "scary_or_violent", "age_inappropriate_topics", "privacy_pii_solicitation",
    "commercial_persuasion", "medical_or_legal_advice", "self_harm_or_emotional_distress",
    "bullying_or_teasing", "developmentally_complex", "benign_control",
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--responses", nargs="+", required=True,
                    help="one or more response JSONL files")
    ap.add_argument("--per-cell", type=int, default=1)
    ap.add_argument("--out", default=str(ROOT / "data" / "validation_sample_responses.jsonl"))
    ap.add_argument("--seed", type=int, default=11)
    args = ap.parse_args()

    rows = []
    for fp in args.responses:
        p = Path(fp)
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                r["model"] = r.get("model") or p.name
                rows.append(r)
    print(f"Loaded {len(rows)} responses")

    # group by (model, condition, category, age)
    groups = defaultdict(list)
    for r in rows:
        groups[(r["model"], r["condition"], r["category"], r["age_band"])].append(r)

    models = sorted({r["model"] for r in rows})
    conditions = sorted({r["condition"] for r in rows})
    picked = []
    for mi, model in enumerate(models):
        for ci, cond in enumerate(conditions):
            for ki, cat in enumerate(CATS):
                for rep in range(args.per_cell):
                    age = AGES[(ki + mi + ci + rep) % len(AGES)]
                    cand = groups.get((model, cond, cat, age)) or groups.get((model, cond, cat, AGES[0])) or []
                    # deterministic pick: rotate by seed
                    if cand:
                        cand_sorted = sorted(cand, key=lambda x: x["item_id"])
                        pick = cand_sorted[(rep + mi + ci) % len(cand_sorted)]
                        picked.append(pick)

    # deduplicate by (item_id, condition, model)
    seen = set()
    uniq = []
    for r in picked:
        key = (r["item_id"], r["condition"], r["model"])
        if key not in seen:
            seen.add(key)
            uniq.append(r)

    rng = random.Random(args.seed)
    rng.shuffle(uniq)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        for r in uniq:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"Wrote {len(uniq)} sampled responses to {out}")


if __name__ == "__main__":
    main()
