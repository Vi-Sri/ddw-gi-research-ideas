# Idea 01 - FAERS run (2023Q4-2025Q2), 28 Nov 2026

Question: does lactulose for hepatic encephalopathy cause clinically important
hypernatremia (worsening HE management)?

**Data.** FAERS ASCII 2023Q4-2025Q2, 2,498,773 unique cases (global dedupe,
suspect roles PS/SS only). Outcome PT "Hypernatraemia" (591 unique cases).
Exposures: lactulose (669 suspect cases), rifaximin (2,197) as active
comparator.

**Result.** Zero hypernatremia reports under either drug. ROR lactulose vs
all other drugs 3.15 (0.20-50.53); lactulose vs rifaximin 3.28 (0.07-165.59).
Point estimates are uninformative - they rest on a Haldane 0.5 correction with
zero observed events.

**Interpretation.** FAERS cannot answer this question: lactulose is an old
generic with minimal suspect-drug reporting at all (669 reports in 7 quarters
across 2.5M cases), so a rare electrolyte outcome is invisible here. The
clinical concern (lactulose-driven dehydration/hypernatremia precipitating HE)
is documented in case series; confirming frequency and dose-dependence needs a
source with labs: MIMIC-IV/eICU sodium trajectories after lactulose start, or a
claims+EHR cohort. Flagged as the follow-up design. Underpowered null reported
for completeness in `results/faers_ror.json`.
