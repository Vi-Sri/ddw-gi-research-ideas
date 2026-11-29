# Heat waves, hepatic encephalopathy, and cirrhosis mortality: a state-month panel test on US national mortality data

## Status: analysis complete - NULL result at state-month resolution

**Question.** Do hot months and extreme-heat anomalies raise cirrhosis deaths
(a proxy for heat-triggered decompensation / hepatic encephalopathy)?

**Data.**
- CDC WONDER (D76, underlying cause of death), ICD-10 K70/K73/K74, grouped by
  State x Year x Month, 1999-2020: 10,311 observed cells, 51 jurisdictions,
  national totals 23,441 (1999) rising to 47,381 (2020). Cells with zero or
  suppressed deaths are hidden by WONDER (23.4% of the 13,464-cell grid);
  hidden cells were treated as zero, which biases counts down only in
  small-population states.
- NOAA nClimDiv statewide monthly mean temperature (division code 002),
  mapped to FIPS states; exposure = state-month temperature anomaly against
  the 1999-2020 state-month climatology.

**Methods.** Within-transformed fixed-effects OLS of log(deaths+1) on the
temperature anomaly, absorbing state, year, and calendar-month fixed effects;
standard errors clustered by state. Pre-specified slices: all months, Jun-Aug,
Jun-Sep; extreme-heat indicators (anomaly >= +2.5F / +3F / +4F), including the
hottest third of states (mean July temperature >= 76.6F) where physiological
heat stress is plausible. Mortality displacement checked with a 1-month lag.

**Results.**

| Model | Exposure | Effect (per unit) | p |
|---|---|---|---|
| All months, 49 states (n=12,936) | +1F anomaly | -0.10% deaths | 0.54 |
| Jun-Aug only (n=3,234) | +1F anomaly | +0.44% | 0.41 |
| Jun-Sep only (n=4,312) | +1F anomaly | +0.07% | 0.87 |
| Extreme heat >= +3F, all (n=12,936) | indicator | -5.7% | 0.005 |
| Extreme heat >= +3F, hot states Jun-Sep (n=1,496) | indicator | -5.3% | 0.06 |
| Lag-1 anomaly, all (n=12,887) | +1F last month | +0.27% | 0.12 |

**Interpretation.** No specification shows a positive heat effect on cirrhosis
mortality. The point estimate for extreme-heat months in hot states during
summer is negative (~-5%), the opposite of the hypothesis; if anything this is
consistent with mortality displacement or behavioral adaptation (patients with
advanced liver disease staying indoors / hydrated), not with heat-triggered
decompensation detectable at monthly resolution.

**Why the null matters for the research program.** The motivating hypothesis
(heat -> HE admissions) is biologically plausible and supported by
hospital-based case series, but a state-month mortality panel cannot resolve
it: (1) HE decompensation is an admission-level event, and most episodes do
not die that month; (2) monthly state averages blur heat waves (day-scale);
(3) cirrhosis death certification is noisy. The hypothesis needs daily,
county-level or admission-level data (e.g., HCUP state inpatient databases
linked to PRISM gridMET daily heat), which is the proposed follow-up.

**Conclusion.** At the resolution public mortality data allow, there is no
detectable acute heat signal in US cirrhosis deaths, 1999-2020. The idea as
originally framed (DDW abstract from public data alone) is not supported; we
report the null with the full panel and code for reuse, and define the data
requirements (daily admissions x daily heat) for a definitive test.

*Analysis: code/build_panel.py, code/heat_model.py; panel:
data/heat_panel.csv; results: results/*.json; figure:
figures/heat_cirrhosis.png.*
