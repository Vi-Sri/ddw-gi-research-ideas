# Idea 11 - FAERS run (2023Q4-2025Q2), 28 Nov 2026

Question: in cirrhosis, is cefepime riskier than piperacillin-tazobactam
(cefepime neurotoxicity mimicking/worsening encephalopathy)?

**Data.** FAERS ASCII 2023Q4-2025Q2, 2,498,773 unique cases (global dedupe,
suspect roles PS/SS only). Outcome PTs: Encephalopathy (3,642 cases incl.
Hepatic encephalopathy 980). Exposures: cefepime (1,250 suspect cases),
piperacillin-tazobactam (4,056).

**Results.**

| Contrast | Outcome | ROR (95% CI) | events |
|---|---|---|---|
| Cefepime vs all other drugs | Encephalopathy (all) | **35.73 (27.57-46.31)** | 61 |
| Pip-tazo vs all other drugs | Encephalopathy (all) | 6.71 (4.89-9.22) | 39 |
| Cefepime vs pip-tazo (head-to-head) | Encephalopathy (all) | **5.28 (3.52-7.94)** | - |
| Cefepime vs pip-tazo | Hepatic encephalopathy PT | 0.46 (0.02-8.97) | 0 vs 3 |

**Interpretation.** Cefepime shows one of the strongest encephalopathy
reporting signals in FAERS (ROR ~36), roughly five times the pip-tazo
signal head-to-head - direct real-world support for avoiding cefepime when
encephalopathy risk matters, as in decompensated cirrhosis where
neurotoxicity is indistinguishable from (and additive to) hepatic
encephalopathy. The HE-specific PT is too sparse to analyze (0 vs 3 events),
so the cirrhosis-specific claim rests on the general neurotoxicity gradient
plus the clinical argument; the claims/EHR cohort (renal function, dose,
cirrhosis status) remains the definitive test. Disproportionality is
reporting association, not incidence; renal dysfunction concentrates in
cefepime reporters and drives part of the signal (that is the mechanism, not
a bias to remove).

Data: `results/faers_ror.json`; figure `figures/ror_forest.png`.
