# Project state - 1 Dec 2026, 6 AM EST

Everything about where this project stands, written so the abstracts can be
completed without asking anyone anything. Read order: this file ->
RESULTS.md (all numbers) -> docs/llm-experiments.md (the remaining runs) ->
HANDOFF.md (pipelines, if you extend any analysis).

**Hard deadline: DDW abstract submission 2 Dec 2026.** ai-idea #4 (insurer
denials x AI judgment) is the submission pick.

## The one-paragraph version

18 analyses are done with real public data and committed to
https://github.com/Vi-Sri/ddw-gi-research-ideas (public, MIT). 7 ideas have
DDW-format abstract drafts ready to edit and submit (ai-04, ideas 02, 03,
07, 08, 11, plus 15 as a null-result report and 19). The only unfinished
analyses are the LLM experiments - full run-them-yourself instructions in
docs/llm-experiments.md (~$5-15 of API calls, an afternoon). Everything
else is documented as needing gated data (TriNetX, NIS, MIMIC-IV, etc.)
with the exact source named per idea.

## Where every kind of thing lives

| Thing | Where |
|---|---|
| All results (numbers, CIs, p-values, confounders) | `RESULTS.md` + per-idea `results/*.json` |
| Abstract drafts | `ideas/NN-*/abstract.md`, `ai-ideas/NN-*/abstract.md` |
| Figures | per-idea `figures/*.png` (all pixel-verified) |
| Analysis code | per-idea `code/`, shared pipelines in `code/` |
| Run-them-yourself LLM experiments | `docs/llm-experiments.md` + `code/llm_extraction/` |
| Dataset links (public URLs + Drive) | `docs/dataset-links.md` |
| Raw/subset data too big for GitHub | Drive folder: https://drive.google.com/drive/folders/1ucKFdCoLnZRgRKah0qT6NLD6LAEMzVZJ (private) |
| Idea lists and novelty screen | `novelty_report.md`, `datasets.md`, `strategies.md`, `pdf/` |

## Abstract completion checklist (what each still needs)

| Abstract | State | To finish |
|---|---|---|
| ai-04 insurer denials | Aim 1 done (36.9% overturn, trend p=7e-11, drug 65.1%); abstract drafted | Aim 2 LLM run (docs/llm-experiments.md section 1, ~1 h), drop pooled withdrawal + CI into the marked paragraph |
| idea 08 JAK x VTE | Drafted; ROR 9.06 / 1.67 verified | Optional: age/sex stratification (HANDOFF 3c). Submittable as is |
| idea 02 IL-17 x IBD | Drafted; secukinumab 13.9 verified | Submittable as is |
| idea 03 amitriptyline | Drafted; 65+ ROR 5.44 verified | Submittable as is |
| idea 11 cefepime | Drafted; ROR 35.7 / 5.28x verified | Submittable as is |
| idea 07 ED opioids | Drafted; 28.2% vs 17.4% verified | Flag small year cells (already noted). Submittable as is |
| idea 19 IV iron | Analysis note + DiD +6.0pp | Abstract draft exists - check tone (billing-mechanism finding) |
| idea 15 heat x cirrhosis | Null-result report | Submit only if a null is wanted; the definitive design (HCUP x PRISM daily) is named |
| ai-03 LLM vocabulary | Results + abstract drafted | Submittable as is |
| ai-12 WildChat | Results + abstract drafted | Submittable as is |
| ai-02 NHANES AUD | Results + abstract drafted | Submittable as is |
| ai-01/07/10/11 | Experiments NOT run | Run per docs/llm-experiments.md sections 2-5, then write abstracts |
| ideas 16/17 | Prompts + rules ready | MIMIC-IV access CONFIRMED Dec 1, 2026 (DUA signed, training active; use BigQuery mimiciv_v3_1_hosp/icu, no Drive mirror by owner decision). Still not for this deadline |

## Data availability (what is where right now)

Already in the owner's Drive (private folder above):
- NY DFS GI appeals metadata CSV (6,812 rows) - do NOT commit raw to GitHub
- NHANES 2021-23 ALQ/LUX/DEMO .xpt files
- WildChat shard-0 GI subset (369 conversations)
- llm-excess-vocab code+results zip (split in 2 parts)
- Bowel-sound recordings (MP3 conversions + annotations)
- WISeR provider fact sheet PDF
- nClimDiv gzipped county temperature (separate folder, linked in
  ideas/15 datasets.md and docs/dataset-links.md)
- NEW (subfolder ddw-public-datasets): all 7 FAERS zips (split parts,
  rejoin with cat), NHAMCS 2018-2022 + layouts, SDUD Xifaxan 2023-25 CSVs,
  Part D rifaximin 2024 prescriber CSV:
  https://drive.google.com/drive/folders/1kDLxu7Hc6PgDNfYzATPw3ZWqMVaolRCU

In the repo itself: all results JSONs, aggregated extracts, code, figures.
NOT in the repo (by policy): patient-level data, raw DFS CSV.

Regenerable in minutes from public sources (exact routes in
docs/dataset-links.md; code in each idea's code/):
- FAERS quarterly zips 2023Q4-2025Q2 (FDA FPD-QDE)
- NHAMCS ED files 2018-2022 (NCHS ftp)
- CMS Part D 2023/2024 rifaximin + terlipressin pulls (data.cms.gov API)
- Medicaid SDUD Xifaxan 2023-2025 (data.medicaid.gov API)
- CDC WONDER D76 state x year x month cirrhosis extract (browser route,
  ideas/15/code/build_panel.py parses the dump)
- PubMed abstract corpus (ai-ideas/03/code/fetch_pubmed.py)

Gated (cannot self-serve; steps documented in docs/dataset-links.md):
- HCUP NIS/SID (purchase), TriNetX, Premier/PINCAI, Vizient, NLST
  (NCI CDAS), T-MSIS (ResDAC), NSDUH (manual download),
  LMSYS-Chat-1M (HF login), Kaggle bowel sounds (Kaggle login),
  TikTok/Meta researcher data (application).
- MIMIC-IV: NO LONGER GATED for us - owner access confirmed Dec 1, 2026
  (see docs/dataset-links.md; BigQuery route, no Drive copy).

## Open risks to know before submitting

1. ai-04 Aim 2 is the only piece of the Dec 2 pick that is not done. If
   time runs out, Aim 1 stands alone as a solid abstract - Aim 2 can be
   framed as "experiment in progress" only if the venue allows.
2. FAERS abstracts (02, 03, 08, 11): keep the word "signal" and the ROR
   framing; reviewers will reject causal language. Confounder paragraphs
   are already written in RESULTS.md - reuse them.
3. Idea 07's yearly DGBI cells are n=22-34; quote the pooled estimate.
4. The ASGE 2019 rule cutoffs in code/llm_extraction/asge_2019_rules.py
   are from memory and marked as such - verify before any publication use.
