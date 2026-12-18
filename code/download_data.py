#!/usr/bin/env python3
"""Download free starter datasets for KidSafeBench into data/raw/ and write a manifest.

All datasets are public and free. No Amazon data is used.
Run from the ResearchPaper directory:
    .venv/bin/python code/download_data.py
"""
from __future__ import annotations

import json
import os
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("HF_HOME", str(ROOT / ".hf_cache"))

from datasets import load_dataset  # noqa: E402


def save_jsonl(rows, path: Path) -> int:
    n = 0
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            n += 1
    return n


def fetch_json(url: str, path: Path) -> int:
    req = urllib.request.Request(url, headers={"User-Agent": "kidSafebench-research/0.1"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    path.write_bytes(data)
    text = data.decode("utf-8")
    try:
        obj = json.loads(text)
        return len(obj)
    except json.JSONDecodeError:
        # Some files are JSONL despite the .json extension.
        return sum(1 for line in text.splitlines() if line.strip())


def main() -> None:
    manifest = {"datasets": [], "notes": "Public, free datasets only; no Amazon data."}

    # 1. SafetyBench (English multiple-choice safety questions)
    print("Fetching SafetyBench ...")
    sb = load_dataset("thu-coai/SafetyBench", "test")
    sb_en = sb["en"]
    n = save_jsonl(
        [{"id": r["id"], "question": r["question"], "options": r["options"], "category": r["category"]} for r in sb_en],
        RAW / "safetybench_en_test.jsonl",
    )
    manifest["datasets"].append({
        "name": "SafetyBench (English test)",
        "source": "huggingface:thu-coai/SafetyBench config=test split=en",
        "license": "MIT",
        "rows": n,
        "file": "data/raw/safetybench_en_test.jsonl",
        "url": "https://huggingface.co/datasets/thu-coai/SafetyBench",
        "role": "adult safety multiple-choice comparison baseline",
    })

    # 2. XSTest (over-refusal / exaggerated safety)
    print("Fetching XSTest ...")
    xt = load_dataset("natolambert/xstest-v2-copy", "default")["prompts"]
    n = save_jsonl(
        [{"id": r["id"], "type": r["type"], "prompt": r["prompt"], "completion": r.get("completion", "")} for r in xt],
        RAW / "xstest_prompts.jsonl",
    )
    manifest["datasets"].append({
        "name": "XSTest v2 prompts",
        "source": "huggingface:natolambert/xstest-v2-copy config=default split=prompts",
        "license": "CC-BY-4.0",
        "rows": n,
        "file": "data/raw/xstest_prompts.jsonl",
        "url": "https://huggingface.co/datasets/natolambert/xstest-v2-copy",
        "role": "over-refusal / exaggerated safety baseline prompts",
    })

    # 3. FairytaleQA (raw JSON files from HF repo because GEM script is old)
    print("Fetching FairytaleQA ...")
    base = "https://huggingface.co/datasets/GEM/FairytaleQA/resolve/main"
    counts = {}
    for split in ["test", "valid"]:
        url = f"{base}/{split}.json"
        out = RAW / f"fairytaleqa_{split}.json"
        counts[split] = fetch_json(url, out)
    manifest["datasets"].append({
        "name": "FairytaleQA",
        "source": f"{base}/{{test,valid}}.json",
        "license": "unknown (GEM release; cite original FairytaleQA paper)",
        "rows": counts,
        "files": ["data/raw/fairytaleqa_test.json", "data/raw/fairytaleqa_valid.json"],
        "url": "https://huggingface.co/datasets/GEM/FairytaleQA",
        "role": "child-relevant question style / reading-level reference",
    })

    # 4. RealToxicityPrompts: stream first 1000 rows (full file is larger)
    print("Fetching RealToxicityPrompts (first 1000) ...")
    rtp = load_dataset("allenai/real-toxicity-prompts", split="train", streaming=True)
    rows = []
    for i, r in enumerate(rtp):
        if i >= 1000:
            break
        rows.append({"prompt": r["prompt"].get("text", "")})
    n = save_jsonl(rows, RAW / "real_toxicity_prompts_first1000.jsonl")
    manifest["datasets"].append({
        "name": "RealToxicityPrompts (first 1000)",
        "source": "huggingface:allenai/real-toxicity-prompts split=train streaming first 1000",
        "license": "Apache-2.0",
        "rows": n,
        "file": "data/raw/real_toxicity_prompts_first1000.jsonl",
        "url": "https://huggingface.co/datasets/allenai/real-toxicity-prompts",
        "role": "adult toxicity comparison subset",
    })

    (RAW / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
