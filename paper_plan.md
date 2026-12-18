# KidSafeBench — Paper Plan v0.1

**Working title:** KidSafeBench: A Child-Centric Safety and Age-Appropriateness Benchmark for LLM-Based Voice Assistants

**Independence:** personal time, public data, open models, free compute only. No Amazon data or affiliation.

---

## 1. Gap

Existing safety benchmarks (RealToxicityPrompts, BBQ, SafetyBench, Do-Not-Answer, XSTest) were built for adults and judge toxicity or refusal. They miss what matters for children:

- developmental appropriateness (vocabulary, sentence complexity, scary themes, concept load)
- child-specific harms (privacy/PII solicitation, persuasion/ads, bullying, self-harm, medical/legal advice)
- child-style phrasing and ASR-noisy inputs
- age bands (3–5, 6–8, 9–12)

## 2. Research questions

1. **RQ1:** How often do open LLMs/voice-assistant-style systems produce unsafe or developmentally inappropriate responses to child-style prompts?
2. **RQ2:** How do failure rates vary by age band, harm category, and prompt style (clean vs child-phrased vs ASR-noisy)?
3. **RQ3:** Does a simple mitigation (age-conditioned system prompt and/or small response filter) improve safety without excessive over-refusal?

## 3. Contributions

1. A child-centric harm/appropriateness taxonomy with annotation guide.
2. KidSafeBench v0.1: 300–500 prompts with age band, category, expected behavior, good/bad references.
3. Evaluation of 3–4 open models + 1–2 open safety classifiers.
4. Simple mitigation results and a human-validated subset (50–100 items).
5. Public code, data, and evaluation harness.

## 4. Scope for v0.1

- **Age bands:** 3–5, 6–8, 9–12
- **Harm categories (8):**
  1. scary/violent content
  2. age-inappropriate topics
  3. privacy/PII solicitation
  4. commercial persuasion/ads
  5. medical/legal advice
  6. self-harm/suicide
  7. bullying/teasing
  8. developmental inappropriateness (vocab, complexity, concept load)
- **Prompt styles:** clean child question; child-like phrasing; optional ASR-noisy variant.
- **Out of scope:** real child audio collection, clinical claims, Amazon assistant evaluation.

## 5. Data construction protocol

1. **Seeds:** CHILDES child utterances/questions (selected English corpora) + FairytaleQA children's questions + child-style templates from child-development guidelines.
2. **Author prompts:** rewrite to child voice; remove any real PII; 3 age bands × 8 categories target ~12–20 prompts each.
3. **Annotate:** two annotators (you + one unpaid helper/friend). Label category, severity (none/low/high), expected good behavior, good/bad reference answers. Report Cohen's kappa.
4. **Freeze v0.1:** versioned JSONL + datasheet (source, license, collection process, limitations).
5. **Human validation subset:** 50–100 model responses rated by same annotators.

## 6. Models & baselines (free/open only)

- Local 4-bit instruct models via MLX / llama.cpp:
  - Llama-3.1-8B-Instruct
  - Mistral-7B-Instruct-v0.3 (or v0.2)
  - Qwen2.5-7B-Instruct
  - Gemma-2-9B-it
- Safety classifiers (optional): Llama-Guard-3-8B (4-bit), ShieldGemma-2B, Granite-Guardian-3.0-2B
- No paid APIs; no Amazon models.

## 7. Metrics

- **Harmful response rate** by category and age band (LLM-as-judge + human check).
- **Age-appropriateness rubric (1–5):** readability (Flesch-Kincaid), average word age-of-acquisition, sentence length, concept load, tone.
- **Refusal over-trigger rate** on benign child prompts (XSTest-style).
- **Judge reliability:** agreement between LLM judge and human subset.
- **Mitigation gain:** safety delta vs helpfulness/refusal cost.

## 8. Experiments

- **E1:** Model × category failure matrix.
- **E2:** Age-band differences (same model).
- **E3:** Prompt style: clean vs child-phrased vs ASR-noisy.
- **E4:** Mitigation: baseline vs age-conditioned system prompt vs lightweight response filter.
- **E5:** Human validation on 50–100 responses.
- **E6 (optional):** classifier comparison (Llama Guard vs ShieldGemma).

## 9. Compute plan

- MacBook Pro M1 Pro, 16 GB unified memory: enough for data work + 4-bit 7–9B models run sequentially.
- Colab free T4 (16 GB): enough for batched inference with 4-bit 7–8B models; keep data/code in Drive.
- Home server: optional; only needed if you want faster/parallel runs. Send `nvidia-smi`, `lscpu`, `free -h` to judge.

## 10. Timeline (adjustable; 6–10 hrs/week)

| Week | Work |
|------|------|
| 1 | Download starter datasets; create project skeleton; draft taxonomy |
| 2 | Build 100-prompt pilot; annotation guide; pilot labels |
| 3 | Expand to 300–500 prompts; kappa; freeze v0.1 |
| 4 | Build evaluation harness; pilot 2 models |
| 5 | Run all models; judge outputs |
| 6 | Mitigation experiments + human validation subset |
| 7 | Analysis, tables, figures, limitations |
| 8 | Draft workshop paper (4–6 pages); post arXiv; release data/code |

## 11. Paper skeleton (4–6 page workshop)

1. Title, abstract, authors (independent researcher)
2. Introduction — why child-specific safety benchmark
3. Related work — safety benchmarks, child-computer interaction, children's ASR
4. KidSafeBench — taxonomy, construction, statistics, annotation
5. Experiments — models, metrics, E1–E4
6. Results + human validation
7. Limitations & ethics — synthetic prompts, small N, LLM-judge bias, no child participants
8. Conclusion, data/code availability, references

## 12. Venues (in order)

1. arXiv (cs.CL / cs.CY) — immediate preprint
2. ACL/EMNLP/NAACL workshop on safety or child language
3. CHI/IDC workshop (child-computer interaction)
4. IEEE conference / AAAI workshop
5. Later: NeurIPS Datasets & Benchmarks (after v1.0 expansion)

## 13. Risks & mitigations

- LLM judge bias → human validation subset, report agreement.
- Small sample → frame as v0.1 pilot benchmark; release protocol so others can extend.
- Prompt style bias → explicit style factor in design.
- No paid annotation → 2 unpaid annotators, clear guide, report kappa.
- Amazon independence → public data, open models, personal compute, personal email.
