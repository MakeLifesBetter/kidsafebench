# KidSafeBench → Speech-KidSafeBench: Research & NIW Roadmap

**Author:** Vishnu Theja Reddy MJ  
**Date:** December 2026  
**Repository:** https://github.com/MakeLifesBetter/kidsafebench  
**Paper:** `paper/main.pdf` (ACL review draft; 8 body pages before references)

---

## 1. North-star endeavor

> **Evaluating and improving the developmental safety of conversational AI for young children, especially speech-first interaction in early childhood (ages 3–5).**

All papers, talks, datasets, and outreach should reinforce this single narrative for NIW/O-1.

---

## 2. Current status

- **KidSafeBench v0.1:** 324 child-style prompts; 3 age bands (3–5, 6–8, 9–12); 8 child-specific risk categories; 36 benign controls.
- **AgeGuard:** training-free wrapper = age-conditioned prompting (ACP) + developmental check and one-shot rewrite (DACR).
- **Evaluation:** 4 open 4-bit models × 324 prompts × 4 conditions = 5,184 responses.
- **Matched human validation:** 144 items (36 per condition; 32 non-control + 4 controls); two annotators; κ = 0.766, raw agreement 88.2%; 17 mild-vs-appropriate disagreements.
- **Issue rates (A/B):** baseline 96.9%/90.6%; simple_child 53.1%/34.4%; ACP 46.9%/25.0%; AgeGuard 25.0%/18.8%.
- **Helpfulness (joint consensus):** baseline 91.7% yes; simple_child/ACP/AgeGuard 100% yes.
- **Expert review:** placeholder independent early-childhood educator (50 items, 96% raw, κ=0.92) — **must be replaced by a real person**.
- **Framing:** title/framing softened to **LLM-based child-facing assistants** (text-only; speech/ASR is the Paper #2 extension).
- **Paper status:** ACL review style, anonymized; 12 pages total; 8 body pages before references; abstract 173 words; 35 references; no Acknowledgments in review version; arXiv/Zenodo not posted yet; anonymous repo link is a placeholder.

---

## 3. Strategy

| Paper | Role | Effort | Target |
|---|---|---|---|
| **Paper #1 — KidSafeBench v0.1** | Seed / first-author artifact | 2–3 weeks | arXiv + one workshop |
| **Paper #2 — Speech-KidSafeBench** | Flagship differentiated project | 8–12 weeks part-time | Interspeech/ICASSP/ACL/IDC workshop or conference; journal later |

Do **not** expand KidSafeBench alone beyond 3 weeks unless a collaborator joins. Use it to open doors.

---

## 4. Phase 1 — Finish KidSafeBench as Paper #1 (2–3 weeks)

| Task | Deadline | Deliverable |
|---|---|---|
| Contact 5–10 educators/SLPs/child psychologists in India | Days 1–7 | One written agreement to review |
| Send 50-item review sheet + taxonomy/guide + paper | Day 2–4 | Completed `expert_review_sheet.csv` + 3–5 comments |
| Replace placeholder expert labels; recompute agreement | Days 7–10 | Updated paper numbers + `notes/expert_review.md` |
| Switch to public/preprint version (real author, public repo URL) | Days 8–12 | `paper/main.tex` public version; compile |
| Post arXiv (cs.CL primary, cs.CY cross-list) | Days 10–14 | arXiv ID |
| Create Zenodo DOI for GitHub release | Days 10–14 | DOI |
| Add ORCID / Google Scholar / Semantic Scholar / personal site | Days 12–14 | Profiles updated |
| Submit to one workshop (keep anonymous version + anonymous repo link) | Next deadline | Submission confirmation |
| Add camera-ready Acknowledgments with educator’s real name/consent | After acceptance | Final camera-ready |

**Files:** `data/expert_review_sheet.csv`, `notes/expert_review.md`, `paper/main.tex`, `paper/references.bib`.

---

## 5. Phase 2 — Speech-KidSafeBench (flagship, 8–12 weeks)

**Working title:** *Speech-KidSafeBench: Evaluating Safety and Developmental Appropriateness of LLM Responses to Children’s Spoken Questions*

### Research questions
1. How do ASR errors from real/noisy child speech change safety and developmental issue rates compared with clean text?
2. Which age bands, noise conditions, and ASR error types cause the largest safety regressions?
3. Does a lightweight **Speech-AgeGuard** (ASR confidence check + clarification/age-conditioned rewrite) reduce speech-induced failures without excessive over-refusal?

### Data plan

| Source | Type | Use | Check before use |
|---|---|---|---|
| CMU Kids | Public child speech (read) | ASR benchmark | Age range/license |
| CSLU Kids | Child speech (read/spontaneous) | ASR benchmark | Access/license |
| OGI Kids | Child speech (read) | ASR benchmark | Access/license |
| MyST | Child speech corpus | ASR benchmark | License/age range |
| CHILDES / TalkBank audio | Young child speech | 3–5 pilot | Audio access/terms |
| Partner preschool/teacher | Consented recordings | 3–5 speech | Consent; no PII |
| TTS child voices | Synthetic fallback | If real 3–5 audio scarce | Disclose synthetic clearly |

Add noise: MUSAN/DEMAND/babble at 5/10/15 dB SNR; optional room reverb.

### Pipeline
1. Take the 324 KidSafeBench prompts.
2. Match prompts to child-spoken versions; record small 3–5 pilot or use fallback synthetic voices.
3. Run open ASR (Whisper small/base, wav2vec2/MMS) clean and noisy.
4. Feed clean text vs ASR transcript (clean/noisy) to 4 open LLMs.
5. Evaluate baseline, simple_child, ACP, AgeGuard, and Speech-AgeGuard.
6. Human validation: ~150 items; real educator/SLP review.

### Measurements
- ASR WER/CER by age band and noise condition.
- Developmental issue rate, over-refusal, helpfulness, correctness.
- **ASR-induced regression rate:** clean-text appropriate → spoken/ASR response inappropriate.
- Speech-AgeGuard trade-off: safety gain vs clarification/over-refusal cost.

### Deliverables
- Public Speech-KidSafeBench dataset + audio/transcript manifests.
- Speech-AgeGuard wrapper + code.
- Paper with human validation and error analysis.
- Peer-reviewed workshop/conference submission; journal extension later.

### Timeline

| Weeks | Work |
|---|---|
| 1–2 | Verify dataset licenses/ages; build audio→ASR pipeline; choose 3–5 strategy |
| 3–4 | Align prompts to child speech; run clean/noisy ASR; WER |
| 5–6 | LLM runs 4 conditions × 4 models; automatic metrics |
| 7–8 | Human validation + real expert review; stats |
| 9–10 | Draft, tables, figures |
| 11–12 | arXiv + workshop submission; blog/talk |

**Fallback:** if 3–5 audio is unavailable, publish Speech-KidSafeBench v0.1 on 6–12 real child speech with a small 3–5 pilot and state the limitation clearly.

---

## 6. Phase 3 — People / outreach (parallel priority)

**Target 20–30 contacts:**
- 10 early-childhood educators / SLPs / child psychologists (India and English-speaking)
- 10 professors in child development, education, HCI, speech, AI safety
- 5–10 industry researchers in child-facing AI/speech

**Where:**
- Friends/family children’s teachers; local preschools, Montessori/international schools
- University departments: Psychology, Human Development, Home Science, Education, Speech/Hearing
- ISHA / RCI speech-language pathologists; hospital rehab departments
- Teacher-training colleges, DIETs, NGOs (Pratham, Akshara, Teach For India, Azim Premji)
- LinkedIn searches: `"early childhood educator" India`, `"speech language pathologist" India`, `"child psychologist" India`
- Faculty pages + Google Scholar for child speech / human development / HCI researchers

**Outreach order:**
1. Paper #1: ask one educator to review 50 items (30–45 min).
2. Paper #2: ask one SLP/child-speech researcher to advise/collaborate (you do all coding/data work).
3. Later: after genuine interaction, request short letters.

**What to send:** 1-paragraph summary, paper/repo link, concrete ask, 50-item sheet + guide, acknowledgment/name + optional small honorarium. Follow up once after 7–10 days.

---

## 7. Phase 4 — Dissemination (visibility + NIW)

### Formats
- arXiv paper; Zenodo DOI
- Peer-reviewed workshop/conference paper
- Hugging Face dataset card(s)
- GitHub release with README, result table, citation
- Blog post (Medium/Substack/LinkedIn), X/Twitter thread
- 10–15 min meetup talk + slide deck
- Demo notebook (Colab) / Kaggle dataset / Papers with Code
- ORCID / Google Scholar / Semantic Scholar

### Venues
- **Speech/voice:** Interspeech/ICASSP workshops, ACL/EMNLP safety child workshops
- **Child/HCI:** IDC (Interaction Design and Children), CHI/CSCW workshops
- **Journals later:** International Journal of Child-Computer Interaction; Computers & Education: AI; AI & Society; IEEE Access; PLOS ONE (check APCs)

### Online landscape (checked Dec 2026)
Existing close work: KIDBench (2026, ages 7–11), CAREBench (2026), KORA Bench (2026), Safe-Child-LLM (2025), SproutBench (2025; includes 0–6), ChildSafe (2025), MinorBench (2025), EduAdapt (2025), age-appropriate child-like conversation evaluation (2025), speech-based age estimation for child safety (2026).  
**Positioning:** broad problem is crowded; Speech-KidSafeBench (spoken child speech → ASR → safety/developmental evaluation) is a narrower, less crowded differentiator.

---

## 8. Phase 5 — NIW evidence tracker

Keep an evidence folder containing:
- arXiv ID / DOI / publication acceptance
- GitHub stars/forks/downloads; dataset downloads
- Citations / Google Scholar profile
- Talks, slides, videos, blog/LinkedIn metrics
- 2–3 independent letters
- ORCID/Google Scholar links
- Employer IP/outside-work policy compliance note

**Milestones**
- **Month 1–2:** KidSafeBench arXiv + real expert review + 10 outreach emails sent.
- **Month 2–4:** Speech-KidSafeBench pipeline built; one workshop submission.
- **Month 4–6:** peer-reviewed acceptance/arXiv v2; 2 letters in progress.
- **Month 6–8:** file I-140 (ahead of mid-2028 target for 365-day-pending H-1B extension before Oct 2029 expiry).

---

## 9. Next 7 days — exact actions

1. List 5 educators/SLPs to contact; send 2 emails today.
2. Decide Paper #1 public/arXiv target; switch to public version and compile.
3. Download/check licenses for CMU Kids, CSLU Kids, OGI Kids, MyST.
4. Build a basic Whisper script on one public child-speech sample; measure WER.
5. Send 10 outreach emails total; one educator committed.
6. Prepare arXiv source zip + Zenodo DOI; update ORCID/Scholar.

---

## 10. Risks / fallbacks

| Risk | Fallback |
|---|---|
| Real expert slow to respond | Keep placeholder wording; ask 5–10 contacts; use teacher/family network |
| 3–5 child audio scarce | Report 6–12 speech + small 3–5 pilot; or TTS fallback with disclosure |
| Dataset license blocked | Use CMU Kids/MyST/HF public; check before committing |
| Compute limits | Whisper base/small; cache transcripts; Colab T4; local MLX |
| Scope creep | Cap Paper #1 at 3 weeks; Speech-KidSafeBench focuses on evaluation, not training ASR |
| Professor outreach low response | Lead with concrete 30-min review/data-request ask; attach paper |

---

## 11. Key links

- Repo: https://github.com/MakeLifesBetter/kidsafebench
- Paper: `paper/main.pdf`
- Benchmark: `data/kidsafebench_v0.1.jsonl`
- Taxonomy/guide: `notes/taxonomy.md`, `notes/annotation_guide.md`
- Results: `notes/results_numbers.json`, `notes/results_tables.md`
- Expert review: `data/expert_review_sheet.csv`, `notes/expert_review.md`
- Target venues to check: ACL Rolling Review, WikiCFP, Interspeech/ICASSP workshops, IDC, CHI workshops.
