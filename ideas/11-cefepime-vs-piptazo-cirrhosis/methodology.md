# Methodology: Cefepime vs piperacillin-tazobactam in hospitalized cirrhosis

![Methodology diagram](../../docs/figures/methods/idea11_method.png)

## Design
Active-comparator cohort of patients with cirrhosis receiving empiric cefepime or pip-tazo; outcomes within 7 and 14 days: new HE, AKI (KDIGO), death.

## Analysis plan
Propensity weighting on infection source, MELD, baseline HE and creatinine, concurrent vancomycin; Cox/logistic; negative-control outcome.

## Pitfalls
Confounding by infection type and renal function; vancomycin co-exposure drives the pip-tazo AKI signal; HE detection bias.

## First steps
1. Define cirrhosis cohort
2. Handle vancomycin co-exposure
3. Weighted analysis
