# Methodology: ADHD stimulants and ischemic colitis in adults under 50

![Methodology diagram](../../docs/figures/methods/idea06_method.png)

## Design
New-user cohort of adults 18-49 starting amphetamine or methylphenidate vs matched non-users (or atomoxetine as active comparator). Outcome: ischemic colitis (ICD-10 K55.0x, **verify**) with hospital or colonoscopy confirmation.

## Analysis plan
Propensity matching; Cox for time to first event; negative-control outcomes; stratify by agent and dose; exclude prior ischemic colitis.

## Pitfalls
Rare outcome (low power); misclassification in claims; confounding by cocaine/other stimulant use and constipation drugs.

## First steps
1. Count events in TriNetX
2. Build code lists for outcome and exposure
3. Run matched cohort
4. FAERS cross-check
