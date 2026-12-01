# DDW Topic Ideas: Novelty Report, Datasets and Strategies

Prepared 27 Nov 2026 from the shortlist in "DDW topics.pdf" (23 ideas: 22 numbered topics plus one ACLF comfort-measures question).

| File | What it holds |
|---|---|
| [novelty_report.md](novelty_report.md) | Novelty rating for each idea, what already exists, how to differentiate |
| [datasets.md](datasets.md) | Dataset, access route, key variables and caveats per idea |
| [strategies.md](strategies.md) | Study design, analysis plan and pitfalls per idea, plus a suggested order of work |
| [RESULTS.md](RESULTS.md) | MASTER RESULTS: every analysis run so far - methods, effect sizes, CIs, p-values, confounders, sorted by strength |
| [HANDOFF.md](HANDOFF.md) | Handoff for coding agents (Claude Code/Codex): repo map, pipelines, work queue, conventions |
| [docs/dataset-links.md](docs/dataset-links.md) | Every dataset: canonical URL, working access route, Drive copies |
| [PROJECT_STATE.md](PROJECT_STATE.md) | Project state 1 Dec 2026: what is done, what each abstract still needs, where every dataset lives |
| [docs/llm-experiments.md](docs/llm-experiments.md) | Run-them-yourself guide for every LLM experiment (setup, commands, prompts, outputs, write-back) |

PDF copies are in [`pdf/`](pdf/).

## How novelty was checked
- Each idea's own literature counts from the source PDF were kept as given.
- On 27 Nov 2026 each idea was also run through PubMed (NCBI E-utilities) with a short keyword query. Zero hits on a strict AND query is weak evidence: synonyms and abstracts-only meetings are missed. Treat every rating as a screen, then run a proper PubMed/Embase/DDW-abstract search before committing.
- Ratings: **High** = nothing close found; **Medium** = adjacent work exists, your angle differs; **Low** = close paper already published.

## Per-idea folders
Each idea has its own folder under [`ideas/`](ideas/) with `README.md` (question and novelty), `datasets.md` and `methodology.md`, plus a combined PDF in `pdf/`.

## Repository layout
```
README.md  novelty_report.md  datasets.md  strategies.md
ideas/NN-slug/        one folder per idea: README, datasets.md, methodology.md
code/faers/           FAERS dedup and disproportionality (idea 2)
code/mimic_sql/       MIMIC-IV query drafts (ideas 1, 23); not run, item IDs to verify
code/llm_extraction/  ASGE 2019 rules and LLM prompt templates (ideas 16, 17)
code/cms_partb/       CMS Part B filter for IV iron (idea 19)
code/evaluation/      evaluation code: extraction metrics and design simulations (synthetic)
code/stats/           DLNM template (idea 15), clone-censor-weight outline (ideas 4, 10)
papers/               reports on the closest published papers (abstract-level)
code/diagrams/        make_diagrams.py, make_eval_figures.py, make_method_diagrams.py
code/data_access/     download_public.sh for the public datasets (FAERS, CMS Part B, nClimDiv)
docs/data-access/     how to get each dataset: download links, steps, fallbacks
docs/figures/methods/ one methodology diagram per idea, design overview, access routes
docs/evaluation.md    evaluation code, novelty diagrams and plots (docs/figures/eval/)
docs/figures/         diagrams: ASGE flow, cohort flow, clone-censor-weight, ITS layout, novelty chart
docs/dataset-properties.md  checklist of what each idea needs from data
tests/                tests for the rule and statistic code
pdf/                  PDF copies of the documents
```
Code status: the FAERS script and ASGE rules have passing synthetic tests. SQL and R files are drafts that have not been run against real data.


## AI-in-GI studies (second list)
[`ai-ideas/`](ai-ideas/) holds analysis code, results, figures and draft abstracts for the 11 AI-in-GI ideas (27 Nov 2026 list), including the NY DFS external-appeals analysis (ai-04) with real results.

## Real-data analysis status (28 Nov 2026)

First list (23 ideas) - analyses run on public data, with abstract/analysis notes in each folder:

| Idea | Dataset | Result | Headline |
|---|---|---|---|
| 01 lactulose x hypernatremia | FAERS 23Q4-25Q2 | underpowered null | 0 events; lactulose barely reported (669 suspect cases) - needs lab-level data |
| 02 IBD after IL-17/IL-13 biologics | FAERS 23Q4-25Q2 | positive | secukinumab ROR 13.9; IL-17 vs guselkumab 11.9; dupilumab null |
| 03 amitriptyline in older IBS | FAERS 23Q4-25Q2 | positive | fall/fracture ROR 5.44 age 65+; nortriptyline null |
| 06 ADHD stimulants x ischemic colitis | FAERS 23Q4-25Q2 | null (underpowered) | 1 IC case in 14,549 stimulant cases; no signal |
| 07 ED opioids x DGBI | NHAMCS ED 2018-22 | positive | 28.2% of DGBI pain-flare visits get opioids in ED vs 17.4% all visits |
| 08 JAK x VTE in IBD | FAERS 23Q4-25Q2 | positive | tofacitinib ROR 9.06 in IBD-indication reports; upadacitinib 1.67 |
| 09 bisphosphonates x varices | FAERS 23Q4-25Q2 | unanswerable | 2 events; variceal bleeding isn't an AE-report category |
| 11 cefepime vs pip-tazo | FAERS 23Q4-25Q2 | positive | encephalopathy ROR 35.7; 5.3x head-to-head vs pip-tazo |
| 13 AI deskilling vs CADe | simulation | model | break-even deskilling 10.3% at 30% adoption vs published ~21%; P(net benefit)=47% |
| 15 heat x cirrhosis mortality | WONDER x nClimDiv | null | no positive heat signal in any specification (state-month FE panel) |
| 19 IV iron billing | CMS Part B 2015-24 | positive | post-FIRM FCM switch happened outside GI (DiD +6.0pp); GI bills <1% of IV iron |
| 20 terlipressin uptake | Medicare Part D 2023-24 | measurement null | 0 prescriber rows - inpatient drug invisible in Part D; rifaximin comparator $774M/yr (GI 38%) |

Second list (11 AI-in-GI ideas): ai-02, ai-03, ai-04, ai-06, ai-08, ai-12 done with real results (see ai-ideas/README.md); ai-05 and ai-09 blocked (no open dataset / gated); ai-01, ai-07, ai-10, ai-11 coded, waiting on an LLM API key.

Needs claims/EHR/gated data (not runnable on public data alone): 04, 05, 10, 12, 14, 16, 17, 18, 21, 22, 23.

## Open source
MIT license. Do not commit patient-level data. See CONTRIBUTING.md. Topic list courtesy of Harika; ratings are a screen, not a systematic review.
