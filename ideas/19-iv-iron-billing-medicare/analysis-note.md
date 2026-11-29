# Idea 19 — real CMS Part B run (2015-2024), analysis note

Question: did GI clinicians switch IV iron formulations after the FIRM trial
showed ferric carboxymaltose (FCM) causes hypophosphatemia in half of IBD
patients (51% vs 8% for ferric derisomaltose, FDI)?

## Design

Interrupted time series / difference-in-differences on Medicare Part B
Physician & Other Practitioners "by Provider and Service" files, calendar
years 2015-2024 (CMS R25/R26 releases, downloaded 2026-11-28 from
data.cms.gov; dataset landing: Medicare Physician & Other Practitioners -
by Provider and Service). Rows are provider x HCPCS x place-of-service.

IV iron products and elemental-iron milligrams per billed service unit:
J1439 FCM x1mg, J1437 FDI x10mg, J1756 iron sucrose x1mg,
J1750 iron dextran x50mg, J2916 ferric gluconate x12.5mg, Q0138 ferumoxytol
x1mg. Grams = Tot_Srvcs x mg / 1000. Payment = Tot_Srvcs x Avg_Mdcr_Pymt_Amt.
GI arm: Rndrng_Prvdr_Type == "Gastroenterology". Comparator: all other
specialties.

Breakpoint: 2022 (first full calendar year after the FIRM ECCO presentation,
May 2021, doi:10.1093/ecco-jcc/jjab073.128). Sensitivity: 2023 (FIRM full
paper, Gut 2023;72:644-652). The FDA boxed warning on Injectafer
(September 2026) is outside the data window and motivates the question
retrospectively.

Primary endpoint: FCM share of billed elemental-iron grams, GI vs others,
pre (2016-2021) vs post (2022-2024); difference-in-differences in
percentage points. Secondary: FCM share among FCM+FDI (the two direct FIRM
comparators), total IV-iron grams and payments, billing-provider counts.

## Data notes

- 2015 file: tail truncated by a CMS rate-limit interruption; last partial
  record removed. Row counts still complete to within the last block.
- 2024: extracted from the full R26 file (PHY_R26_P05_V10_D24_Prov_Svc.csv).
- Extraction: grep of the six HCPCS codes from each full-year CSV; code in
  `code/analyze_iv_iron.py`.

## Results

Run 2026-11-28 with years 2015, 2017-2024 (2016 pending, rate-limited
CMS download; the pre-period mean uses 2017-2021, so 2016 does not affect
the pre/post contrast).

- GI FCM share of IV-iron grams: 94.0% pre (2017-2021) -> 89.7% post
  (2022-2024), -4.3pp. Other specialties: 46.3% -> 35.7%, -10.6pp.
  DiD +6.3pp (GI shifted less).
- FCM among FCM+FDI grams: other specialties 96.2% (2021) -> 50.1% (2024);
  GI 100% -> 97.7%.
- GI direct billing is tiny and shrinking: 26 GI billing entities, 763 g
  and $0.6M in 2024 vs $1.1M / 1,440 g in 2018. Non-GI billing is stable
  at ~$90-104M/yr, dominated by Hematology-Oncology (see
  results/specialty_2024.csv).
- 2015 caveat: the D15 release covers far fewer records (GI 130 g, others
  39.4 kg, $18.6M) - either genuinely lower IV-iron use early in the
  period or thinner release coverage; 2015 is plotted but excluded from
  pre/post means.
- Full table: results/fcm_share_by_year.csv; machine summary:
  results/summary.json.
