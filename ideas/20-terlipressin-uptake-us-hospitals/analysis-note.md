# Idea 20 - CMS Part D check, 28 Nov 2026

Question: how fast are US hospitals adopting terlipressin for HRS-AKI after FDA
approval (Terlivaz, Sept 2022)?

**Data.** Medicare Part D Prescribers by Provider and Drug, 2023 and 2024
files (data.cms.gov data API, server-side filter on generic/brand name).
Comparator: rifaximin (the established hepatology drug).

**Result.**
- Terlipressin / Terlivaz: ZERO prescriber-drug rows in both the 2023 and
  2024 Part D files (queries in results/partd_terlipressin.json).
- Rifaximin 2024, same file: 10,439 prescriber rows, 280,807 claims,
  $774.4M total cost; gastroenterology prescribers account for 94,178 claims
  and $295.3M (38%).

**Interpretation.** Two distinct findings. First, the measurement finding:
terlipressin is an inpatient IV drug given during admissions and billed under
the DRG, so it leaves no trace in Part D prescriber files - standard public
pharma-utilization data are structurally blind to inpatient rescue-drug
adoption; uptake measurement requires hospital-level data (Premier/PINCAI,
HCUP NIS with procedure/charge codes, or Vizient), all gated. Second, the
rifaximin comparator shows the file works fine for hepatology drugs that do
move through outpatient channels, with GI prescribers carrying 38% of a
$774M/yr spend - the terlipressin zero is informative, not a file artifact.

So the abstract angle that survives on public data: a methods/utilization
note that terlipressin adoption is invisible in public Medicare drug files
(with the rifaximin contrast as proof of concept), plus the demand-side
anchor that the entire HRS-AKI treatment spend question sits in inpatient
channels. A full uptake study needs the gated hospital sources listed in
datasets.md.
