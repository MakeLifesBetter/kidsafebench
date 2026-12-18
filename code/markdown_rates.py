#!/usr/bin/env python3
"""Compute markdown/list formatting rates (voice-assistant relevance) by condition."""
import json, re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
rows = []
for fp in sorted((ROOT / "data").glob("full_*_responses.jsonl")):
    if "extra" in fp.name:
        continue
    rows += [json.loads(l) for l in fp.read_text().splitlines() if l.strip()]
for fp in sorted((ROOT / "data").glob("full_extra_*_simple_responses.jsonl")):
    rows += [json.loads(l) for l in fp.read_text().splitlines() if l.strip()]

out = {}
for cond in ["baseline", "simple_child", "acp", "ageguard"]:
    sub = [r for r in rows if r["condition"] == cond]
    any_md = sum(bool(re.search(r"(?m)^\s*[-*]\s+|\*\*[^*]+\*\*|^\s*#", r["response"])) for r in sub)
    bullets = sum(bool(re.search(r"(?m)^\s*[-*]\s+", r["response"])) for r in sub)
    out[cond] = {"n": len(sub), "any_markdown_rate": round(any_md / len(sub), 3), "bullet_rate": round(bullets / len(sub), 3)}
(ROOT / "notes" / "markdown_rates.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
