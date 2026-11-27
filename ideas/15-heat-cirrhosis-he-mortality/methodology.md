# Methodology: Extreme-heat months and deaths from cirrhosis and HE

![Methodology diagram](../../docs/figures/methods/idea15_method.png)

## Design
Time-series or case-crossover design on county or state by month. Exposure: heat anomaly or extreme-heat days. Outcome: deaths with cirrhosis or HE as underlying or contributing cause (code list **verify**).

## Analysis plan
Distributed-lag nonlinear model with Poisson or quasi-Poisson; adjust for seasonality, year, population; effect modification by region and age.

## Pitfalls
WONDER suppresses small counts; ecological fallacy; ICD coding of HE as a cause is inconsistent.

## First steps
1. Check WONDER suppression at county-month
2. Decide state-month vs restricted data
3. Fit DLNM
