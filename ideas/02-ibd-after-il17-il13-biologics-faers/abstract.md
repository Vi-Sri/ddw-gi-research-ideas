# Idea 02 — draft abstract (DDW)

**Title:** New-onset inflammatory bowel disease after IL-17 blockade: a pharmacovigilance analysis of 2.5 million FDA adverse event reports places the risk with IL-17A inhibition, not IL-13 or IL-23

**Background:** Case reports link IL-17A inhibitors to new-onset inflammatory bowel disease (IBD), and IL-17 blockade is known to disrupt gut barrier immunity. Whether newer biologic classes used in overlapping dermatologic and rheumatologic populations, including IL-13/IL-4 blockers and dual IL-17A/F inhibitors such as bimekizumab, carry comparable reporting risk is unknown. No disproportionality analysis across these classes has been published.

**Aims:** Compare reporting of new-onset IBD and colitis across IL-17, IL-13/IL-4 and IL-23 biologic classes in the FDA Adverse Event Reporting System (FAERS).

**Methods:** We analyzed all FAERS quarterly ASCII files from 2023Q4 through 2025Q2, deduplicating 2,498,773 cases globally by latest case version and restricting to primary and secondary suspect drugs. The outcome cluster combined the MedDRA preferred terms Crohn's disease, ulcerative colitis, inflammatory bowel disease and colitis. Exposure classes were IL-17 inhibitors (secukinumab, ixekizumab, bimekizumab, brodalumab), IL-13/IL-4 inhibitors (dupilumab, tralokinumab) and the IL-23 inhibitor guselkumab as an active comparator. We computed reporting odds ratios (ROR) with 95% confidence intervals for each drug and class against all other reports, and class-versus-guselkumab RORs.

**Results:** IBD/colitis was reported in 28,159 cases (1.1% of all reports). The IL-17 class showed a strong, selective signal: secukinumab ROR 13.9 (95% CI 11.8-16.3), ixekizumab 4.4 (2.5-7.7) and bimekizumab 2.7 (2.1-3.5); brodalumab was underpowered (2.4, 1.0-5.7). No signal existed for IL-13/IL-4 blockade: dupilumab ROR 0.29 (0.16-0.51). Against guselkumab, the IL-17 class ROR was 11.9 (3.8-37.2), while IL-13/IL-4 was null (0.55, 0.15-1.95).

**Conclusions:** Reports of new-onset IBD concentrate on IL-17A pathway inhibition and are absent for IL-13/IL-4 and IL-23 classes, a mechanistically coherent pattern that argues against a class-wide biologic effect. Bimekizumab, a dual IL-17A/F inhibitor, carries a smaller but significant signal. Disproportionality reflects reporting association rather than incidence, and confounding by indication and notoriety bias apply; even so, the eleven-fold elevation over an IL-23 comparator supports specific caution and prospective monitoring when IL-17 inhibitors are used in patients with GI risk factors.

## Reproduce

```
python code/faers/run_real_faers.py    # downloads FAERS 2023Q4-2025Q2, dedupes, computes RORs
```

Full numbers in `results/faers_ror.json`, forest plot in `figures/ror_forest.png`, methods in `methodology.md` and `analysis-note.md`. Source data: openFDA FAERS quarterly ASCII releases.
