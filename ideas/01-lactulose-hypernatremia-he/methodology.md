# Methodology: Lactulose-driven hypernatremia and in-hospital mortality in hepatic encephalopathy

![Methodology diagram](../../docs/figures/methods/idea01_method.png)

## Design
Retrospective cohort of adults admitted with cirrhosis and HE who received lactulose. Exposure: sodium >=145 (and >=150) after lactulose start, treated as time-varying. Outcome: in-hospital death.

## Analysis plan
Cox model with time-varying sodium; marginal structural model for time-varying confounding (MELD-Na, infection, GI bleed, AKI, diuretics); lactulose cumulative dose as a mediator or dose-response term. Sensitivity: exclude sodium >145 at admission, landmark analysis at 48 h.

## Pitfalls
Reverse causation (sicker patients get more lactulose and become hypernatremic); sodium measured at irregular times; free-water replacement not captured; overlap with Rao 2025.

## First steps
1. Read Rao 2025 and list what it did not do
2. Build HE+lactulose cohort and count events
3. Define sodium exposure windows
4. Run time-varying Cox, then MSM
