# Results master document

Every analysis run for this project, sorted by strength of result, with full
methods, effect sizes, confidence intervals, p-values, confounding factors,
and pointers to code, results JSON and figures. Compiled 1 Dec 2026.

Two idea lists live in this repo: the 23-idea DDW topics list (`ideas/`) and
the 11-study AI-in-GI evaluation list (`ai-ideas/`). Both are covered here.

How to read "strength": tier 1 = statistically strong positive findings on
real data with a drafted abstract; tier 2 = solid positives or descriptive
findings with caveats; tier 3 = models, utilization findings and measurement
findings; tier 4 = honest nulls; tier 5 = questions the available public data
cannot answer (with the dataset that could).

---

## Tier 1 - strongest results (abstract drafted)

### 1. ai-04 - Insurer denials under AI judgment: NY DFS external appeals (Aim 1)

**Question.** When insurers deny GI care and patients appeal to independent
external review, how often is the insurer wrong - and is that changing as
AI-assisted utilization review spreads?

**Data.** New York State Department of Financial Services external-appeal
database, all closed appeals with diagnosis category "Digestive System /
Gastrointestinal", 2019-2026, n = 6,812 appeals across 52 health plans.
Scraped from the public DFS portal (metadata only: diagnosis, treatment
category, plan, decision, year, agent, sex, age band).

**Results.**
- 36.9% of GI denials overturned on external appeal (95% CI 35.8-38.1);
  36.0% overturned in full, rest in part. n = 2,517 of 6,812.
- Rising trend: 23.6% (2019, n=428) to 44.8% (2026, n=969); Cochran-Armitage
  trend z = 6.52, p = 7.0e-11.
- Drug/formulary appeals overturned at 65.1% (95% CI 62.5-67.6) vs other
  categories, p = 8.4e-125 - the single largest subgroup gap.
- Commercial-plan appeals overturned more than Medicaid-managed-care appeals
  (41.3% vs 33.3%, p = 5.1e-11).

**Confounders and limits.** No denominator: these are appealed denials, not
all denials, so 36.9% is an upper bound on overall error (appeal selection).
Case mix may drift over years (trend could reflect who appeals, not reviewer
behavior). Metadata only - no clinical narrative, so severity cannot be
adjusted. NY-only; other states differ in appeal law.

**Files.** `ai-ideas/04-insurer-denial-ai-judgment/` - abstract.md,
results/summary.json, figures/, code/. Aim 2 (paired-prompt LLM experiment:
would an LLM reviewer agree with the insurer or the overturn?) has protocol
and dry-run-verified code in `code/` and waits on an LLM API key.

### 2. Idea 08 - JAK inhibitors x venous thromboembolism in IBD

**Question.** Is the JAK-inhibitor VTE risk (boxed warning from RA trials)
visible in IBD-use reports, and does it differ by molecule?

**Data.** FDA FAERS ASCII quarterly extracts, 2023Q4-2025Q2 (7 quarters),
2,498,773 deduplicated cases; suspect-drug role only. Outcome = MedDRA PTs
for DVT/PE/VTE; indication restriction via INDI_PT for IBD. Disproportionality
by reporting odds ratio with 95% CI.

**Results.**
- IBD-indication reports: tofacitinib ROR 9.06 (7.65-10.72), a=177 events of
  2,131 exposed; upadacitinib ROR 1.67 (1.38-2.03), a=121 of 6,489.
- All indications: tofacitinib 6.11 (5.67-6.60), upadacitinib 2.39
  (2.14-2.66), baricitinib 4.71 (3.57-6.23); any JAK 4.23 (3.97-4.50).
- Class gradient (tofacitinib >> upadacitinib) holds in both frames,
  matching the ORAL Surveillance mechanism story (JAK1 selectivity).

**Confounders.** Notoriety bias (boxed warning stimulates reporting - would
bias all molecules similarly, so the within-class gradient is the cleaner
contrast); channeling (sicker IBD patients get tofacitinib later-line);
concomitant steroids/estrogen not captured; age/sex stratification possible
with the same pipeline. FAERS cannot give incidence.

**Files.** `ideas/08-jak-estrogen-vte-ibd/` - abstract.md, analysis-note.md,
results/faers_ror.json, figures/forest plot, code (FAERS pipeline, see
HANDOFF.md).

### 3. Idea 11 - Cefepime vs piperacillin-tazobactam encephalopathy in cirrhosis

**Question.** Should decompensated-cirrhosis SBP/infections avoid cefepime
because of neurotoxicity?

**Data/method.** Same FAERS base as idea 08. Outcome = encephalopathy PTs
(excluding hepatic-encephalopathy PTs, run separately). ROR with 95% CI,
plus head-to-head cefepime vs pip-tazo contrast.

**Results.**
- Cefepime encephalopathy ROR 35.73 (27.57-46.31), a=61 of 1,250 exposed.
- Pip-tazo ROR 6.71 (4.89-9.22), a=39 of 4,056.
- Head-to-head: cefepime 5.28x pip-tazo (3.52-7.94).
- Hepatic encephalopathy PTs specifically: no signal for either (cefepime
  a=0) - the signal is non-hepatic encephalopathy, consistent with
  cefepime neurotoxicity rather than confounding by liver failure.

**Confounders.** Renal failure co-reporting (cefepime neurotoxicity is
renal-dose-mediated; FAERS has no dosing); severity channeling (cefepime
used in sicker patients); the hepatic-encephalopathy null is the key
internal control against indication confounding.

**Files.** `ideas/11-cefepime-vs-piptazo-cirrhosis/` - abstract.md,
results/faers_ror.json, figure.

### 4. Idea 02 - De novo IBD after IL-17/IL-13 biologics

**Question.** How strong is the paradoxical-IBD signal for IL-17 blockers,
and is it class-specific (vs IL-13/IL-23)?

**Data/method.** Same FAERS base. Outcome = IBD PTs (colitis, ulcerative
colitis, Crohn's, IBD). Drugs: secukinumab, ixekizumab, brodalumab,
bimekizumab (IL-17); dupilumab, tralokinumab (IL-13); guselkumab (IL-23,
comparator approved for IBD).

**Results.**
- Secukinumab ROR 13.86 (11.75-16.34), a=164 of 1,208 exposed.
- Ixekizumab 4.39 (2.51-7.66), bimekizumab 2.69 (2.06-3.52), brodalumab
  2.36 (0.97-5.73).
- Dupilumab 0.29 (0.16-0.51) - protective direction; guselkumab 0.53
  (0.17-1.64) null.
- IL-17 class vs guselkumab head-to-head: ROR 11.87 (3.79-37.23).

**Confounders.** Indication overlap: guselkumab treats IBD (masks any
signal); secukinumab's psoriasis/PsA population has baseline IBD co-risk;
differential notoriety. The class-vs-class contrast and the IL-13 null are
the safeguards.

**Files.** `ideas/02-ibd-after-il17-il13-biologics-faers/` - abstract.md,
results/faers_ror.json, figure.

### 5. Idea 03 - Amitriptyline vs alternatives: falls/fractures in older IBS patients

**Question.** Which gut-brain neuromodulator is safest in patients 65+?

**Data/method.** Same FAERS base. Outcome = fall + fracture PTs.
Stratified all-ages vs age 65+.

**Results.**
- All ages: amitriptyline ROR 3.13 (2.70-3.63); nortriptyline 0.43
  (0.23-0.80); duloxetine 2.36 (2.04-2.73).
- Age 65+: amitriptyline 5.44 (4.35-6.80), a=91 of 631; nortriptyline
  0.98 (0.31-3.10), a=3; duloxetine 2.13 (1.65-2.75).

**Confounders.** Indication differences (amitriptyline also used for
neuropathy, depression - populations with baseline fall risk); dose not
captured; the nortriptyline within-class null (same drug class, less
anticholinergic) is the strongest internal control and matches
pharmacology.

**Files.** `ideas/03-amitriptyline-ibs-older-adults/` - abstract.md,
results/faers_ror.json, figure.

### 6. Idea 19 - IV iron formulation billing after the FIRM trial

**Question.** Did GI practice switch from ferumoxytol to ferric
derisomaltose after FIRM (2021) showed hypophosphatemia risk?

**Data.** CMS Part B National Summary + Physician/Supplier procedure files,
all 10 years 2015-2024. Formulation proxy by HCPCS code; grams billed;
GI-attributed vs all-other specialty lines. Difference-in-differences at
the 2022 breakpoint (first full post-FIRM year).

**Results.**
- FCM share of IV-iron grams, GI lines: 93.0% (pre 2016-2021) to 89.7%
  (post 2022-2024), change -3.4pp.
- Non-GI lines: 45.1% to 35.7%, change -9.4pp.
- DiD = +6.0pp: the switch happened, but outside GI. GI bills <1% of all
  IV iron (26 GI providers, $0.6M in 2024), 97.7% of GI grams still FCM.

**Confounders.** Specialty attribution is by billing-code specialty, not
true prescriber; place-of-service shifts (hospital outpatient vs office)
can move lines between buckets; COVID-era 2020-2021 volumes are noisy;
the tiny GI denominator means the DiD is dominated by the non-GI arm.

**Interpretation.** Safety messaging aimed at GI prescribers may miss who
actually gives the drug.

**Files.** `ideas/19-iv-iron-billing-medicare/` - abstract.md,
analysis-note.md, results/summary.json, figures.

### 7. ai-03 - LLM vocabulary has tripled in GI journals

**Question.** How deeply has LLM-assisted writing penetrated
gastroenterology's literature?

**Data/method.** 22,752 abstracts from 10 GI/hepatology/endoscopy journals,
2015-2026, via PubMed E-utilities (up to 200 per journal-year). 410 style
markers from the published excess-vocabulary list (Kobak et al. 2025); a
261-marker signature subset (rare pre-2022) isolates post-ChatGPT change.

**Results.** Signature-word density flat 2015-2021 (473-589 per million),
then 711 (2022), 741 (2023), 1,228 (2024), 1,716 per million (2025) -
2.8x rise vs 2019-21, 3.4x from 2019 to 2025. Fastest risers:
"underscores" ~20x, "elevate" ~18x, "transformative", "delve",
"showcases", "crafted". Visible in all 10 journals.

**Confounders.** Secular style drift (flat 2015-21 baseline argues
against); journal mix fixed by design; cannot attribute any single
abstract to AI.

**Files.** `ai-ideas/03-ai-written-abstracts/` - abstract.md,
code/fetch_pubmed.py + analyze_vocab.py, figures.

---

## Tier 2 - solid findings with caveats

### 8. Idea 07 - Opioids in the ED for DGBI pain flares (NHAMCS)

**Data.** NHAMCS ED microdata 2018-2022 (public fixed-width files, NCHS).
DGBI pain-flare visits flagged by diagnosis; opioid identification via
Multum therapeutic categories 060/191 in the RX*CAT* drug variables (name
matching undercounts combination products - see HANDOFF.md). Survey
weights applied.

**Results.** 28.2% of DGBI pain-flare ED visits receive an opioid in the
ED vs 17.4% of all adult visits; undifferentiated abdominal pain 31.7%;
only 5.6% of DGBI visits leave with an opioid prescription. Year cells:
DGBI n=22-34/year (2018: 10.6%, 2019: 26.0%, 2020: 15.8%, 2021: 45.3%,
2022 in results JSON) - pooled estimate is stable but single years are
noisy (NCHS reliability thresholds flagged in the note).

**Confounders.** Visit-level survey, no patient linkage; DGBI flag relies
on discharge diagnosis (under-ascertainment); "opioid in ED" mixes
treatment of the flare with treatment of comorbid trauma; small DGBI
cells per year.

**Files.** `ideas/07-ed-opioids-dgbi/` - abstract.md,
results/nhamcs_opioid.json, code.

### 9. ai-12 - WildChat in the wild: what patients ask chatbots about GI

**Data.** WildChat-1M (full corpus, all 14 shards, Hugging Face).
GI-keyword subset: 20,762 conversations scanned, 4,652 with GI/liver user
content. Red-flag lexicon (severe pain, jaundice, GI bleeding, weight
loss, dysphagia).

**Results.** Topics: diet/lifestyle 1,670; symptoms 1,356; medications
634; disease management 388. 2.1% of GI conversations contain a red flag
(97/4,652; severe pain 57, jaundice 28, bleeding 10). The assistant urged
in-person care in 20.6% of red-flag conversations vs 5.2% of unflagged -
a real sensitivity gap: ~4 in 5 red-flag chats get no care-seeking advice.

**Confounders.** Keyword sampling misses euphemisms; red-flag lexicon has
no clinical validation; WildChat skews to GPT-3.5/4 (model mix in
results/summary.json); no outcome data.

**Files.** `ai-ideas/12-wildchat-in-the-wild/` - abstract.md,
results/summary.json, code, figures.

### 10. ai-02 - Alcohol-associated liver disease in NHANES

**Data.** NHANES 2021-2023: alcohol (ALQ_L), transient elastography
(LUX_L), demographics (DEMO_L), merged on SEQN; survey-weighted.

**Results.** 5,526 adults with reliable elastography; 11.7% (weighted)
with LSM >= 8 kPa, 676 unweighted. Risky drinking is equally common in
LSM >= 8 (28.7%) and LSM < 8 (27.6%) - alcohol risk does not track
fibrosis at population level. Only 15.5% of people with both LSM >= 8 and
risky drinking report ever being told they have liver disease. Steatosis
(CAP) in 39.7%.

**Confounders.** Cross-sectional; AUDIT-C self-report; single-cycle;
elastography reliability criteria applied (IQR/med < 30%).

**Files.** `ai-ideas/02-aud-liver-nhanes/` - abstract.md,
results/summary.json, code, figures.

---

## Tier 3 - models, utilization and measurement findings

### 11. Idea 13 - AI deskilling vs CADe benefit: break-even model

**Design.** Monte-Carlo microsimulation of a screening-colonoscopy
program: CADe adoption fraction vs relative ADR loss from deskilling,
tracking interval cancers and CRC deaths; wide priors on published
parameter ranges.

**Results.** Break-even deskilling is a 10.3% relative ADR loss at 30%
CADe adoption - the published deskilling estimate (~21%, Budzyń et al.)
is double that, so CADe nets negative below ~47% adoption under those
assumptions. P(any net benefit) = 47% under wide priors. Full grid in
results/model.json; threshold figure verified.

**Files.** `ideas/13-ai-deskilling-vs-cade-model/` - analysis-note.md,
results/model.json, figure, code.

### 12. ai-08 - CADe downstream billing microsimulation

**Design.** Microsimulation of the downstream cost of CADe-driven
polypectomy: extra resections x pathology and surveillance costs, 10-year
horizon, parameter uncertainty via Monte-Carlo.

**Results.** Median extra cost $1.13M over 10 years per program unit
(IQR $0.81M-$1.52M; 90% CI $0.49M-$2.33M), about 0.75% of colonoscopy
volume cost per year. Details in `ai-ideas/08-cade-downstream-bill/`.

### 13. Idea 22 - Medicaid vs Medicare rifaximin spending

**Data.** CMS Medicaid SDUD 2023-2025 (data.medicaid.gov datastore API;
the endpoint only honors conditions[] filter syntax - see code/pull_sdud.py)
cross-checked with Medicare Part D Prescribers 2024.

**Results.** Medicaid Xifaxan: $823.7M (2023, 308,996 Rx), $828.6M
(2024, 305,352 Rx; FFS $410.9M vs managed care $417.6M), 2025 partial
$675.4M. Part D 2024: $774.4M, 280,807 claims (GI prescribers 38%).
Medicaid now outspends Part D; combined ~$1.6B federal spend in 2024.
Top Medicaid states 2024: CA $64.5M, NY $42.6M, OH $19.8M (small-state
suppressed cells aggregate under code XX, $415M).

**Confounders.** Utilization-only (no diagnoses/outcomes); SDUD
suppression and MCO reporting differences; rebate-less gross spend; 2025
is reporting-lagged.

**Files.** `ideas/22-rifaximin-medicaid-coverage-tips/` - analysis-note.md,
results/medicaid_xifaxan_2023/2024/2025.json, figure.

### 14. Idea 20 - Terlipressin uptake: a measurement null

**Data.** Medicare Part D Prescribers by Provider and Drug, 2023 + 2024
files, server-side filters on terlipressin / Terlivaz.

**Result.** Zero prescriber-drug rows in both years. Rifaximin comparator
(10,439 rows, $774.4M) proves the file works for hepatology drugs that
move through outpatient channels. Finding: inpatient IV rescue drugs are
structurally invisible in public outpatient pharma files; uptake studies
need Premier/PINCAI, HCUP NIS or Vizient.

**Files.** `ideas/20-terlipressin-uptake-us-hospitals/` -
analysis-note.md, results/partd_terlipressin.json,
results/partd_rifaximin_2024.json.

---

## Tier 4 - honest nulls

### 15. Idea 15 - Heat waves x cirrhosis mortality

**Data.** CDC WONDER D76 underlying-cause deaths, ICD-10 K70/K73/K74,
state x year x month panel 1999-2020 (10,311 cells extracted from the
WONDER interactive form; national totals match published counts, 23.4k in
1999 to 47.4k in 2020), merged with NOAA nClimDiv statewide monthly
temperature anomalies. 13,464-cell panel; state+year+month fixed effects,
state-clustered SEs (numpy within-transform).

**Results.** No positive heat effect in any specification: all-months
-0.10% per +1F (p=0.54), JJA +0.44% (p=0.41), lag-1 +0.27% (p=0.12).
Extreme-heat months (>=3F anomaly) show -5.7% overall (p=0.005) and -5.6%
in hot states in Jun-Sep (p=0.03) - opposite to hypothesis. Full grid in
results/heat_model.json + heat_model_ext.json.

**Interpretation.** Monthly mortality at state level is too coarse for an
acute heat-HE pathway; definitive test needs daily admissions x daily
heat (HCUP SID x PRISM).

**Files.** `ideas/15-heat-cirrhosis-he-mortality/` - abstract.md
(null-result report), results/, figures/, code.

### 16. Idea 06 - ADHD stimulants x ischemic colitis

**Data.** Same FAERS base. **Result.** 1 ischemic-colitis event in 14,549
stimulant-suspect reports (ROR 0.25). Underpowered null; no signal, but
the claims-cohort design remains the real test.
**Files.** `ideas/06-adhd-stimulants-ischemic-colitis/`.

---

## Tier 5 - unanswerable on the data tried (dataset that could, named)

- **Idea 01 lactulose x hypernatremia in HE.** FAERS: 0 hypernatremia
  events among 669 lactulose-suspect reports. Needs lab-level data
  (MIMIC-IV or TriNetX). `ideas/01-lactulose-hypernatremia-he/`.
- **Idea 09 bisphosphonates x variceal bleeding.** FAERS: 2 events;
  variceal bleeding is not an AE-report category. Needs claims/EHR.
  `ideas/09-bisphosphonate-cirrhosis-varices/`.
- **ai-06 bowel sounds.** Feasibility only: 7 annotated figshare
  recordings, 2,908 events (SB 2,157, MB 379, CRS 311, HS 61), event-rate
  and spectral summaries extracted. A diagnostic classifier needs the
  full WAV set plus a labeled pathology cohort (Kaggle set is gated).
  `ai-ideas/06-bowel-sounds/`.
- **Not runnable on public data (documented, gated sources named in each
  datasets.md):** ideas 04 (UGIB x CAD - needs EHR), 05 (ACLF grades -
  needs EHR cohort), 10 (early rifaximin - claims), 12 (post-albumin AKI
  urine output - ICU EHR), 14 (lung CT liver - NLST, gated), 16/17 (LLM
  arms - need API key), 18 (NIS biliary drainage - HCUP, gated), 21
  (early TIPS uptake - claims), 23 (ACLF comfort measures - ICU EHR);
  ai-01, ai-07, ai-10, ai-11 (LLM arms - need API key), ai-05, ai-09
  (no open dataset found).

---

## Cross-cutting methods notes (apply to all FAERS studies)

- **Base**: FAERS ASCII quarterly zips 2023Q4-2025Q2, 2,498,773
  deduplicated cases (primaryid + caseid dedup, latest report version
  kept). Extraction: streaming awk/grep pipeline (see HANDOFF.md section
  "FAERS pipeline") - full pass over 7 quarters takes minutes.
- **ROR** = (a/b)/(c/d) on the 2x2 of suspect-drug x outcome; 95% CI by
  log method. Reported with a (events), exposed_n (suspect cases).
- **Known FAERS biases** (assessed per study above): notoriety/Weber,
  indication channeling, concomitant-drug confounding, no incidence
  denominators, no dosing. Internal controls used: within-class
  comparator drugs, indication-restricted sub-frames, outcome-specific
  nulls (e.g. hepatic-encephalopathy PTs in idea 11).
