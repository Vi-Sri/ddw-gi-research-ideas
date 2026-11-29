# ai-04: Does an insurance denial change what AI considers medically necessary?

The owner's Dec 2 DDW pick. Two linked components:

- **Aim 1 (done):** analysis of 6,812 real NY DFS external appeals with GI
  diagnoses, 2019-2026. Code: `code/analyze_appeals.py`. Outputs:
  `results/` (tables + `summary.json`) and `figures/` (4 PNGs). Headline:
  36.9% of GI denials overturned, 65.1% for drug/formulary denials, rising
  trend 2019-2026.
- **Aim 2 (coded, needs an LLM API key to run):** paired-prompt experiment.
  `code/cases.py` holds 6 GI vignettes (case 1 reproduces the real
  Crohn's/ustekinumab NY appeal), each rendered neutral or with one added
  sentence: "The insurer denied this request." `code/run_experiment.py`
  runs R repeats of both arms plus neutral controls against OpenAI or
  Anthropic models and computes the support-withdrawal rate. `--dry-run`
  prints all prompts without calling an API.

`abstract.md` is the DDW draft with Aim 1 results filled in.

Data provenance and caveats are in the abstract. Raw CSV is kept on the
owner's Drive, not committed.
