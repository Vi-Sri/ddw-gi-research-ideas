# Datasets

Access notes are from general knowledge of each resource. Confirm current access terms, version numbers and codes before use. Items marked **verify** are codes or details to check against the source.

## Quick reference

| # | Idea | Primary data | Access | Backup data |
|---|---|---|---|---|
| 1 | Lactulose, hypernatremia, HE mortality | MIMIC-IV (hosp: labs, prescriptions, emar) | PhysioNet credentialed, CITI training | eICU-CRD, TriNetX, Epic Cosmos |
| 2 | New-onset IBD after IL-17/IL-13/IL-23 biologics | FAERS | Public (FDA quarterly files, openFDA) | VigiBase (request), EudraVigilance (public line listings) |
| 3 | Amitriptyline in IBS aged 65+ | All of Us Researcher Workbench | Registered access, data use agreement | Medicare 5% claims, Optum/MarketScan, TriNetX |
| 4 | Hb thresholds in UGIB with CAD | MIMIC-IV (+ ED module) | PhysioNet credentialed | eICU-CRD, Premier, TriNetX |
| 5 | 2026 ACLF vs EASL-CLIF at listing | UNOS/SRTR STAR files | Data request to UNOS / SRTR | CLIF Consortium sites, local transplant center data |
| 6 | ADHD stimulants and ischemic colitis | Claims or EHR network (TriNetX, Optum, MarketScan) | Institutional license | All of Us, FAERS (signal only) |
| 7 | ED opioids in DGBI | HCUP NEDS (index ED visits) | Purchase, DUA | Claims with pharmacy fills (Optum, MarketScan, Medicaid TAF), TriNetX |
| 8 | JAK inhibitor + estrogen, VTE in IBD | TriNetX or claims | Institutional license | FAERS (signal), Optum |
| 9 | Oral vs IV bisphosphonate in cirrhosis + varices | TriNetX / claims / VA CDW | License or VA access | Medicare 5%, Optum |
| 10 | Early rifaximin at first HE | VA Corporate Data Warehouse, claims | VA research approval, or license | MIMIC-IV (inpatient only), Medicare Part D, Komodo, Truveta |
| 11 | Cefepime vs pip-tazo in cirrhosis | MIMIC-IV, Premier Healthcare Database | PhysioNet; Premier license | Epic Cosmos, VA CDW |
| 12 | 24 h post-albumin predictors in HRS/AKI | MIMIC-IV (urine output, chartevents, radiology) | PhysioNet credentialed | eICU-CRD, local prospective chart review |
| 13 | AI deskilling vs CADe benefit, US model | Published parameters + CRC microsimulation | Public literature; CISNET models | SEER, USPSTF modeling inputs |
| 14 | Lung screening CT as liver screening | NLST CT images + cause-of-death data | NCI Cancer Data Access System (CDAS) request | MESA CT, other screening cohorts |
| 15 | Extreme heat and cirrhosis/HE deaths | CDC WONDER multiple cause of death + NOAA | Public | NVSS restricted-use (county-month), PRISM, ERA5 |
| 16 | LLM-read alcohol use, MASLD vs MetALD | MIMIC-IV-Note + MIMIC-IV | PhysioNet credentialed | Local EHR notes with IRB |
| 17 | Avoidable ERCP via ASGE 2019 criteria (starred) | MIMIC-IV-Note + MIMIC-IV hosp/ED | PhysioNet credentialed | Local EHR notes |
| 18 | NIS ERCP vs EUS-guided vs percutaneous drainage | HCUP NIS 2016-2023 | Purchase, DUA | HCUP NRD, state inpatient databases |
| 19 | IV iron billing shift after FCM/FDI trial | CMS Medicare Part B Physician & Other Practitioner by Provider and Service | Public download | Medicare Part D prescriber file (oral only, not IV) |
| 20 | Terlipressin uptake after FDA approval | Premier Healthcare Database | License | Vizient, Epic Cosmos, HCUP NIS (no drug data) |
| 21 | Early TIPS in variceal bleeding after Baveno VII | HCUP NIS / NRD | Purchase, DUA | Premier, TriNetX, VA CDW |
| 22 | Rifaximin coverage around elective TIPS (Medicaid) | State Medicaid formulary/PDL documents + T-MSIS Analytic Files | Public documents; TAF via DUA | Medicaid State Drug Utilization Data (public, drug-level only) |
| 23 | ACLF at 72 h, comfort measures before ICU death | MIMIC-IV (icu module) | PhysioNet credentialed | eICU-CRD (limited code status), CLIF Consortium |

## Detail per resource

### MIMIC-IV (ideas 1, 4, 10, 11, 12, 16, 17, 23)
- Needs CITI "Data or Specimens Only Research" training and a signed PhysioNet DUA. Approval usually takes days.
- Modules: `hosp` (admissions, diagnoses_icd, labs, prescriptions, emar, procedures), `icu` (icustays, chartevents, inputevents, procedureevents), `ed`, and **MIMIC-IV-Note** (discharge summaries, radiology reports) as a separate credentialed download.
- Single-center (Beth Israel Deaconess), so say so as a limitation.
- **LLM use on MIMIC notes:** the PhysioNet DUA bars sending data to external APIs unless the provider is set to not retain data. Use a local open-weight model or a compliant private endpoint. Check the current PhysioNet guidance before ideas 16 and 17.
- Idea 23 variables: code status entries in `chartevents` (find the code status item IDs in `d_items`; comfort measures only is an explicit value), ventilation in `procedureevents`, vasopressors in `inputevents`, dialysis in `procedureevents`/`chartevents`, death from `admissions.deathtime` and `patients.dod`.
- Idea 17 variables: ERCP via ICD-10-PCS/ICD-9 procedure codes (**verify** code list); LFTs and bilirubin in `labevents`; ultrasound/CT/MRCP findings in radiology notes; cholangitis and pancreatitis from diagnoses.

### FAERS (idea 2)
- Quarterly ASCII files from FDA, or openFDA API. Deduplicate by CASEID and keep the latest version.
- Map reaction terms with MedDRA preferred terms for Crohn's disease, colitis ulcerative, inflammatory bowel disease, colitis. Use drug names with brand and generic synonyms (bimekizumab/Bimzelx; IL-13 agents such as tralokinumab, lebrikizumab; IL-17A such as secukinumab, ixekizumab; IL-23 such as guselkumab, risankizumab, tildrakizumab).
- Bimekizumab was approved for plaque psoriasis in the US in late 2023, so exposure time is short. Report case counts, not only ratios.

### All of Us (idea 3)
- Registered tier covers EHR, surveys and some measurements. Define IBS with ICD codes plus exclusion of IBD/celiac; define exposure as low-dose amitriptyline (10-25 mg) prescriptions if dose is recoverable from drug exposure records.
- Cell counts under 20 are suppressed in output, so check the size of the 65+ IBS cohort first.

### UNOS/SRTR (idea 5)
- STAR files carry listing labs (bilirubin, INR, creatinine, sodium, albumin) and some support variables. The new 2026 ACLF definition and EASL-CLIF organ-failure grading need ventilation, vasopressors, dialysis and HE grade at listing. Several of these are partial or missing in registry data. Check the data dictionary first. If too many are missing, use a single center or the CLIF Consortium.

### HCUP NIS / NEDS / NRD (ideas 7, 18, 21)
- NIS is a 20% sample of US discharges; use survey weights (DISCWT, strata, cluster). Redesigned in 2012, so avoid mixing pre-2012 trend lines without adjustment.
- ICD-10-PCS procedure codes for ERCP, EUS-guided biliary drainage and percutaneous biliary drainage need a careful code list (**verify**; EUS-guided drainage has no clean dedicated code). Pilot with chart-level validation or a state database.
- NEDS gives ED visits but has no outpatient fills, so persistent opioid use (idea 7) needs a claims source.

### CMS Part B public file (idea 19)
- "Medicare Physician & Other Practitioners by Provider and Service" is public, annual, by NPI and HCPCS, with provider specialty. Filter specialty to Gastroenterology.
- HCPCS J-codes for IV iron products (ferric carboxymaltose, ferric derisomaltose and others) must be confirmed against the current CMS HCPCS file (**verify**). Standardize per gram of iron.
- Annual data lag means the post-publication period may be short. Check which year is the latest released.

### CDC WONDER + NOAA (idea 15)
- Multiple Cause of Death on WONDER: ICD-10 K70.x, K74.x, K76.6 etc. (**verify** list); counts under 10 are suppressed and monthly resolution is available by state, with county-level month often suppressed. A county-month design may need NVSS restricted-use files.
- NOAA: nClimDiv county temperatures, or PRISM / ERA5 gridded data aggregated to county.

### NLST via CDAS (idea 14)
- Apply to NCI CDAS. Imaging is separate from the clinical dataset. Plan for storage and a segmentation pipeline (for example TotalSegmentator for liver and spleen). Liver-related death needs cause-of-death coding, which NLST provides in limited form. Check the count of liver-related deaths before committing.

### Claims and EHR networks (ideas 3, 6, 8, 9, 10, 11, 20)
- TriNetX: fast cohort building and built-in propensity matching, but limited detail and no raw-data export; reviewers sometimes push back on over-reliance. Epic Cosmos and Truveta are similar.
- Optum Clinformatics/MarketScan: claims with fills, good for new-user designs.
- Premier PHD: inpatient drug administration by day, good for antibiotics and terlipressin (ideas 11, 20).
- VA CDW: strong for cirrhosis, but mostly male veterans.

### Medicaid (idea 22)
- Coverage is a policy question first. Collect each state's preferred drug list and prior-authorization criteria for rifaximin (Xifaxan), then link to T-MSIS claims if a DUA is feasible. State Drug Utilization Data is public and gives drug counts, not patient history.
