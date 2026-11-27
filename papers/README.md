# Paper reports

Reports on the closest published papers found in the 27 Nov 2026 PubMed screen. Reports marked **abstract read** summarize the PubMed abstract only; I did not read the full text. Entries marked **metadata only** list title, journal and date and need reading before use.

## 1. Rao et al. 2025: lactulose-induced hypernatremia in HE (abstract read)
- Citation: Rao AK, Gregoski MJ, Ibrahim A, Rockey DC. J Clin Gastroenterol, 20 Nov 2025. PMID 41525261. https://pubmed.ncbi.nlm.nih.gov/41525261/
- Design: single center (MUSC), admissions Jan 2018 to Dec 2023, 6,742 cirrhosis admissions, 1,651 with primary HE, propensity matching on HE and liver disease severity.
- Findings (abstract): 21% had hypernatremia; 6% reached sodium of 150 or more. Rectal lactulose was the strongest predictor (OR 7.12). Mortality was 60% with hypernatremia vs 35% without.
- Impact on idea 1: the headline question (hypernatremia and mortality in HE) is already answered at one center. A MIMIC-IV version would be a replication. Differentiate with time-varying sodium modeling, dose-timing, a multicenter or different-era population, or the mediation question (is sodium the cause or a marker of severity).

## 17. Caliskan 2026: LLM triage for ERCP (abstract read)
- Citation: Caliskan YK. Am Surg 2026 Dec;92(12):3251-3258. PMID 42348911. https://pubmed.ncbi.nlm.nih.gov/42348911/
- Design: in-silico study, 100 locked synthetic vignettes mapped to ASGE/ESGE standards, three LLMs, zero-shot, temperature 0.
- Findings (abstract): accuracy 96.0% (GPT-5.5), 90.0% (Gemini 3.0 Pro), 84.0% (Claude 4 Opus); Claude produced the most under-triage errors.
- Impact on idea 17: confirms the idea is different. This paper uses synthetic cases and tests LLM triage. Idea 17 audits real ERCPs in MIMIC-IV notes and counts avoidable procedures and pancreatitis. Cite it as prior LLM-on-ASGE work and state the difference.

## 9. Zhalka et al. 2026: oral bisphosphonates with esophageal varices (metadata only; abstract not shown in PubMed text)
- Citation: Zhalka A, et al. Pol Arch Intern Med 2026 Aug 25;136(7-8):17352. PMID 42496169. https://pubmed.ncbi.nlm.nih.gov/42496169/
- Population-based retrospective cohort (Clalit Health Services, Israel). Read the full text for outcomes and whether IV agents were studied.

## 20. HRS Harmony Consortium 2026 (metadata only, abstract not read)
- Citation: Patidar KR, et al. Clin Gastroenterol Hepatol 2026 Dec;24(12):3293-3305. PMID 42107856. https://pubmed.ncbi.nlm.nih.gov/42107856/
- US multicenter experience with terlipressin: response, mortality, transplant outcomes. Likely covers outcomes among treated patients, not hospital-level access.
- Also see: national provider survey, Hepatol Commun 2026 (PMID 41921139) and real-world comparison vs midodrine plus octreotide, Clin Transl Gastroenterol 2026 (PMID 41472624).

## 13. Deskilling and CADe evidence for the model inputs
- Pedersen et al., Endoscopy 2026 Sep;58(9):1003-1014, PMID 42235541, https://pubmed.ncbi.nlm.nih.gov/42235541/ (abstract partly read). Prospective multicenter pragmatic trial, 13 endoscopists, 5,013 colonoscopies, three phases (before CADe, during, after removal), primary end point polyp detection of 5 mm or larger. The abstract excerpt I read says CADe temporarily increased detection; the rest of the result was cut off, so read the full abstract for the post-removal change before using it as a model input.
- Dominitz et al., Gastroenterology 2026 Nov;171(5):870-884, PMID 42250891, https://pubmed.ncbi.nlm.nih.gov/42250891/ (abstract partly read). VA cluster randomized deployment of CADe. Background states real-world studies generally failed to show a benefit; result not read.
- Both supply real-world effect sizes for model inputs. Extract effect and CI from the full text.

## Other related items (metadata only)
| Idea | Paper | PMID |
|---|---|---|
| 2 | IL-17 Inhibitor-Associated New Onset IBD: two cases, ACG Case Rep J, Oct 2026 | 42923925 |
| 6 | Amphetamine/Dextroamphetamine-associated ischemic colitis, Am J Ther 2022 | 32618593 |
| 6 | A fatal case of amphetamine-induced ischaemic colitis, Ann R Coll Surg Engl 2017 | 28853604 |
| 9 | ACG Clinical Guideline: Preventive Care for Patients With Cirrhosis, Am J Gastroenterol Oct 2026 | 42831646 |
| 9 | Low screening rates and high osteoporosis prevalence in cirrhosis, Aliment Pharmacol Ther 2024 | 38059360 |
| 21 | Early TIPS in cirrhosis with ascites (eTIPS) RCT protocol/report, Trials 2025 | 41039580 |
| 5 | Clinical course of ACLF before transplant and post-transplant survival, J Hepatol 2020 | 31669304 |

All links use real PMIDs returned by PubMed E-utilities on 27 Nov 2026.
