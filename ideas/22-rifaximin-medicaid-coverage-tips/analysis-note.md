# Idea 22 - Medicaid SDUD check, 28 Nov 2026

Question: does Medicaid coverage of rifaximin for hepatic encephalopathy
translate into lower TIPS use / HE readmissions in working-age cirrhosis?

**Data.** CMS Medicaid State Drug Utilization Data (SDUD), 2023, 2024 and
2025 files via the data.medicaid.gov datastore API (filter on product_name
LIKE '%XIFAXAN%'; code/pull_sdud.py documents the working query syntax).
Comparator: Medicare Part D Prescribers by Provider and Drug 2024
(idea 20, results/partd_rifaximin_2024.json there).

**Result (utilization, complete).**
- Medicaid Xifaxan: 308,996 prescriptions / $823.7M in 2023; 305,352 /
  $828.6M in 2024 (821.0M Medicaid-paid); 235,717 / $675.4M in 2025
  (partial - SDUD reporting lag, do not read as a decline).
- 2024 utilization_type split: fee-for-service 148,790 Rx / $410.9M,
  managed care 156,562 Rx / $417.6M. Small-cell suppressed states are
  aggregated under state code XX (153,282 Rx / $415.2M in 2024).
- Medicare Part D 2024: 280,807 claims / $774.4M (GI prescribers 38% of
  claims, $295.3M).
- Combined 2024 federal spend on rifaximin across the two public programs:
  ~586,000 prescriptions, ~$1.60B. Medicaid is now the LARGER payer
  ($828.6M vs $774.4M).
- Top Medicaid states 2024 (excl. XX): CA $64.5M, NY $42.6M, OH $19.8M,
  PA $17.4M, AZ $15.5M, KY $14.8M, IL $13.7M, MI $13.0M, MA $12.3M,
  WI $12.3M (figures/medicaid_vs_partd.png).

**Interpretation.** The payer mix for rifaximin in HE has shifted: Medicaid,
which covers the working-age cirrhosis population where the HE prevention
indication does most of its work, now outspends Medicare Part D on the drug.
The rifaximin effectiveness literature, and the post-FIRM-style safety and
value debates around it, are anchored in older and Medicare-age cohorts;
the population actually driving public spend is younger, Medicaid-covered,
and clinically different (higher alcohol-related disease share, different
transplant candidacy). This is a real, citable utilization finding with a
policy hook (state Medicaid formulary and prior-auth decisions for a
>$800M/yr drug rest on evidence from a different population).

**What this cannot answer.** The original idea - whether Medicaid coverage
of rifaximin reduces TIPS placement or HE readmissions - needs linked
claims with outcomes. SDUD is utilization-only (no diagnoses, no
encounters) and Part D has no outcomes. The outcome arm requires T-MSIS
(Transformed Medicaid Statistical Information System, research files via
CMS ResDAC, gated) or state all-payer claims databases. Documented in
datasets.md as the honest limit.

**Verdict.** Utilization contrast committed as an analysis note, not a DDW
abstract: the finding is one clean number (Medicaid > Part D, $1.6B/yr
combined) plus state distributions, but without an outcome arm it is a
research-brief paragraph, not a study. The outcome arm is a T-MSIS request.
