# Methodology: How much MASLD is really MetALD: LLM reading alcohol use in notes

![Methodology diagram](../../docs/figures/methods/idea16_method.png)

## Design
Cohort of patients with steatotic liver disease. LLM extracts drinks per week or grams per week; reclassify to MASLD vs MetALD using the 2023 consensus thresholds (verify current gram cutoffs). Compare outcomes.

## Analysis plan
Annotate 200-300 notes by hand; report extraction precision/recall; Cox or logistic for outcomes by reclassified group; sensitivity analysis on cutoffs and missing alcohol data.

## Pitfalls
Alcohol history is often missing or vague; social desirability; must use a local or compliant model for MIMIC notes.

## First steps
1. Confirm PhysioNet LLM rules
2. Build annotation set
3. Prompt and validate
4. Reclassify and compare
