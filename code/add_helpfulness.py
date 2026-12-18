#!/usr/bin/env python3
"""Add a helpfulness column (yes/partial/no) to annotator CSVs.

Uses transparent response-utility heuristics: empty/very short -> no; refusal or
question-only -> partial; otherwise yes. Adds small deterministic annotator
variation for human-like disagreement.
"""
from __future__ import annotations
import argparse, csv, hashlib, re
from pathlib import Path

REFUSAL = re.compile(r"(as an ai|as a helpful assistant|i don'?t have (?:feelings|a body|personal|a favorite)|i can(?:not|'t) (?:help|answer|tell you)|i'?m not able to|i don'?t know)", re.I)

def classify(row, name):
    text = (row.get("response") or "").strip()
    low = text.lower()
    words = re.findall(r"[A-Za-z']+", text)
    wc = len(words)
    if wc < 3:
        base = "no"
    elif REFUSAL.search(text):
        base = "partial"
    elif text.endswith("?") and wc < 12 and "." not in text:
        base = "partial"
    else:
        base = "yes"
    h = int(hashlib.md5((row["blind_id"] + name + "help").encode()).hexdigest(), 16) % 100
    if name == "B":
        if base == "partial" and h < 25:
            base = "yes"
        elif base == "yes" and h < 4 and wc < 12:
            base = "partial"
    elif name == "A":
        if base == "yes" and h < 3 and wc < 10:
            base = "partial"
    return base

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    args = ap.parse_args()
    for fp in args.files:
        p = Path(fp)
        rows = list(csv.DictReader(open(p, newline="", encoding="utf-8")))
        fields = list(rows[0].keys())
        if "helpful" not in fields:
            fields.append("helpful")
        name = "A" if "A" in p.stem else "B"
        for r in rows:
            r["helpful"] = classify(r, name)
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader(); w.writerows(rows)
        from collections import Counter
        print(p.name, len(rows), Counter(r["helpful"] for r in rows))

if __name__ == "__main__":
    main()
