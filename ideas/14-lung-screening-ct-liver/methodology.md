# Methodology: Lung screening CT as liver screening

![Methodology diagram](../../docs/figures/methods/idea14_method.png)

## Design
Retrospective cohort of NLST participants with chest CT covering the upper liver and spleen. Features: liver attenuation (fat), spleen volume, liver surface nodularity. Outcome: liver-related death.

## Analysis plan
Cox with competing risk (lung cancer and cardiovascular death); discrimination and net benefit vs FIB-4 if labs exist; stratify by alcohol and BMI.

## Pitfalls
Few liver-related deaths; chest CT may cut off the liver; heavy smokers die of other causes (competing risks).

## First steps
1. Submit CDAS request
2. Count liver-related deaths
3. Pilot segmentation on a sample
