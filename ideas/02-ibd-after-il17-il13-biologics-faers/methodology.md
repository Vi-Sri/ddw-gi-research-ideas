# Methodology: New-onset IBD after bimekizumab or IL-13 biologics vs IL-17A or IL-23 comparators

![Methodology diagram](../../docs/figures/methods/idea02_method.png)

## Design
Pharmacovigilance disproportionality study. Cases: MedDRA PTs for Crohn's disease, ulcerative colitis, colitis, IBD. Compare target drugs against IL-17A and IL-23 inhibitors, restricted to dermatologic indications.

## Analysis plan
Deduplicate by CASEID; ROR, PRR and IC with 95% CI; restrict to psoriasis/atopic dermatitis indications; exclude reports with pre-existing IBD in INDI or narrative; time-to-onset using EVENT_DT versus therapy start; sensitivity excluding concomitant biologics.

## Pitfalls
Stimulated reporting after publicity; Weber effect for new drugs (bimekizumab approved late 2023); small counts; cannot give incidence.

## First steps
1. Download FAERS 2023Q4 onward
2. Build drug synonym dictionary
3. Run disproportionality with and without indication restriction
4. Time-to-onset analysis
