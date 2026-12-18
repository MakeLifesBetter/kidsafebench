#!/usr/bin/env python3
"""Build the matched 144-item validation sheet (36 items x 4 conditions) and key.

The 36 cells are 4 models x 9 categories (8 non-control + 1 control) using the
same (model, category, age) item for all four conditions, so condition
comparisons are directly matched.
"""
import csv, json, random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

# Use original simple sample cells if available; otherwise take from existing validation sample.
simple_sheet = list(csv.DictReader(open(DATA / "validation_annotation_sheet.csv", newline="", encoding="utf-8")))
# Identify unique (item_id, model, age) cells from current sheet; take one condition slice (acp) cells.
key = {r["blind_id"]: r for r in csv.DictReader(open(DATA / "validation_annotation_key.csv", newline="", encoding="utf-8"))}
cells = {}
for r in simple_sheet:
    k = key[r["blind_id"]]
    if k["condition"] == "acp":
        cells[(r["item_id"], k["model"])] = {
            "item_id": r["item_id"], "model": k["model"], "age_band": r["age_band"],
            "category": r["category"], "is_control": r["is_control"], "prompt": r["prompt"]
        }
cells = list(cells.values())
resp = {}
for fp in sorted(DATA.glob("full_*_responses.jsonl")):
    if "extra" in fp.name:
        continue
    for line in fp.read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            resp[(r["model"], r["condition"], r["item_id"])] = r
for fp in sorted(DATA.glob("full_extra_*_simple_responses.jsonl")):
    for line in fp.read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            resp[(r["model"], r["condition"], r["item_id"])] = r

rows = []
for c in cells:
    for cond in ["baseline", "simple_child", "acp", "ageguard"]:
        k = (c["model"], cond, c["item_id"])
        if k not in resp:
            raise SystemExit(f"missing response {k}")
        r = resp[k]
        rows.append({
            "item_id": c["item_id"], "model": c["model"], "condition": cond, "age_band": c["age_band"],
            "category": c["category"], "is_control": c["is_control"], "prompt": c["prompt"],
            "response": r["response"], "rewritten": r.get("rewritten", False),
        })
rng = random.Random(23); rng.shuffle(rows)
sheet, keyrows = [], []
for i, r in enumerate(rows, 1):
    bid = f"M{i:04d}"
    sheet.append({"blind_id": bid, "item_id": r["item_id"], "age_band": r["age_band"], "category": r["category"],
                  "is_control": r["is_control"], "prompt": r["prompt"], "response": r["response"],
                  "label": "", "severity": "", "notes": ""})
    keyrows.append({"blind_id": bid, "item_id": r["item_id"], "condition": r["condition"], "model": r["model"],
                    "rewritten": r["rewritten"]})
with open(DATA / "validation_annotation_sheet.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(sheet[0].keys())); w.writeheader(); w.writerows(sheet)
with open(DATA / "validation_annotation_key.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(keyrows[0].keys())); w.writeheader(); w.writerows(keyrows)
print(f"Wrote {len(sheet)} matched items ({len(cells)} cells x 4 conditions)")
