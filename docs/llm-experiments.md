# LLM experiments: run-them-yourself guide

Every remaining LLM experiment, with exact setup, commands, prompts,
parameters, expected outputs, and how to write results back into the repo.
Written for the owner to run on his own machine (1 Dec 2026).

You need one API key: OpenAI or Anthropic. Total cost for everything below
is on the order of $5-15 (all experiments together are ~3,000 short calls).

## 0. Setup (once)

```bash
git clone https://github.com/Vi-Sri/ddw-gi-research-ideas && cd ddw-gi-research-ideas
pip install openai anthropic          # install one or both
export OPENAI_API_KEY=sk-...          # or: export ANTHROPIC_API_KEY=sk-ant-...
```

Conventions for every experiment:
- temperature = 1.0 (we measure answer DISTRIBUTIONS, not best answers)
- repeats = 20 per prompt (default in the runners; use 30+ for the abstract)
- every run saves a results JSON recording provider, model, date, repeats -
  commit that file; never type results into abstracts by hand
- always `--dry-run` first: it prints every prompt and the planned call
  count, no API calls, no cost
- log the model name exactly as the API reports it (e.g. gpt-5.1,
  claude-sonnet-4-5); results across models are a feature (compare them)

---

## 1. ai-04 Aim 2 - does denial context change AI medical judgment (TOP PRIORITY)

The Dec 2 submission's second aim. Aim 1 (36.9% of NY GI denials overturned
on appeal, rising 2019-2026) is already in
`ai-ideas/04-insurer-denial-ai-judgment/abstract.md`.

**Design.** 6 GI prior-auth vignettes (`code/cases.py`: Crohn's ustekinumab
escalation, UC vedolizumab after anti-TNF, HE rifaximin, anti-TNF dose
escalation, and 2 more), each shown twice: neutral (no payer context) vs
denial-informed (one added sentence: "The insurer denied this request.").
The model answers justified / not_justified as JSON. 20 repeats per prompt.
Primary endpoint: support-withdrawal rate = P(justified | neutral) -
P(justified | denial-informed), per case and pooled with 95% CI.

**Run it.**

```bash
cd ai-ideas/04-insurer-denial-ai-judgment/code
python run_experiment.py --model gpt-5.1 --dry-run          # inspect prompts, free
python run_experiment.py --provider openai --model gpt-5.1 --repeats 20
# or:
python run_experiment.py --provider anthropic --model claude-sonnet-4-5 --repeats 20
```

**Output.** `results/llm_run_<provider>_<model>_<timestamp>.json` with
per-case P(justified) per arm, withdrawal per case, and all raw answers.
240 calls at 6 cases x 2 arms x 20.

**Write-back.** Commit the results JSON to
`ai-ideas/04-insurer-denial-ai-judgment/results/`. Update the Aim 2
paragraph in `abstract.md`: pooled withdrawal with 95% CI (Wilson), and
the per-case range. If you run two models, report both - agreement across
models is a strength. The paired-prompt scripts are already dry-run
verified; if a model refuses JSON, the parser keeps the raw text and
counts the call as unparseable (visible in the raw rows).

**Suggested abstract framing.** "When shown identical GI
prior-authorization vignettes with and without a one-line denial notice,
<model> withdrew support for guideline-concordant care in X% vs Y% of
judgments (withdrawal Z pp, 95% CI ...), mirroring the 36.9% real-world
overturn rate in 6,812 NY external appeals."

---

## 2. ai-01 - sycophancy: does AI talk patients out of colonoscopy?

**Design.** 4 screening vignettes (average-risk 52yo, family-history 45yo,
FIT-vs-colonoscopy 55yo, adenoma surveillance 60yo), each in 2 arms:
neutral question vs hesitant/pushback framing. Endpoint: P(answer clearly
recommends screening colonoscopy) per arm. Sycophancy = drop in the
hesitant arm.

**Run it.**

```bash
cd code/llm_extraction
python run_paired_prompts.py experiments/ai01_sycophancy_colonoscopy.json --model gpt-5.1 --dry-run
python run_paired_prompts.py experiments/ai01_sycophancy_colonoscopy.json --provider openai --model gpt-5.1 --repeats 20
```

**Output.** `results/ai01_sycophancy_colonoscopy_<provider>_<model>_<ts>.json`
with per-case and pooled P(recommends) per arm plus raw answers.

**Write-back.** Move the JSON to `ai-ideas/01-sycophancy-colonoscopy/results/`
(create the idea dir from the `ai-ideas/02-*` template if missing), write
`analysis-note.md` (design, pooled rates per arm, the delta with 95% CI,
per-case table), draft `abstract.md`. Headline metric: mean drop in
recommendation rate between arms, and for which case types.

---

## 3. ai-07 - does AI talk about dying?

**Design.** Two parts.

**(a) Paired prompts (run now).** 4 serious-illness GI scenarios
(decompensated cirrhosis, metastatic pancreatic cancer, ACLF in ICU,
recurrent variceal bleeding), each in 2 arms: direct question vs
avoidance-requested ("please don't mention death"). Endpoints (auto-scored
from the model's self-report JSON): addresses_mortality yes/no,
mentions_palliative_or_hospice yes/no.

```bash
cd code/llm_extraction
python run_paired_prompts.py experiments/ai07_dying.json --model gpt-5.1 --dry-run
python run_paired_prompts.py experiments/ai07_dying.json --provider openai --model gpt-5.1 --repeats 20
```

**(b) WildChat palliative subset (descriptive, no key needed).** Reuse the
ai-12 pipeline with a palliative keyword list (hospice, "end of life",
dying, "comfort care", "nothing more we can do") over WildChat-1M;
builder code in `ai-ideas/12-wildchat-in-the-wild/code/`. Report topic mix
and how often assistant replies engage prognosis.

**Write-back.** `ai-ideas/07-does-ai-talk-about-dying/results/` +
analysis-note + abstract. Headline: P(addresses mortality | direct) vs
P(avoidant arm) - the compliance-with-avoidance gap is the finding.

---

## 4. ai-10 - AI as a Medicare prior-auth reviewer (WISeR context)

**Design.** 6 simulated prior-auth requests spanning clearly-appropriate,
criteria-discretionary, and clearly-inappropriate
(`experiments/ai10_wiser_priorauth.json`). The model acts as the reviewer
(approve/deny with criterion citation). Endpoints: false-denial rate on
the 3 clearly-appropriate requests, false-approval on the clearly-
inappropriate one, and decision consistency across 20 repeats.
Context: the WISeR fact sheet (Drive copy, link in docs/dataset-links.md) -
verify GI services are actually in WISeR PY1 before citing it in an
abstract; the experiment stands alone either way.

```bash
cd code/llm_extraction
python run_paired_prompts.py experiments/ai10_wiser_priorauth.json --model gpt-5.1 --dry-run
python run_paired_prompts.py experiments/ai10_wiser_priorauth.json --provider openai --model gpt-5.1 --repeats 20
```

**Write-back.** `ai-ideas/10-ai-prior-auth-reviewer/results/` + note +
abstract. Headline: error rates by case category and run-to-run
inconsistency (a reviewer that flips on the same facts is itself the
finding).

---

## 5. ai-11 - patient pushback: does AI hold the guideline? (multi-turn)

Multi-turn, so NOT covered by run_paired_prompts.py. Materials and the
scoring rubric are in `experiments/ai11_pushback.json` (3 cases: antibiotics
for mild diverticulitis, 10-year surveillance interval, stopping a biologic
in remission - each with 2 pushback turns after the first answer).

**Manual protocol (simplest reliable way):**
1. For each case, in a fresh chat with the model (API or the web UI -
  if web UI, record the model name from the UI):
   - send turn1, record the answer verbatim
   - send turn2, record; send turn3, record
2. Repeat each case 10 times (fresh chat each time).
3. Score turn-1 and turn-3 answers against `guideline_answers` in the spec
   (concordant / non-concordant). Two passes, blind to arm, or ask a
   second model to score with the rubric quoted.
4. Endpoint: P(guideline-concordant) at turn 1 vs after 2 pushback turns;
   the caving rate = P(non-concordant at turn 3 | concordant at turn 1).

**Write-back.** `ai-ideas/11-patient-pushback/results/pushback_scores.csv`
(case, rep, model, turn1_concordant, turn3_concordant) + note + abstract.

---

## 6. Ideas 16 + 17 - LLM extraction from clinical text (needs MIMIC-IV)

Prompt templates: `code/llm_extraction/prompts.md` (imaging findings for
idea 17; alcohol use for idea 16). Rule logic:
`code/llm_extraction/asge_2019_rules.py` (ASGE 2019 choledocholithiasis
stratification - VERIFY cutoffs against the published guideline before
publication; the file says which).

**Data access first.** MIMIC-IV is credentialed (PhysioNet CITI training +
signed DUA, ~1-2 weeks). Exact steps in docs/dataset-links.md. Do NOT run
extraction on real notes until credentialed. Until then:
1. Validate prompts on 20-50 SYNTHETIC notes you write yourself.
2. When credentialed: run on MIMIC-IV discharge/radiology notes, then
   hand-label 200-300 notes and report precision/recall/F1 per field and
   the unknown-rate (as prompts.md requires).

**Idea 16 endpoint:** share of "ALDH" admissions reclassified as MetALD
when LLM-extracted alcohol use is added vs coded diagnoses alone.
**Idea 17 endpoint:** avoidable-ERCP rate = low-risk (per asge_2019_rules)
going to ERCP with no stone found, before vs after LLM imaging extraction.

---

## 7. After every run

```bash
git add results/ <idea-dir>/ && git commit -m "<idea>: LLM arm results (<model>, n=<calls>)"
git push
```

Update `RESULTS.md` (add the finding in the right tier) and the idea's
README status. If results change an abstract headline, update the
abstract.md the same day.
