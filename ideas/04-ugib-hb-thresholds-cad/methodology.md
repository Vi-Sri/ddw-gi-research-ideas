# Methodology: Hemoglobin thresholds 7, 8 and 9 in upper GI bleeding with coronary disease

![Methodology diagram](../../docs/figures/methods/idea04_method.png)

## Design
Target-trial emulation: eligible adults with UGIB and CAD; strategies = transfuse when Hb <7, <8, <9. Outcomes: MI, rebleeding, 30-day death.

## Analysis plan
Clone-censor-weight to avoid immortal time; inverse probability of censoring weights for deviation from strategy; time-varying confounders (Hb trend, hemodynamics, anticoagulants).

## Pitfalls
Severe confounding by indication; troponin ordering drives MI detection; hemoglobin sampling frequency; few patients per strategy.

## First steps
1. Count eligible patients
2. Check hemoglobin measurement frequency
3. Specify the emulated protocol in writing
4. Clone-censor-weight analysis
