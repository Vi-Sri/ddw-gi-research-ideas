# Dataset properties required per idea

What each idea needs from a dataset before it is worth starting. Use as a checklist when evaluating a source.

| # | Idea | Must have | Nice to have | Deal-breaker if missing |
|---|---|---|---|---|
| 1 | Lactulose, sodium, HE | Timestamped sodium, lactulose administration, HE diagnosis, death | Fluid intake, dose in mL | No repeated sodium values |
| 2 | IBD after biologics | Drug names, MedDRA reaction terms, indication | Time to onset, outcome codes | None (FAERS covers it) |
| 3 | Amitriptyline IBS 65+ | IBS diagnosis, amitriptyline prescription, falls/fracture codes | Dose, anticholinergic burden | Fewer than a few hundred exposed |
| 4 | Hb thresholds UGIB+CAD | Serial hemoglobin, transfusion time, CAD, MI, rebleeding | Troponin, hemodynamics | Sparse hemoglobin sampling |
| 5 | ACLF 2026 vs EASL-CLIF | Organ-failure variables at listing, outcomes | Serial labs | No ventilation/pressor/dialysis/HE at listing |
| 6 | Stimulants and ischemic colitis | Large N, prescriptions, ischemic colitis codes | Dose, duration | Fewer than expected events for power |
| 7 | ED opioids in DGBI | ED visit with diagnosis, opioid given, later fills | Pain scores | No link from ED to outpatient fills |
| 8 | JAK + estrogen VTE | JAK and estrogen exposure, VTE, IBD diagnosis | IBD activity | Too few co-exposed patients |
| 9 | Oral vs IV bisphosphonate | Cirrhosis, varices, drug exposure | Variceal size, banding | Too few IV zoledronate users |
| 10 | Early rifaximin at first HE | First HE episode, rifaximin fills, readmission | HE grade | Outpatient fills missing |
| 11 | Cefepime vs pip-tazo | Daily antibiotic administration, HE, AKI labs | Infection source | No drug-day data |
| 12 | Post-albumin AKI | Hourly urine output, creatinine, oxygen support | Chest imaging | No urine output |
| 13 | Deskilling model | Defensible effect sizes with CIs | Local ADR data | No credible deskilling estimate |
| 14 | NLST liver | Chest CT covering liver, cause of death | Labs for FIB-4 | Too few liver-related deaths |
| 15 | Heat and cirrhosis deaths | Monthly deaths by area, temperature by area | Humidity, air conditioning | Counts suppressed everywhere |
| 16 | LLM MetALD | Notes with alcohol history, steatosis diagnosis, outcomes | Structured AUDIT-C | Alcohol rarely documented |
| 17 | Avoidable ERCP | ERCP procedure, pre-ERCP labs and imaging text, stone result | MRCP/EUS reports | Pre-ERCP imaging not in notes |
| 18 | NIS biliary drainage | Procedure codes by route, weights | Hospital characteristics | No usable code for EUS-guided drainage |
| 19 | IV iron billing | Product-level billing by specialty and year | Provider-level shift | Years after trial not yet released |
| 20 | Terlipressin uptake | Drug administration by hospital, HRS diagnosis | Hospital type | No inpatient drug data |
| 21 | Early TIPS uptake | TIPS procedure with date, variceal bleed | Child-Pugh/MELD | No procedure timing |
| 22 | Medicaid rifaximin | State coverage criteria | Claims linkage | Criteria not public |
| 23 | ACLF comfort measures | Code-status timestamps, organ support, death time | Ventilator and pressor detail | No code-status entries |
