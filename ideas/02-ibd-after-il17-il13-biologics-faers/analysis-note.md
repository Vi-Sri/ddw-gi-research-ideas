# Idea 02 — real FAERS run (2023Q4-2025Q2), 28 Nov 2026

Pipeline: `code/faers/run_real_faers.py` over 7 quarterly ASCII zips, cases
deduplicated GLOBALLY across quarters (latest caseversion), PS/SS roles only.
PT cluster: CROHN'S DISEASE, COLITIS ULCERATIVE, INFLAMMATORY BOWEL DISEASE,
COLITIS. Full numbers in `results/faers_ror.json`, forest plot in `figures/`.

- 2,498,773 unique cases after dedupe; 28,159 IBD/colitis reports overall.
- IL-17 class: secukinumab ROR 13.9 (11.8-16.3), ixekizumab 4.4 (2.5-7.7),
  bimekizumab 2.7 (2.1-3.5), brodalumab 2.4 (1.0-5.7, ns).
- IL-13/IL-4 class: dupilumab 0.29 (0.16-0.51) - no signal; tralokinumab
  underpowered (n=15).
- Class vs IL-23 comparator guselkumab: IL-17 ROR 11.9 (3.8-37.2);
  IL-13 0.55 (0.15-1.95, ns).

Interpretation: strong, selective IBD/colitis reporting signal for IL-17
inhibitors (driven by secukinumab), absent for IL-13 and IL-23 classes -
mechanistically consistent (IL-17 blockade disrupts gut barrier immunity).
Disproportionality is reporting association, not incidence; confounding by
indication (psoriasis cohorts) and notoriety bias apply. This satisfies the
idea-2 "can run on public data alone" claim with real data.
