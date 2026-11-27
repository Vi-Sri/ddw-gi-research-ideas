# Methodology: Did GI clinicians switch IV iron after the FCM vs FDI hypophosphatemia trial?

![Methodology diagram](../../docs/figures/methods/idea19_method.png)

## Design
Interrupted time series of the share of IV iron billed by GI clinicians by formulation, standardized per gram of iron, before and after the trial publication. Context: Sept 2026 FDA boxed warning.

## Analysis plan
Segmented regression with year as the time unit (annual data); compare with other specialties as a control; descriptive provider-level shifts.

## Pitfalls
Annual data gives few time points; claims lack IBD diagnosis; the FDA warning overlaps the window; latest data year may predate the trial effect.

## First steps
1. Download the files and check years available
2. Confirm HCPCS codes
3. Plot share by year
4. Segmented regression
