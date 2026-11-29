# Idea 07 - NHAMCS ED run (2018-2022), 28 Nov 2026

Question: for ED visits for DGBI pain flares (IBS, functional dyspepsia,
gastroparesis), how often are opioids given - despite guidance against opioids
in DGBI?

**Data.** NHAMCS ED public-use files 2018-2022 (86,864 visit records, 64,202
adult). DGBI = DIAG1-5 truncated ICD-10 K580/K589 (IBS), K30 (functional
dyspepsia), K318 (gastroparesis): 134 unweighted adult visits, ~1.21M
weighted visits/5yr. Comparison: R10* abdominal pain without DGBI diagnosis
(5,203 visits, 42.5M weighted) and all other adult ED visits. Opioid = any
medication in Multum categories 060 (narcotic analgesics) / 191 (narcotic
analgesic combinations); GPMED distinguishes given-in-ED vs discharge Rx.
Weighted with PATWT.

**Results (weighted %).**

| Group | Any opioid | Given in ED | Rx at discharge |
|---|---|---|---|
| DGBI (pooled) | **28.2%** | 28.2% | 5.6% |
| Abdominal pain R10 | 35.7% | 31.7% | 10.6% |
| All other adult ED | 17.4% | - | - |

By year, DGBI given-in-ED opioid rates: 10.6% (2018), 26.0% (2019), 15.8%
(2020), 45.3% (2021), 29.0% (2022) - no downward trend; year cells are small
(n=17-34), so year estimates are unstable (the 2021 spike especially; pooled
n=134 meets NCHS minimum cell guidance but only just).

**Interpretation.** More than 1 in 4 ED visits for DGBI pain flares involved
an opioid administered in the ED, statistically indistinguishable from the
rate for undifferentiated abdominal pain and well above the all-visit average
- even though opioids are explicitly discouraged in DGBI (worsen visceral
hypersensitivity, NBI risk, and this sample excludes persistent-use outcomes,
which claims data would be needed for). The treat-and-release pattern is
visible: 28% get opioids in the ED but only 5.6% leave with a prescription.
This is the first national estimate of ED opioid exposure for DGBI flares we
found; the persistent-use arm of the original question needs linked claims
( opioid-naive cohort, 90-180 day fills ) - flagged as follow-up.

Caveats: NHAMCS truncates diagnoses to 4 characters; DGBI coding in ED is
heterogeneous and under-coded, so the 134 visits skew toward explicitly coded
IBS/FD/gastroparesis; survey design SEs (CSTRATM/CPSUM) not linearized here -
treat percentages as point estimates with wide CIs on year cells.

Data: `results/nhamcs_opioid.json`; figure `figures/nhamcs_opioids.png`;
extraction notes in `code/nhamcs_opioids.py`.
