# Strategies

## Suggested order of work
1. **Idea 23** (ACLF comfort measures): fully specified, one public-credentialed dataset, a feasibility count gets you an answer in days.
2. **Idea 17** (avoidable ERCP, starred): high novelty and fits the AI angle. Read Caliskan 2026 first.
3. **Idea 19** (IV iron billing): public data, no credentialing, fast.
4. **Idea 16** (LLM MetALD): reuses an LLM pipeline; needs a validation set.
5. **Idea 14** (NLST liver): high novelty, slower because of CDAS access and imaging work.
6. **Idea 13** (deskilling model): no data access needed; depends on defensible inputs.

Reframe or deprioritize 1, 9 and 20 until the closest papers are read.

## Cross-cutting rules
- Run a proper PubMed, Embase and DDW/ACG abstract search before committing to any idea; this repo's screen is a first pass.
- Write the protocol and code lists before looking at outcomes.
- Prefer new-user, active-comparator designs for drug questions; use clone-censor-weight or landmark methods to avoid immortal time.
- For LLM extraction, hand-label a validation set and report precision and recall.
- MIMIC and PhysioNet data cannot go to commercial LLM APIs unless the provider terms meet PhysioNet rules.
- Check every ICD-10-PCS, HCPCS and MedDRA code list against the source before use.

## Per-idea designs

### 1. Lactulose-driven hypernatremia and in-hospital mortality in hepatic encephalopathy
- Design: Retrospective cohort of adults admitted with cirrhosis and HE who received lactulose. Exposure: sodium >=145 (and >=150) after lactulose start, treated as time-varying. Outcome: in-hospital death.
- Analysis: Cox model with time-varying sodium; marginal structural model for time-varying confounding (MELD-Na, infection, GI bleed, AKI, diuretics); lactulose cumulative dose as a mediator or dose-response term. Sensitivity: exclude sodium >145 at admission, landmark analysis at 48 h.
- Pitfalls: Reverse causation (sicker patients get more lactulose and become hypernatremic); sodium measured at irregular times; free-water replacement not captured; overlap with Rao 2025.

### 2. New-onset IBD after bimekizumab or IL-13 biologics vs IL-17A or IL-23 comparators
- Design: Pharmacovigilance disproportionality study. Cases: MedDRA PTs for Crohn's disease, ulcerative colitis, colitis, IBD. Compare target drugs against IL-17A and IL-23 inhibitors, restricted to dermatologic indications.
- Analysis: Deduplicate by CASEID; ROR, PRR and IC with 95% CI; restrict to psoriasis/atopic dermatitis indications; exclude reports with pre-existing IBD in INDI or narrative; time-to-onset using EVENT_DT versus therapy start; sensitivity excluding concomitant biologics.
- Pitfalls: Stimulated reporting after publicity; Weber effect for new drugs (bimekizumab approved late 2023); small counts; cannot give incidence.

### 3. Low-dose amitriptyline in adults 65+ with IBS: falls, fractures, arrhythmia, delirium
- Design: New-user, active-comparator cohort among IBS patients 65+ (amitriptyline vs another IBS-directed agent such as dicyclomine or SSRI, chosen after checking sample sizes). Outcomes within 90 and 180 days.
- Analysis: Propensity weighting (age, sex, polypharmacy, dementia, prior falls, anticholinergic burden); Cox or Poisson for outcomes; E-values for unmeasured confounding.
- Pitfalls: Cohort may be too small after 65+ and new-user filters; dose is hard to recover; falls are under-coded; cell-size suppression under 20.

### 4. Hemoglobin thresholds 7, 8 and 9 in upper GI bleeding with coronary disease
- Design: Target-trial emulation: eligible adults with UGIB and CAD; strategies = transfuse when Hb <7, <8, <9. Outcomes: MI, rebleeding, 30-day death.
- Analysis: Clone-censor-weight to avoid immortal time; inverse probability of censoring weights for deviation from strategy; time-varying confounders (Hb trend, hemodynamics, anticoagulants).
- Pitfalls: Severe confounding by indication; troponin ordering drives MI detection; hemoglobin sampling frequency; few patients per strategy.

### 5. 2026 ACLF grade vs EASL-CLIF at liver transplant listing
- Design: Retrospective cohort of listed adults with cirrhosis. Classify ACLF by the 2026 global definition and by EASL-CLIF. Outcomes: waitlist death, post-transplant survival.
- Analysis: Compare discrimination (C-statistic, time-dependent AUC), calibration and net reclassification; competing risks (transplant vs death) with Fine-Gray.
- Pitfalls: Registry may lack ventilation, pressor, dialysis or HE grade at listing; listing-time snapshot may miss rapid change; definition published only Oct 30, 2026, so confirm the exact criteria before coding.

### 6. ADHD stimulants and ischemic colitis in adults under 50
- Design: New-user cohort of adults 18-49 starting amphetamine or methylphenidate vs matched non-users (or atomoxetine as active comparator). Outcome: ischemic colitis (ICD-10 K55.0x, **verify**) with hospital or colonoscopy confirmation.
- Analysis: Propensity matching; Cox for time to first event; negative-control outcomes; stratify by agent and dose; exclude prior ischemic colitis.
- Pitfalls: Rare outcome (low power); misclassification in claims; confounding by cocaine/other stimulant use and constipation drugs.

### 7. ED opioids for disorders of gut-brain interaction pain flares
- Design: Retrospective cohort of opioid-naive adults with an ED visit for a DGBI pain flare. Exposure: opioid given or prescribed at the visit. Outcomes: persistent use (fills at 90-180 days), 30-day ED return.
- Analysis: Propensity or overlap weighting; Poisson/logistic for persistent use; sensitivity with different persistence definitions; stratify by diagnosis.
- Pitfalls: ED-administered opioids are invisible in outpatient claims; DGBI coding is heterogeneous; confounding by pain severity.

### 8. JAK inhibitor plus estrogen in women with IBD: VTE risk
- Design: Cohort of women with IBD starting a JAK inhibitor, split by concurrent estrogen exposure vs none. Outcome: VTE.
- Analysis: Propensity matching on VTE risk factors (age, BMI, IBD activity, steroid use, prior VTE); incidence rates and hazard ratios; interaction on additive scale.
- Pitfalls: Likely underpowered; IBD activity itself raises VTE risk; contraceptive type misclassification.

### 9. Oral bisphosphonate vs IV zoledronate in cirrhosis with varices
- Design: Active-comparator new-user cohort of patients with cirrhosis and varices starting oral bisphosphonate or IV zoledronate.
- Analysis: Propensity weighting; Cox for variceal bleeding, ulcer, fracture; competing risk of death; prespecify variceal size/banding as a stratum if available.
- Pitfalls: Few IV zoledronate users; variceal size rarely coded; confounding by osteoporosis severity.

### 10. Rifaximin started at the first hepatic encephalopathy episode
- Design: Cohort of patients with first HE hospitalization on lactulose; exposure = rifaximin started within 30 days of the index discharge vs not.
- Analysis: Describe prescribing by site and patient factors; propensity weighting; Cox for HE readmission and death with immortal-time handling (landmark or time-varying exposure).
- Pitfalls: Immortal time bias; indication bias (sicker patients get rifaximin); unobserved HE grade; insurance and cost drive prescribing.

### 11. Cefepime vs piperacillin-tazobactam in hospitalized cirrhosis
- Design: Active-comparator cohort of patients with cirrhosis receiving empiric cefepime or pip-tazo; outcomes within 7 and 14 days: new HE, AKI (KDIGO), death.
- Analysis: Propensity weighting on infection source, MELD, baseline HE and creatinine, concurrent vancomycin; Cox/logistic; negative-control outcome.
- Pitfalls: Confounding by infection type and renal function; vancomycin co-exposure drives the pip-tazo AKI signal; HE detection bias.

### 12. Urine output and pulmonary congestion 24 h after albumin in cirrhosis AKI
- Design: Cohort of cirrhosis patients with AKI given albumin; predictors at 24 h; outcomes: AKI recovery, respiratory deterioration.
- Analysis: Logistic or Cox models; ROC and decision curve for urine output thresholds; define congestion from imaging reports (NLP) or oxygen need.
- Pitfalls: Pulmonary congestion is poorly captured; urine output charting varies; small cohort.

### 13. AI deskilling vs computer-aided polyp detection: US model of interval cancers, deaths and surveillance
- Design: Microsimulation or Markov model of a US screening cohort under scenarios: no CADe, CADe with no deskilling, CADe with deskilling at varying severity.
- Analysis: Probabilistic sensitivity analysis on ADR change and deskilling magnitude; outcomes per 100,000 screened: interval cancers, CRC deaths, extra surveillance colonoscopies; threshold analysis for the deskilling size that cancels the benefit.
- Pitfalls: Deskilling effect size is uncertain and from few studies; ADR-to-interval-cancer link; model calibration.

### 14. Lung screening CT as liver screening
- Design: Retrospective cohort of NLST participants with chest CT covering the upper liver and spleen. Features: liver attenuation (fat), spleen volume, liver surface nodularity. Outcome: liver-related death.
- Analysis: Cox with competing risk (lung cancer and cardiovascular death); discrimination and net benefit vs FIB-4 if labs exist; stratify by alcohol and BMI.
- Pitfalls: Few liver-related deaths; chest CT may cut off the liver; heavy smokers die of other causes (competing risks).

### 15. Extreme-heat months and deaths from cirrhosis and HE
- Design: Time-series or case-crossover design on county or state by month. Exposure: heat anomaly or extreme-heat days. Outcome: deaths with cirrhosis or HE as underlying or contributing cause (code list **verify**).
- Analysis: Distributed-lag nonlinear model with Poisson or quasi-Poisson; adjust for seasonality, year, population; effect modification by region and age.
- Pitfalls: WONDER suppresses small counts; ecological fallacy; ICD coding of HE as a cause is inconsistent.

### 16. How much MASLD is really MetALD: LLM reading alcohol use in notes
- Design: Cohort of patients with steatotic liver disease. LLM extracts drinks per week or grams per week; reclassify to MASLD vs MetALD using the 2023 consensus thresholds (verify current gram cutoffs). Compare outcomes.
- Analysis: Annotate 200-300 notes by hand; report extraction precision/recall; Cox or logistic for outcomes by reclassified group; sensitivity analysis on cutoffs and missing alcohol data.
- Pitfalls: Alcohol history is often missing or vague; social desirability; must use a local or compliant model for MIMIC notes.

### 17. Avoidable ERCPs via LLM application of ASGE 2019 criteria (starred idea)
- Design: Cohort of patients who had ERCP for suspected choledocholithiasis. Pre-procedure data extracted by LLM and rules: imaging findings, bilirubin, ALP/ALT/AST, age, cholangitis. Classify as high, intermediate or low risk using ASGE 2019. Avoidable = low-risk patients who went straight to ERCP with no stone found. Outcome: post-ERCP pancreatitis.
- Analysis: Hand-label a validation set; compare LLM classification to clinician labels; report share of low-risk ERCPs, stone-negative rate, pancreatitis rate; logistic model for predictors of avoidable ERCP.
- Pitfalls: Pre-ERCP imaging not always in notes; timing of labs vs decision; single center; local-model requirement.

### 18. 2016-2023 NIS update: ERCP vs EUS-guided vs percutaneous biliary drainage
- Design: Serial cross-sectional study. Procedures by route, indication (malignant vs benign), hospital type; outcomes: mortality, length of stay, cost, complications.
- Analysis: Survey-weighted trends (joinpoint); multivariable models; propensity adjustment for route comparisons.
- Pitfalls: EUS-guided drainage lacks a clean ICD-10-PCS code (verify first); cannot distinguish failed ERCP followed by rescue; administrative coding.

### 19. Did GI clinicians switch IV iron after the FCM vs FDI hypophosphatemia trial?
- Design: Interrupted time series of the share of IV iron billed by GI clinicians by formulation, standardized per gram of iron, before and after the trial publication. Context: Sept 2026 FDA boxed warning.
- Analysis: Segmented regression with year as the time unit (annual data); compare with other specialties as a control; descriptive provider-level shifts.
- Pitfalls: Annual data gives few time points; claims lack IBD diagnosis; the FDA warning overlaps the window; latest data year may predate the trial effect.

### 20. Terlipressin for HRS in US hospitals after FDA approval (approved but absent?)
- Design: Hospital-level cross-section and trend of HRS-AKI admissions treated with terlipressin vs midodrine/octreotide or norepinephrine, by hospital type and transplant status.
- Analysis: Hospital-level rates by quarter since approval; mixed-effects logistic for patient and hospital predictors.
- Pitfalls: HRS-AKI coding is imprecise; terlipressin contraindication (hypoxia, ACLF grade 3) limits true eligibility; prices and formulary changes.

### 21. Early TIPS for high-risk variceal bleeding: underuse in the Baveno VII era
- Design: Serial cross-sectional study of admissions with variceal bleeding in cirrhosis. High-risk proxy: Child-Pugh C 10-13 or B with active bleeding (limited in NIS). Exposure: TIPS within 72 h or index admission.
- Analysis: Trend in early TIPS before vs after 2022; factors by hospital volume and transplant center; outcomes versus no TIPS with weighting.
- Pitfalls: NIS lacks Child-Pugh or MELD; timing of TIPS within admission is coarse; ICD-10-PCS TIPS code needs verification.

### 22. Rifaximin access before a first HE episode: Medicaid coverage around elective TIPS
- Design: Policy review of rifaximin criteria across states (requires prior HE episode or not), optionally linked to claims for patients with elective TIPS.
- Analysis: Systematic coding of 50 states plus DC criteria; descriptive map; if claims, fills of rifaximin before and after TIPS.
- Pitfalls: Policies change often; criteria text is ambiguous; claims access is slow.

### 23. ACLF at 72 h in ICU: transition to comfort measures before death
- Design: Cohort: ICU patients alive at 72 h on ventilation, vasopressors or dialysis, no earlier comfort-measures-only entry, regardless of transplant eligibility. Primary result among ICU deaths: percent with a documented comfort-measures-only transition, median hours from that entry to death, percent first documented in the final 24 h. DNR/DNI is a separate status.
- Analysis: Descriptive primary analysis. First feasibility check: count patients with enough data to establish ACLF, ICU deaths, and timestamped comfort-measures entries. CLIF-C ACLF >70 only as a secondary analysis if day-3 West Haven grade can be rebuilt (sedation makes GCS unreliable).
- Pitfalls: Code-status timestamp is charting time, not decision time; ACLF reconstruction from MIMIC variables is imperfect; single center.
