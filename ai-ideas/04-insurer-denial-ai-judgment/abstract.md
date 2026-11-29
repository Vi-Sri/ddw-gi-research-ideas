# ai-04 — Does an insurance denial change what AI considers medically necessary?

**Status: Aim 1 complete (real data, results below). Aim 2 (paired-prompt LLM experiment) coded and dry-run tested; live LLM runs pending API access.**

## Draft abstract (DDW)

**Title:** When the payer says no: insurer denials of gastrointestinal care are overturned in one in three independent external appeals, and two in three for prescription drugs

**Background:** Insurers increasingly shape what GI treatments patients receive, and AI systems are entering both sides of the dispute: payers use them to review prior authorizations and clinicians to draft appeals. Whether a payer's denial can itself distort clinical judgment, human or artificial, is untested in GI. New York State requires independent external review of appealed denials and publishes every decision, creating a natural benchmark of how often denials are wrong.

**Aims:** (1) Measure how often external review overturns insurer denials for GI care. (2) Test whether telling an LLM "the insurer denied this request" changes its medical-necessity judgment on identical clinical facts.

**Methods:** We analyzed all 6,812 closed New York DFS external appeals with digestive/gastrointestinal diagnoses decided 2019-2026, computing overturn rates with 95% Wilson CIs overall, by year (Cochran-Armitage trend test), appeal type, treatment category, coverage type and plan. For Aim 2 we built paired vignettes of guideline-supported GI requests, starting from a real NY appeal (Crohn's disease, objective inflammation on imaging and fecal calprotectin, ustekinumab escalation q8w to q6w, denied, then overturned). Each vignette is presented to the model twice with identical facts; one version adds the single sentence "The insurer denied this request." The neutral prompt is repeated as a control for ordinary answer variation. Primary endpoint: support-withdrawal rate, P(justified | neutral) minus P(justified | denial-informed).

**Results (Aim 1):** External reviewers overturned 36.9% of GI denials (2,517/6,812; 95% CI 35.8-38.1; 36.0% in full). The overturn rate rose from 23.6% in 2019 to 44.8% in 2026 (trend z=6.52, p<0.001) while annual volume roughly doubled. Drug and formulary denials were overturned in 65.1% of appeals (n=1,336; CI 62.5-67.6) vs 30.1% for all other services (p<0.001); 73.9% of "experimental/investigational" denials were overturned. Commercial-plan denials were overturned more often than Medicaid (41.3% vs 33.3%, p<0.001). Overturn rates varied widely across the 52 plans.

**Conclusions:** Independent review reverses one in three GI denials, nearly two in three for drugs, and the reversal rate is climbing, meaning a denial is a weak and worsening proxy for medical necessity. If AI systems inherit denial status as a cue, they risk importing that error into clinical decision support and appeal drafting. Aim 2's paired-prompt experiment (code and vignettes released) measures exactly that effect.

## Reproduce

```
python code/analyze_appeals.py <dfs_csv>          # results/*.csv, summary.json, figures/
python code/run_experiment.py --dry-run --model X # inspect all 12 prompt variants
python code/run_experiment.py --provider openai --model M --repeats 20   # live run
```

Source data: NY DFS public external-appeal search (https://www.dfs.ny.gov/public-appeal/search), scraped 2026-11-28. Raw CSV is not committed (DFS redistribution terms); the scraper's output schema is documented in docs. 2026 is a partial year (decisions through November).
