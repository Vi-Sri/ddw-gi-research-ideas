# Methodology: Avoidable ERCPs via LLM application of ASGE 2019 criteria (starred idea)

![Methodology diagram](../../docs/figures/methods/idea17_method.png)

## Design
Cohort of patients who had ERCP for suspected choledocholithiasis. Pre-procedure data extracted by LLM and rules: imaging findings, bilirubin, ALP/ALT/AST, age, cholangitis. Classify as high, intermediate or low risk using ASGE 2019. Avoidable = low-risk patients who went straight to ERCP with no stone found. Outcome: post-ERCP pancreatitis.

## Analysis plan
Hand-label a validation set; compare LLM classification to clinician labels; report share of low-risk ERCPs, stone-negative rate, pancreatitis rate; logistic model for predictors of avoidable ERCP.

## Pitfalls
Pre-ERCP imaging not always in notes; timing of labs vs decision; single center; local-model requirement.

## First steps
1. Read Caliskan 2026
2. Build ERCP cohort and check size
3. Write the ASGE rule set
4. Validate LLM against hand labels
