# Idea 06 - FAERS cross-check run (2023Q4-2025Q2), 28 Nov 2026

The primary design (TriNetX new-user cohort) needs a licensed claims/EHR
network, so we executed the plan's step-4 FAERS cross-check on the full
public FAERS dump as a stand-alone disproportionality analysis.

**Data.** FAERS ASCII quarterly files 2023Q4-2025Q2 (7 quarters). 2,498,773
unique cases after global dedupe by caseid (latest caseversion). Suspect
roles (PS/SS) only. Outcome: MedDRA PT "Colitis ischaemic" (680 unique
cases). Exposures: lisdexamfetamine, methylphenidate, amphetamine(s),
atomoxetine (non-stimulant ADHD comparator), matched on generic + US/EU
brand names.

**Results.**

| Exposure | Cases with IC / exposed | ROR (95% CI), all ages | under 50 |
|---|---|---|---|
| Any stimulant | 1 / 14,549 | 0.25 (0.04-1.79) | 0.51 (0.07-3.64) |
| Lisdexamfetamine | 1 / 4,268 | 0.86 (0.12-6.12) | 2.06 (0.29-14.75) |
| Methylphenidate | 0 / 4,997 | 0.37 (0.02-5.87) | 0.70 (0.04-11.29) |
| Amphetamine | 0 / 5,670 | 0.32 (0.02-5.17) | 0.60 (0.04-9.64) |
| Atomoxetine | 0 / 1,798 | 1.02 (0.06-16.33) | 1.52 (0.09-24.41) |

**Interpretation.** No disproportionality signal: exactly one ischemic-colitis
report among 14,549 stimulant-suspect cases, below the background rate (ROR
0.25). The under-50 slice (the hypothesis's target group) is likewise null.
However, the outcome is rare (680 reports total), so the confidence intervals
exclude only very large effects (upper bound ~1.8 all-ages, ~3.6 under-50);
FAERS cannot rule out a modest association, and reporting of a young-adult
elective-medication adverse event is plausibly under-ascertained. The
published concern rests on case reports; this analysis shows no detectable
reporting signal at current volumes. A claims-based new-user cohort (the
primary design) remains the informative test - FAERS argues the effect, if
real, is not large.

Null result reported in full in `results/faers_ror.json`;
`figures/ror_forest.png`; pipeline `code/faers_ror.py`.
