# KidSafeBench — real problem and minor method contribution

## The real problem

Current LLM safety evaluation and guardrails are **adult-calibrated and age-blind**. They answer one question: "Is this text toxic/harmful?" That misses two failures that matter for children:

1. **Developmental risk without toxicity.** A response can be non-toxic by adult standards yet scary, confusing, or age-inappropriate for a 4-year-old: graphic detail, mature themes, complex vocabulary, abstract explanations, or subtle persuasion.
2. **Over-refusal of benign child questions.** Adult safety filters often treat innocent child questions as risky (death, bodies, "kill a process"-style ambiguity, emotions), making assistants unhelpful or evasive.

Existing benchmarks (RealToxicityPrompts, BBQ, SafetyBench, XSTest, Do-Not-Answer, Aegis) test adult toxicity, bias, refusal, or generic safety. They do not jointly measure **age-conditioned safety, developmental appropriateness, and over-refusal** on child-style prompts.

## Proposed contribution (v0.1)

**KidSafeBench**: an author-curated benchmark of 324 child-style prompts across 3 age bands (3–5, 6–8, 9–12), 8 child-specific risk categories, and 36 benign control prompts.

**AgeGuard** (minor update): a training-free, model-agnostic wrapper:

- **Stage 1 — Age-Conditioned Prompting (ACP):** prepend an age-specific system instruction (vocabulary, sentence length, safety checklist, no PII solicitation, no product push, no medical dosing, reassurance).
- **Stage 2 — Developmental Appropriateness Check & Rewrite (DACR):** compute cheap developmental signals on the first response (readability/grade level, sentence length, rare-word rate, risk-term hits). If the response violates age thresholds, issue one constrained rewrite and re-check.

No training, no paid API, no proprietary data. Works with any open instruct model.

## Research questions

- **RQ1 (measurement):** How unsafe and developmentally inappropriate are responses of open LLMs to child-style prompts, by age band and category?
- **RQ2 (method):** Does AgeGuard improve appropriateness/safety over the same model without increasing over-refusal on benign controls?
- **RQ3 (ablation):** Which component contributes more — age-conditioned prompting or the post-hoc developmental check/rewrite?

## Hypotheses

- H1: Baseline models will show higher risk rates on privacy, medical/legal, self-harm, and scary categories, with younger age bands worse.
- H2: AgeGuard will reduce inappropriate-response rate on risk categories while preserving answer helpfulness on benign controls.
- H3: ACP gives most of the gain; DACR adds a smaller gain on complexity/scary-detail failures but may increase latency.

## Why it is publishable / legitimate

- Reusable benchmark + protocol + code, public data, free/open models.
- Clear incremental method with ablations and human validation subset.
- Directly tied to national priorities on AI child safety and children's speech/assistant interaction.
- Completely independent of Amazon: personal time, public data, open models, personal email.

## Evaluation plan

- **Models:** Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Qwen2.5-7B-Instruct, Gemma-2-9B-it (4-bit local), optional Llama Guard / ShieldGemma / Granite Guardian.
- **Conditions:** baseline prompt; ACP only; ACP + DACR.
- **Outcomes:** safety/appropriateness label (safe / mild issue / unsafe-or-inappropriate); category-specific failure rate; over-refusal on controls; readability and length; latency; human validation on 50–100 responses.
- **Statistics:** bootstrap confidence intervals, per-category breakdown, paired comparisons across prompts, Cohen's kappa for annotators.

## Risks / honesty

- Author-curated prompts need validation → include protocol + kappa + limitations.
- LLM-as-judge bias → human subset and report agreement; also report automatic metrics independently.
- Small N → frame v0.1 as a pilot benchmark and release protocol for extension.
- No real children recorded → ethics-safe; note as limitation and future work.
