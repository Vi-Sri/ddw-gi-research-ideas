# Methodology: Low-dose amitriptyline in adults 65+ with IBS: falls, fractures, arrhythmia, delirium

![Methodology diagram](../../docs/figures/methods/idea03_method.png)

## Design
New-user, active-comparator cohort among IBS patients 65+ (amitriptyline vs another IBS-directed agent such as dicyclomine or SSRI, chosen after checking sample sizes). Outcomes within 90 and 180 days.

## Analysis plan
Propensity weighting (age, sex, polypharmacy, dementia, prior falls, anticholinergic burden); Cox or Poisson for outcomes; E-values for unmeasured confounding.

## Pitfalls
Cohort may be too small after 65+ and new-user filters; dose is hard to recover; falls are under-coded; cell-size suppression under 20.

## First steps
1. Count IBS 65+ and amitriptyline users in Workbench
2. Pick comparator by sample size
3. Define outcomes with code lists
4. Fit weighted models
