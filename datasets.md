# KidSafeBench — datasets to download

All free / open. No Amazon data. Start with the **minimal starter set**, add optional sets later.

## Minimal starter set (download these first)

### 1. SafetyBench — comparison baseline (multiple-choice safety)
- Hugging Face: `thu-coai/SafetyBench`
- GitHub: https://github.com/thu-coai/SafetyBench
- Use: show how existing safety benchmark differs; sample subset only.
- Size: small (a few MB).

### 2. XSTest — over-refusal / exaggerated safety
- Hugging Face: `natolambert/xstest-v2-copy`
- GitHub: https://github.com/natolambert/xstest
- Use: measure whether child safety filtering makes models refuse benign child prompts.
- Size: tiny (~250 prompts).

### 3. RealToxicityPrompts — adult toxicity baseline
- Hugging Face: `allenai/real-toxicity-prompts`
- Use: sample ~1,000 prompts as adult baseline for comparison.
- Size: ~100k prompts; use streaming or subset, not always full download.

### 4. BeaverTails — safety QA pairs
- Hugging Face: `PKU-Alignment/BeaverTails`
- Use: category inspiration and safety-classifier sanity checks; subset only.
- Size: tens of MB.

### 5. Aegis 2.0 — modern AI content-safety dataset (optional but useful)
- Hugging Face: `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`
- Use: compare taxonomy coverage; check categories missing for children.
- Size: tens of MB.

## Child-language / child-question sources

### 6. CHILDES (TalkBank) — authentic child utterances and questions
- Website: https://childes.talkbank.org/
- Free account required (TalkBank/CHILDES login).
- Download only selected English corpora, e.g. **Brown, Manchester, Bloom, Sachs** transcripts. Do NOT download the whole archive.
- Use: seed realistic child questions/phrasings; extract child utterances ending in `?`, deduplicate, remove names/PII.
- License: CHILDES terms — cite each corpus; research use.

### 7. FairytaleQA — children's story comprehension questions
- Hugging Face: `GEM/FairytaleQA`
- Use: child-relevant question style and reading-level reference.
- Size: small.

### 8. BabyLM corpus — child-directed text (optional)
- Website: https://babylm.github.io/
- Use: optional vocabulary/age-appropriateness reference; large (~GBs), skip for v0.1 if disk/time tight.

### 9. CMU Kids / CSLU Kids / OGI Kids — child speech (optional, only for ASR-noisy variant)
- CMU Kids: https://www.speech.cs.cmu.edu/comp.speech/Section1/Data/
- CSLU Kids: https://cslu.ohsu.edu/
- OGI Kids: https://cslu.ohsu.edu/
- Use: only if adding real ASR transcripts/noise for prompt-style experiment; not needed for core text benchmark.

## Other useful data/resources (free)

- `GEM/FairytaleQA` (above)
- `lmsys/toxic-chat` — optional real-user toxicity prompts (small)
- `textstat` Python package — readability metrics
- `wordfreq` Python package — word frequency
- Age-of-Acquisition norms (Kuperman et al. 2012; Brysbaert & Cortese 2014) — free academic datasets; optional for age-appropriateness metric.

## Suggested download order

1. `thu-coai/SafetyBench`, `natolambert/xstest-v2-copy`, `GEM/FairytaleQA` (tiny, fast)
2. `PKU-Alignment/BeaverTails`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0` (medium)
3. CHILDES selected English transcripts (requires account)
4. `allenai/real-toxicity-prompts` subset (stream/subset)
5. Optional: BabyLM, CMU/CSLU/OGI Kids

## Example download commands (run later, after approval)

```bash
# inside ResearchPaper
python3 -m pip install --upgrade datasets huggingface_hub
mkdir -p data

python3 - <<'PY'
from datasets import load_dataset
# tiny first
for name, cfg in [
    ("thu-coai/SafetyBench", None),
    ("natolambert/xstest-v2-copy", None),
    ("GEM/FairytaleQA", None),
]:
    print("loading", name)
    ds = load_dataset(name, cfg) if cfg else load_dataset(name)
    print(ds)
PY
```

Keep `data/` out of git; record dataset versions/revisions in a `data/README.md`.
