# Coding-agent prompt: finish ALL the DDW ideas and abstracts

Paste the block below into Claude Code / Codex / your coding agent.
Everything in it is verified against the repo state and the official DDW
2027 submission guidelines (ddw.org, checked 1 Dec 2026).

---

You are picking up an active GI-research idea factory. Work inside the
repo and commit to `main` as you go.

## Mission

Analyze EVERY idea in this repo deeply and produce as many successful,
submittable DDW abstracts as possible. Do not pick one winner up front and
do not abandon an idea because it looks weak on paper: run the analysis,
and let the strength of the evidence (effect size, statistical
significance, robustness to confounding) decide which abstracts are
strongest. An honest null with airtight methods is a submittable abstract
here; a positive with unaddressed confounding is not.

Time-critical: the DDW 2027 abstract deadline is **Wednesday, Dec 2, 2026,
21:00 Eastern**. ai-idea #4 (insurer denials x AI judgment) is the
owner's intended Dec 2 submission, so its Aim 2 LLM experiment is the
single time-critical item. Everything else is breadth: keep going idea by
idea until every feasible study has a rigorous analysis and a DDW-format
abstract.

## Workspace setup

Full setup, keys and data locations: see `docs/agent-setup.md`. Quick start:

```bash
git clone https://github.com/Vi-Sri/ddw-gi-research-ideas.git
cd ddw-gi-research-ideas
python3 -m venv .venv && source .venv/bin/activate
pip install numpy matplotlib pandas pyarrow statsmodels  # pyarrow for parquet shards
export OPENAI_API_KEY=...   # I will provide this (or ANTHROPIC_API_KEY) for the LLM arms
```

The repo is PUBLIC (MIT). NEVER commit patient-level data, the raw NY DFS
CSV, or any raw restricted extract - aggregates and code only.

## Read these files first, in order

1. `HANDOFF.md` - repo map, what's done, the work queue, reusable
   pipelines (FAERS, NHAMCS, CMS API, SDUD, WONDER, WildChat, NHANES),
   and every known data trap.
2. `PROJECT_STATE.md` - per-abstract completion checklist.
3. `RESULTS.md` - canonical record of every result (effect sizes, CIs,
   p-values, named confounders). If a status table disagrees with
   RESULTS.md, RESULTS.md wins.
4. `docs/llm-experiments.md` - the remaining LLM experiments, written as
   run-them-yourself protocols (~$5-15 of API calls total).
5. `docs/dataset-links.md` - every dataset: canonical URL, access route,
   Drive mirror location with rejoin instructions, and the dataset-to-idea
   mapping.
6. For whichever idea you touch: its `ideas/NN-slug/` (or
   `ai-ideas/NN-slug/`) README.md, datasets.md, methodology.md, and
   analysis-note.md.

## DDW 2027 submission rules (verified from ddw.org/presenters/submit-an-abstract/abstract-submission-guidelines, 1 Dec 2026)

- Submission site closes **Dec 2, 2026, 21:00 ET**. No edits to abstracts
  or author strings after the deadline. $70 nonrefundable fee per abstract.
  New for 2027: single sign-on; the submitting author creates an account
  and verifies email first.
- Title: max **255 characters** including spaces, FULLY CAPITALIZED, no
  author or institution names.
- Body: max **2,900 characters including spaces**. Headings are optional;
  if used they count toward the limit. Content inside tables or images
  does NOT count toward the limit.
- Up to **2 images** per abstract: gif, png, tiff, jpg, jpeg only. PDFs
  are NOT accepted. A table must be submitted as an image file. Images are
  published as submitted - no editing marks, no large borders.
- Abbreviations: define at first use, max 3 nonstandard abbreviations
  (IUBMB nomenclature). Drug names: nonproprietary (generic) only, not
  capitalized.
- Eligibility: not published or accepted for publication (article or
  manuscript) as of Dec 2. Prior submission/presentation at other meetings
  must be declared during submission. Trials in progress are eligible only
  with interim results. Case reports go to the Training and Education
  track, poster only, trainee presenter.
- Relevant categories include the per-track "AI Applications in ..."
  categories (IBD, Colorectal, Liver, Endoscopy, Esophagus, Biliary),
  plus the organ-specific clinical categories. Pick the closest category
  per abstract and list it at the top of the abstract file as a comment.

Format every abstract as DDW-ready text (title line in ALL CAPS, then a
single body of <= 2,900 characters) in the idea's `abstract.md`, with the
character count stated at the top so I can verify at a glance.

## Statistical and causal standards (apply to every study)

Every number in an abstract must have: an effect size, a 95% CI, and an
n. Match the estimator to the design:

- FAERS/disproportionality: ROR with 95% CI (log method), deduped
  primaryid+caseid base, suspect-role drugs only (PS/SS). Phrase as
  "disproportionality signal" - FAERS has no denominators, so never
  incidence, and a significant ROR is not a clinical effect claim.
- Survey data (NHAMCS, NHANES): design-consistent weighted estimates,
  Taylor-linearized SEs; flag any cell below NCHS reliability thresholds
  and pool where cells are thin.
- Billing/utilization: difference-in-differences with a named control
  group; state the parallel-trends assumption and show pre-trends in a
  figure where possible.
- Panel/time series: fixed effects via within-transform or equivalent,
  clustered standard errors; state the clustering level.
- LLM experiments: paired designs (same case, two framings), report the
  paired effect (McNemar or paired proportion difference with CI), model
  name + date logged, prompts verbatim from the protocol files.

Confounding - every abstract must name its top 2-3 confounders and say
what was done about each. Use the toolbox, in rough order of preference:
1. Internal controls: within-class comparators (e.g., nortriptyline as
   the null comparator for amitriptyline), indication-restricted frames,
   outcome-specific nulls, negative-control exposures/outcomes.
2. Counterfactual reasoning: state the causal estimand in one sentence
   ("the effect of X on Y compared with Z, in population P"), then say
   exactly which comparison in the data approximates that counterfactual
   and where it breaks. If a target-trial emulation frame fits, sketch
   the trial (eligibility, assignment, follow-up) in the methods note.
3. Adjustment/stratification: age/sex stratified RORs, multivariable
   models where the data support them; report stratified results when a
   stratum changes the conclusion.
4. Sensitivity checks: at minimum one per study (alternative drug-set
   definition, alternative outcome PT set, alternative control group,
   leave-one-period-out). Put them in the analysis note; the abstract
   cites the one that matters.

Power and honesty: if a study is underpowered, say so with numbers
(detectable effect at 80% power) rather than claiming absence. If the
data cannot answer the question, write the abstract as a measurement or
methods finding and name the dataset that could answer it (the repo does
this for ideas 15, 01, 09 - match that pattern).

## Figures and abstract PDFs

- Each abstract gets 1-2 publication-quality figures (they are the images
  DDW allows): forest plots for stratified RORs, trend plots for time
  series, DiD event-study plots for billing work. matplotlib, 300 dpi
  PNG, no chartjunk, labeled axes with units, readable at 9 cm width.
- Pixel-check every figure after generating it (open the PNG and look at
  it) before committing.
- For my own review, also render each abstract as a neat one-page PDF
  (title, authors placeholder, structured abstract text, figures embedded,
  one line of key stats). pandoc or LaTeX is fine; keep the template in
  `code/abstract_pdf/`. (The DDW submission itself is text + image
  uploads, not a PDF - the PDFs are my review copies.)

## Data inventory (all links + where the data actually is)

Public/canonical sources and Drive copies are all in
`docs/dataset-links.md`. The working inventory as of 1 Dec 2026:

READY NOW (Drive mirror folder, private:
https://drive.google.com/drive/folders/1kDLxu7Hc6PgDNfYzATPw3ZWqMVaolRCU
- rejoin any split file with `cat name.part* > name`):

- FAERS 2023Q4-2025Q2 (7 quarterly ASCII zips, split) - ideas 01, 02, 03,
  06, 08, 09, 11. Public source: https://fis.fda.gov/extensions/FPD-QDE-FAERS/FPD-QDE-FAERS.html
- NHAMCS ED 2018-2022 + SAS layouts - idea 07. Public: https://www.cdc.gov/nchs/nhamcs/
- CDC WONDER D76 cirrhosis extract (10,311 rows) - idea 15. Public: https://wonder.cdc.gov/ucd-icd10.html
- NOAA nClimDiv statewide temps - idea 15. Public: https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/statewide/mapping
- CMS Part D rifaximin 2024 extract (10,439 rows) - ideas 20, 22. API: https://data.cms.gov/data-api/v1/dataset/9552739e-3d05-4c1b-8eff-ecabf391e2e5/data
- CMS Medicaid SDUD Xifaxan extracts 2023-2025 - idea 22. Portal: https://data.medicaid.gov (conditions[] filter syntax ONLY - see HANDOFF.md)
- WildChat-1M all 14 shards (141 parts) - ai-12, ai-01, ai-07. Public: https://huggingface.co/datasets/allenai/WildChat-1M
- LMSYS-Chat-1M all 6 parquets (60 parts) - ai-01, ai-07. Gated: https://huggingface.co/datasets/lmsys/lmsys-chat-1m (access already granted on the owner's HF account)
- Kaggle bowel sounds x2 (29 parts) - ai-06. https://www.kaggle.com/datasets/robertnowak/bowel-sounds and https://www.kaggle.com/datasets/akjt007/bowel-sounds
- NSDUH 2024 TSV + R bundles (4 parts) - reference prevalence. Public: https://www.samhsa.gov/data/
- MIMIC-IV v3.1 (hosp + icu, sha256-verified, ~10.6 GB compressed) -
  ideas 04, 12, 16, 17, 23 (01, 11 also reference it). Credentialed:
  https://physionet.org/content/mimiciv/3.1/ (owner's PhysioNet account
  is credentialed; BigQuery access also granted: mimiciv_v3_1_hosp / icu)

In the owner's other private Drive folder
(https://drive.google.com/drive/folders/1ucKFdCoLnZRgRKah0qT6NLD6LAEMzVZJ):
NY DFS GI appeals metadata CSV (6,812 rows - ai-04; do NOT commit raw),
NHANES 2021-23 ALQ/LUX/DEMO .xpt (ai-02), WildChat shard-0 GI subset
(369 conversations), llm-excess-vocab code+results (ai-03), figshare
bowel-sound MP3 conversions + annotations (ai-06), CMS WISeR fact sheet
(ai-04 Aim 2, ai-10).

Fully reproducible without any download: PubMed corpus (ai-03) via
`ai-ideas/03-ai-written-abstracts/code/fetch_pubmed.py`; CMS Part B
(idea 19) via the data.cms.gov API pattern in HANDOFF.md.

GATED - need the owner's credentialing steps (exact route per dataset in
docs/dataset-links.md, "Cannot be downloaded" section): HCUP NIS/SID/NRD
(purchase + his DUA), TriNetX (institutional), VA VINCI (VA collaborator),
Truveta, Premier/PINCAI, Vizient, OPTN/SRTR, NLST (NCI CDAS), T-MSIS
(ResDAC), All of Us, SEER (fast e-sign), CLIF Consortium, ERA5 (free CDS
account), TikTok/Meta researcher access, MIMIC-IV-Note + eICU-CRD
(PhysioNet credentialing covers MIMIC-IV already; eICU needs its own DUA).
No open manometry dataset exists anywhere - ai-05 stays blocked unless a
motility lab collaborates.

## Work queue

1. **ai-04 Aim 2 (time-critical, Dec 2)**: paired-prompt LLM experiment
   per `docs/llm-experiments.md` section 1 and
   `ai-ideas/04-insurer-denial-ai-judgment/code/run_experiment.py`
   (dry-run verified). DFS case pages have metadata only - use the
   constructed clinical vignettes in the code's protocol comments. Drop
   the pooled result + CI into the marked paragraph of the abstract and
   finalize it.
2. **Every completed analysis without a finished abstract**: PROJECT_STATE.md
   has the checklist; several drafts are submittable as-is after a
   character-count pass against the DDW rules above.
3. **Remaining LLM arms**: ai-01 (sycophancy x colonoscopy), ai-07 (AI
   talks about dying; reuse the ai-12 WildChat subset builder), ai-10
   (AI as Medicare prior-auth reviewer - verify GI services are in WISeR
   PY1 before citing), ai-11 (guideline hold under pushback). Protocols in
   docs/llm-experiments.md sections 2-5; each ends in a DDW abstract.
4. **Extensions of finished analyses** (HANDOFF.md 3c): FAERS age/sex
   stratified RORs for ideas 08, 03, 11; ai-12 per-model and per-year
   red-flag analysis; idea 07 survey-correct CIs.
5. **Gated-data studies**: only where access already exists (MIMIC-IV:
   ideas 04, 12, 16, 17, 23 - notes require the MIMIC-IV-Note DUA, which
   the owner HAS signed; validate LLM extraction on synthetic notes first,
   then hand-label 200-300 and report P/R/F1 per prompts.md). For the
   rest, confirm the gated dataset is named in the analysis note as the
   definitive design and move on.
6. Keep RESULTS.md and PROJECT_STATE.md current as you land each result.

## Working rules

- Every analysis ships: analysis-note.md (or updated abstract.md),
  results/*.json (machine-readable), figures/*.png (pixel-checked), code/
  that runs end-to-end.
- Commit style: imperative subject with the headline number
  (e.g. "ai-01: paired colonoscopy prompts - 23% drop in completed referrals").
  Author "Instinct Agent <agent@instinct.com>" if you are an agent.
- Keep LLM prompts verbatim from the protocol files; log model name + date
  in every results JSON.
- RESULTS.md is canonical - update it when a number changes.

Start by reading HANDOFF.md and PROJECT_STATE.md, then give me your plan
for ai-04 Aim 2 and the order you will take the rest.
---
