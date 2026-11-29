# DDW Topic Ideas: Novelty Report, Datasets and Strategies

Prepared 27 Nov 2026 from the shortlist in "DDW topics.pdf" (23 ideas: 22 numbered topics plus one ACLF comfort-measures question).

| File | What it holds |
|---|---|
| [novelty_report.md](novelty_report.md) | Novelty rating for each idea, what already exists, how to differentiate |
| [datasets.md](datasets.md) | Dataset, access route, key variables and caveats per idea |
| [strategies.md](strategies.md) | Study design, analysis plan and pitfalls per idea, plus a suggested order of work |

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

## Open source
MIT license. Do not commit patient-level data. See CONTRIBUTING.md. Topic list courtesy of Harika; ratings are a screen, not a systematic review.
