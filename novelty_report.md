# Novelty Report

Source: shortlist in "DDW topics.pdf" (email from Harika, 25 Nov 2026). PubMed screen run 27 Nov 2026. Ratings are a first pass, not a full systematic search.

## Summary table

| # | Idea | Novelty | Closest existing work found | Main risk |
|---|---|---|---|---|
| 1 | Lactulose-driven hypernatremia and in-hospital mortality in HE (MIMIC-IV) | Low | Rao et al., "Lactulose-induced Hypernatremia in Cirrhotic Patients With Hepatic Encephalopathy", J Clin Gastroenterol, Nov 2025 | Already studied; need a different angle (time-varying sodium, dose-response, mortality) |
| 2 | New-onset IBD after bimekizumab / IL-13 vs IL-17A / IL-23 (FAERS) | Medium-High | Only case reports found (e.g. IL-17 inhibitor-associated new-onset IBD, 2 cases, Oct 2026) | FAERS reporting bias, small bimekizumab counts |
| 3 | Low-dose amitriptyline in IBS aged 65+: falls, fractures, arrhythmia, delirium (All of Us) | Medium-High | Nothing exact in PubMed screen; TCA harm in older adults is known generally | Small IBS 65+ cohort in All of Us; confounding by indication |
| 4 | Hb threshold 7/8/9 in UGIB with coronary disease (MIMIC-IV) | Medium | MINT trial (2023) in MI; no UGIB+CAD threshold comparison found | Observational threshold comparisons are heavily confounded |
| 5 | 2026 ACLF grade vs EASL-CLIF at transplant listing | High on the question, low on feasibility | Only older ACLF-before-transplant papers found | New definition variables may not exist in registry data |
| 6 | ADHD stimulants and ischemic colitis, adults under 50 | Medium-High | Case reports only (amphetamine-associated ischemic colitis 2022, fatal cases 2017) | Rare outcome, needs a large claims/EHR network |
| 7 | ED opioids for DGBI pain flares: persistent use and return visits | Medium-High | Nothing exact found | Persistent use needs outpatient fills linked to ED visits |
| 8 | JAK inhibitor + estrogen in women with IBD: VTE | High | Nothing found | Very few exposed patients; likely underpowered |
| 9 | Oral bisphosphonate vs IV zoledronate in cirrhosis with varices | Medium | Aug 2026 population-based cohort on oral bisphosphonates in cirrhosis with varices; ACG 2026 preventive-care guideline | The oral arm is now covered; the oral vs IV comparison is the remaining gap |
| 10 | Early rifaximin at first HE episode: how often, in whom, outcomes | Medium-High | Nothing exact found on early-start practice | Immortal time and indication bias |
| 11 | Cefepime vs pip-tazo in hospitalized cirrhosis: encephalopathy, AKI, death | Medium | General cefepime-neurotoxicity and pip-tazo AKI literature; no cirrhosis head-to-head found | Confounding by infection source and severity |
| 12 | 24 h after albumin for AKI: urine output and pulmonary congestion to predict recovery | Medium-High | Nothing exact found | Needs imaging or chart signs of congestion; MIMIC may lack them |
| 13 | AI deskilling vs CADe benefit: US model of interval cancers, deaths, surveillance colonoscopies | High for the model | Empirical deskilling studies exist (e.g. Sep 2026 prospective trial, Nov 2026 cluster RCT); no modeling paper found | Needs credible deskilling effect input and a validated microsimulation |
| 14 | Lung screening CT as liver screening (liver fat, spleen size, surface nodularity vs liver death, NLST) | High | Nothing found; one unpublished close study noted in the PDF (Cedars-Sinai, cardiac CT) | NLST access and segmentation workload; few liver deaths |
| 15 | Extreme-heat months and cirrhosis/HE deaths (CDC WONDER + NOAA) | Medium-High | Heat and mortality literature is large; cirrhosis-specific US work not found | WONDER suppresses small counts at county-month level |
| 16 | LLM reads drinking in notes to reclassify MASLD vs MetALD | Medium-High | Nothing exact; may read as a follow-on to the CT-report pipeline | Alcohol history in notes is sparse and noisy |
| 17 | LLM applies ASGE 2019 criteria to MIMIC-IV notes to count avoidable ERCPs (starred) | High | Caliskan, "Consequence-Weighted Evaluation of LLMs for ERCP Triage", Am Surg, 2026: evaluates LLM triage, does not count avoidable ERCPs or pancreatitis in MIMIC-IV | Cite and differentiate from the Am Surg paper |
| 18 | 2016-2023 NIS update: ERCP vs EUS-guided vs percutaneous biliary drainage | Medium | Last US national picture covers 1998-2013 per the PDF; nothing newer found | ICD-10-PCS codes for EUS-guided drainage are unreliable |
| 19 | Did GI billing shift IV iron after the FCM vs FDI hypophosphatemia trial? (CMS Part B) | High | Nothing found | Claims cannot show IBD diagnosis; short post-publication window |
| 20 | Terlipressin for HRS in US hospitals after FDA approval ("approved but absent") | Medium | HRS Harmony Consortium (Dec 2026) on US terlipressin experience; Apr 2026 national provider survey; Feb 2026 real-world comparison vs midodrine/octreotide | Outcomes are covered; hospital-level uptake and access gaps are the open piece |
| 21 | Early TIPS for high-risk variceal bleeding: underuse in the Baveno VII era | Medium | Several recent TIPS papers; none found on uptake after Baveno VII | Need ICD-10-PCS TIPS and "high-risk" proxy |
| 22 | Rifaximin access before first HE episode: Medicaid coverage around elective TIPS | High | Nothing found | Coverage policy varies by state and changes often |
| 23 | ACLF at 72 h in ICU: documented transition to comfort measures before death (MIMIC-IV) | High | Nothing found | Needs a reliable ACLF definition from MIMIC variables |

## Reading across the list
- **Strongest novelty with realistic data:** 17, 23, 19, 16, 14.
- **Novel but data-limited:** 5, 8, 12, 22.
- **Already partly done, reframe or drop:** 1, 9, 20.
- **Likely to score well at DDW as AI-in-GI:** 13, 16, 17.

## Per-idea notes on differentiating

1. Rao 2025 (single center, propensity-matched) already reports hypernatremia in HE with 60% vs 35% in-hospital mortality, and rectal lactulose as the main driver. A MIMIC-IV version would be a replication. Reframe as time-varying sodium, dose timing and mediation, or drop it. See papers/README.md.
2. FAERS signal analysis fits a single-author abstract. Compare bimekizumab and IL-13 agents against IL-17A and IL-23 with disproportionality statistics, adjusting for the known IL-17 and IBD link.
3. The PDF notes ATLANTIS as a hook. Use new-user design against another IBS drug class to reduce confounding.
4. Pair with a target-trial emulation framing; note MINT's population (MI) as the contrast.
5. The new 2026 definition is the novelty. Check variable availability before investing (see datasets.md).
9. Cite the Aug 2026 oral bisphosphonate cohort. The new question is oral vs IV, and IV zoledronate in varices has little data.
13. No modeling paper found. The input that matters is the deskilling effect size from the empirical studies; run scenarios, not a single estimate.
17. Cite Caliskan (Am Surg 2026). Position yours as a guideline-adherence audit of actual ERCPs, not an LLM triage benchmark.
20. Pivot from outcomes (covered by Harmony) to access: share of eligible HRS-AKI admissions given terlipressin, by hospital type.
