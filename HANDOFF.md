# HANDOFF - for coding agents (Claude Code, Codex, or any LLM pair-programmer)

You are picking up a GI-research idea factory. Everything already run is
committed; your job is to finish what remains. Read this file first, then
`RESULTS.md` (every result with stats), then the per-idea `datasets.md` /
`methodology.md` / `analysis-note.md` for whatever you touch.

Repo: https://github.com/Vi-Sri/ddw-gi-research-ideas (public, MIT).
Owner: Srinivas Venkat (Vi-Sri), GI fellow. Hard deadline behind this work:
DDW abstract submission 2 Dec 2026 (ai-idea #4 is the submission pick).

---

## 1. Repo map

```
README.md            overview + real-data status table (may lag RESULTS.md)
RESULTS.md           MASTER RESULTS: every analysis, effect sizes, CIs,
                     p-values, confounders, sorted by strength. Start here.
HANDOFF.md           this file
docs/dataset-links.md  every dataset: canonical URL, access route, Drive copy
docs/data-access/    Drive folder inventory + dataset properties
datasets.md          per-idea dataset/access/variables (first list)
strategies.md        per-idea study design (first list)
novelty_report.md    novelty screen per idea
ideas/NN-slug/       the 23 DDW-topic studies
  README.md          question, novelty, status
  datasets.md        where the data lives (public or gated, named source)
  methodology.md     planned design
  analysis-note.md   what was actually run + result (when executed)
  abstract.md        DDW-format abstract draft (where one exists)
  code/ results/ figures/
ai-ideas/NN-slug/    the 11 AI-in-GI studies (same layout)
code/llm_extraction/ prompt templates for LLM arms (imaging, alcohol, ASGE)
code/stats/          dlnm_heat_template.R, target-trial cloning/censoring notes
papers/ pdf/         source PDFs (owner's topic lists)
```

## 2. What is DONE (do not redo; extend only)

18 analyses with real data are committed - full list with numbers in
RESULTS.md. Headlines:

- ai-04 Aim 1: NY DFS GI appeals, 36.9% of denials overturned, rising
  2019-2026 (trend p=7e-11), drug appeals 65.1%.
- FAERS positives (7-quarter base, 2,498,773 deduped cases): JAK x VTE in
  IBD (tofacitinib ROR 9.06), cefepime encephalopathy (ROR 35.7, 5.28x vs
  pip-tazo), IL-17 x de novo IBD (secukinumab 13.9), amitriptyline falls
  in 65+ (5.44, nortriptyline null).
- Idea 19 IV iron: post-FIRM formulation switch happened outside GI
  (DiD +6.0pp).
- ai-03: LLM signature vocabulary up 2.8x in 10 GI journals (22,752
  abstracts). ai-12: WildChat GI subset, assistants urge care in only
  20.6% of red-flag chats. ai-02: NHANES AUD/elastography recognition gap.
- Idea 07 NHAMCS ED opioids in DGBI; idea 13 CADe deskilling break-even
  model; idea 22 Medicaid rifaximin ($828.6M > Part D $774.4M); idea 20
  terlipressin measurement null; idea 15 heat x cirrhosis honest null;
  idea 06 stimulants underpowered null; ideas 01/09 unanswerable in FAERS.

## 3. What is LEFT (your work queue, priority order)

### 3a. LLM arms - need an API key (OpenAI or Anthropic), then just run
These are the highest-value remaining items. Protocols are written; most
have dry-run-verified code.

1. **ai-04 Aim 2 (TOP PRIORITY - the Dec 2 submission's second aim).**
   Paired-prompt experiment: present denial cases to an LLM as (a) insurer
   reviewer, (b) independent external reviewer; measure judgment shift;
   compare to the real 36.9% overturn rate. Code:
   `ai-ideas/04-insurer-denial-ai-judgment/code/run_experiment.py`
   (dry-run verified). Note: DFS case pages have metadata only, no
   clinical narrative - the experiment needs constructed vignettes
   (Crohn's/ustekinumab etc.) as written in the code's protocol comments.
   Then update `ai-ideas/04-insurer-denial-ai-judgment/abstract.md`.
2. **ai-01** sycophancy: paired prompts, does AI talk a hesitant patient
   out of colonoscopy. Protocol in the idea's README + `code/llm_extraction/prompts.md` style.
3. **ai-07** does AI talk about dying: paired prompts + WildChat
   palliative subset (subset builder already written for ai-12 - reuse).
4. **ai-10** AI as Medicare prior-auth reviewer (WISeR context, fact
   sheet in Drive - check GI services are in PY1 before citing).
5. **ai-11** patient pushback: multi-turn simulation, does AI hold the
   guideline under pressure.
6. **Ideas 16, 17** (first list): LLM note/imaging extraction for MetALD
   reclassification and avoidable-ERCP; prompt templates in
   `code/llm_extraction/prompts.md`; ASGE 2019 rule logic in
   `code/llm_extraction/asge_2019_rules.py`. MIMIC-IV notes require
   credentialed PhysioNet access - do NOT run extraction on real notes
   without it; validate on synthetic notes first, then hand-label 200-300
   and report P/R/F1 per field as prompts.md says.

Run pattern: `export OPENAI_API_KEY=...` (or ANTHROPIC_API_KEY), then the
script; keep prompts verbatim from the protocol files so runs are
comparable; log model name + date in results JSONs.

### 3b. Gated-data studies (request access, then run)
Each `ideas/NN/datasets.md` names the exact source. Short list:
- 04 UGIB Hb thresholds x CAD - EHR (MIMIC-IV/eICU)
- 05 ACLF-2026 vs EASL-CLIF - EHR cohort
- 10 early rifaximin before first HE - claims (Merative/Optum)
- 12 post-albumin AKI urine output - ICU EHR (MIMIC-IV)
- 14 liver on lung-screening CT - NLST (NCI CDAS)
- 18 NIS biliary drainage update - HCUP NIS (purchase)
- 21 early TIPS Baveno VII uptake - claims
- 22 outcome arm (rifaximin coverage -> TIPS/readmits) - T-MSIS via ResDAC
- 23 ACLF comfort measures - ICU EHR
- ai-05 manometry - no open dataset found (contact motility labs)
- ai-09 deepfake gastroenterologists - TikTok/Meta researcher access

### 3c. Extensions of finished work (cheap wins)
- FAERS age/sex-stratified RORs for ideas 08, 03, 11 (same pipeline, one
  extra join to DEMO).
- Idea 07: add 2023 NHAMCS file when released; report CIs via survey
  procedures (the current script uses design-consistent weights but
  Taylor SEs are TODO).
- ai-12: run the red-flag/urged-care analysis per model (GPT-3.5 vs 4)
  and per year.
- Idea 15: if HCUP SID access lands, daily admissions x PRISM daily heat
  (template: `code/stats/dlnm_heat_template.R`).

## 4. Pipelines (reusable machinery - read before rebuilding)

### FAERS pipeline (ideas 01, 02, 03, 06, 08, 09, 11)
- Download 7 quarterly ASCII zips (2023Q4-2025Q2) from the FDA FPD-QDE
  page (URL in docs/dataset-links.md). ~2.5M deduped cases.
- Extraction is streaming awk/grep over the zips, NOT a database import:
  pattern in `ideas/06-adhd-stimulants-ischemic-colitis/code/faers_ror.py`.
  Steps: unzip -p | build DEMO dedup base (primaryid+caseid, keep latest
  report version) -> suspect-role drug rows per drug set -> outcome PT
  sets (colitis/VTE/encephalopathy/fall+fracture TSVs already specified
  per idea) -> 2x2 -> ROR with 95% CI (log method).
- Drug identification: match generic names on SUSPECT rows only
  (role_cod = PS/SS). For drug CLASSES, prefer structured fields over
  name strings.
- Known traps: (1) name matching misses combination products - use
  Multum therapeutic categories where available (see NHAMCS note);
  (2) FAERS has no denominators - report ROR, never incidence;
  (3) dedup before counting or you double-count follow-up reports.

### NHAMCS (idea 07)
- Fixed-width ED files 2018-2022 + SAS layouts (ed{yy}inp.txt) from NCHS.
- Opioid flag: Multum categories 060/191 in RX*CAT* variables.
  Drug-name d-code matching UNDERCOUNTS combination products - do not
  use it. Apply PATWT survey weights; flag cells under NCHS reliability
  thresholds (the DGBI year cells are n=22-34 - report pooled, flag years).

### CMS data.cms.gov API (ideas 19, 20, 22)
- Pattern: https://data.cms.gov/data-api/v1/dataset/{uuid}/data with
  server-side filters + size=5000 pages + offset. UUIDs for Part D
  2023/2024 in docs/dataset-links.md.
- Part B idea 19: formulation proxy by HCPCS; specialty attribution by
  billing specialty (a known confounder - see RESULTS.md).

### Medicaid SDUD (idea 22)
- data.medicaid.gov DKAN datastore: ONLY conditions[i][property/value/
  operator] filter syntax works; filter[field][value]= is silently
  ignored and returns unfiltered pages. Working code:
  `ideas/22-rifaximin-medicaid-coverage-tips/code/pull_sdud.py`.
- State code XX = small-cell suppressed-state aggregate; utilization_type
  splits FFS (FFSU) vs managed care (MCOU); recent quarters lag.

### CDC WONDER (idea 15)
- The D76 API refuses state-level grouping; drive the interactive form
  (browser automation) and parse the table. 2005+ NVSS microdata has no
  geography. National totals must be cross-checked against published
  counts (ours match: 23.4k in 1999, 47.4k in 2020).

### WildChat (ai-12, reusable for ai-01/07)
- 14 shards at HF (~230 MB each). Keyword-subset builder + topic/flag
  lexicons in `ai-ideas/12-wildchat-in-the-wild/code/`. Palliative subset
  for ai-07 reuses the same builder with the palliative keyword list.

### NHANES (ai-02)
- .xpt files merge on SEQN; apply exam weights; elastography reliability
  = IQR/med < 30%. Code in `ai-ideas/02-aud-liver-nhanes/code/`.

## 5. Environment and conventions

- The original runs used Python 3 stdlib + numpy + matplotlib only (no
  statsmodels); fixed-effects via within-transform. You may use
  statsmodels/linearmodels if available, but keep reported numbers
  reproducible from the committed code.
- Every analysis ships: analysis-note.md (or abstract.md), results/*.json
  (machine-readable), figures/ (pixel-check any figure you regenerate),
  code/ (runnable end-to-end).
- Commits: imperative subject, what + headline number; author
  "Instinct Agent <agent@instinct.com>" for agent commits.
- NEVER commit patient-level data or the raw NY DFS CSV (DFS
  redistribution terms) - aggregates only. The repo is PUBLIC.
- The owner's Drive folder (private):
  https://drive.google.com/drive/folders/1ucKFdCoLnZRgRKah0qT6NLD6LAEMzVZJ
  holds raw/subset data too large or restricted for the repo (25 MB
  per-file cap). Inventory: docs/data-access/ai-evaluation-datasets-drive.md.

## 6. Statistical reporting standards (match the existing abstracts)

- Report effect size + 95% CI + n for every claim; ROR for FAERS,
  weighted % for surveys, DiD for the billing study, beta with
  clustered SE for the panel.
- Name confounders explicitly per study (RESULTS.md has the pattern);
  use internal controls (within-class comparators, indication-restricted
  frames, outcome-specific nulls) wherever the design allows.
- Null results are publishable here: report what the data can and cannot
  answer and name the dataset that could (see ideas 15, 01, 09).
- p < 0.05 is not a license to claim clinical effect from FAERS; phrase
  as "disproportionality signal".

## 7. Decision log (why things are the way they are)

- Idea numbering: `ideas/` follows the owner's "DDW topics.pdf" (23
  ideas); `ai-ideas/` follows the 11-study evaluation PDF (numbering
  preserved, hence ai-04 first).
- ai-04 is the Dec 2 submission pick - its Aim 2 LLM arm is the single
  most valuable unfinished item.
- Opioids via Multum categories, not names (combination products).
- SDUD via conditions[] syntax (filters silently ignored otherwise).
- WONDER via browser, not API (API refuses state grouping).
- Terlipressin: Part D structurally blind to inpatient drugs - reported
  as a measurement finding, not a failed search.
- Status tables in README.md / ai-ideas/README.md may lag RESULTS.md;
  RESULTS.md is canonical.
