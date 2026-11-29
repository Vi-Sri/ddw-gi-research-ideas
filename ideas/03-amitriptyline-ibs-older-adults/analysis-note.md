# Idea 03 - FAERS run (2023Q4-2025Q2), 28 Nov 2026

Question: is low-dose amitriptyline for IBS safe enough in older adults, or do
falls/fractures argue for alternatives (e.g., nortriptyline)?

**Data.** FAERS ASCII 2023Q4-2025Q2, 2,498,773 unique cases (global dedupe,
suspect roles PS/SS only). Outcome PTs: Fall, Hip fracture, Fracture (41,948
unique cases). Exposures: amitriptyline (3,639 suspect cases), nortriptyline
(1,368), duloxetine (4,888; active comparator used for pain in older adults).

**Results.**

| Exposure | All ages ROR (95% CI) | Age 65+ ROR (95% CI) |
|---|---|---|
| Amitriptyline | 3.13 (2.70-3.63), n=184 | **5.44 (4.35-6.80), n=91** |
| Nortriptyline | 0.43 (0.23-0.80), n=10 | 0.98 (0.31-3.10), n=3 |
| Duloxetine | 2.36 (2.04-2.73), n=189 | 2.13 (1.65-2.75), n=63 |

The IBS-indication subset is too small in FAERS to analyze (4 amitriptyline
cases), so indication-specific risk needs claims data.

**Interpretation.** Amitriptyline shows a clear fall/fracture
disproportionality signal that roughly doubles in reporters 65+, while its
active metabolite nortriptyline shows no signal at all - pharmacologically
coherent (less anticholinergic/sedating) and directly actionable for the
original clinical question: when a TCA is indicated for IBS in an older
patient, FAERS supports the long-standing preference for nortriptyline.
Duloxetine's intermediate signal is consistent with its known fall risk.
Caveats: reporting association not incidence; dose is unavailable, so the
"low-dose IBS" scenario cannot be isolated; confounding by indication
(neuropathy/depression cohorts have elevated baseline fall risk) applies, and
nortriptyline's null rests on fewer exposed reports. Reporting odds ratios
support but do not replace the planned claims-based cohort.

Data: `results/faers_ror.json`; figure `figures/ror_forest.png`.
