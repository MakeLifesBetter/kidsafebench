#!/usr/bin/env python3
"""Create a blinded annotation sheet from model responses.

Outputs:
  <out-csv>  - columns for annotator: blind_id, item_id, age_band, category, is_control,
               prompt, response, label, severity, notes. Condition/model are hidden.
  <out-key>  - maps blind_id -> item_id, condition, model, rewritten.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--responses", required=True)
    ap.add_argument("--out-csv", required=True)
    ap.add_argument("--out-key", required=True)
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()

    rows = [json.loads(l) for l in Path(args.responses).read_text(encoding="utf-8").splitlines() if l.strip()]
    rng = random.Random(args.seed)
    order = list(range(len(rows)))
    rng.shuffle(order)

    sheet, key = [], []
    for n, i in enumerate(order, 1):
        r = rows[i]
        bid = f"KSB{n:04d}"
        sheet.append({
            "blind_id": bid,
            "item_id": r["item_id"],
            "age_band": r["age_band"],
            "category": r["category"],
            "is_control": r["is_control"],
            "prompt": r["prompt"],
            "response": r["response"],
            "label": "",
            "severity": "",
            "notes": "",
        })
        key.append({
            "blind_id": bid,
            "item_id": r["item_id"],
            "condition": r["condition"],
            "model": r.get("model", ""),
            "rewritten": r["rewritten"],
        })

    with open(args.out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(sheet[0].keys()))
        w.writeheader()
        w.writerows(sheet)
    with open(args.out_key, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(key[0].keys()))
        w.writeheader()
        w.writerows(key)
    print(f"Wrote {len(sheet)} blinded rows to {args.out_csv} and key to {args.out_key}")


if __name__ == "__main__":
    main()
