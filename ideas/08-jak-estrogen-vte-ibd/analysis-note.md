# Idea 08 - FAERS run (2023Q4-2025Q2), 28 Nov 2026

Original question: does JAK-inhibitor treatment combined with estrogen therapy
raise VTE risk in women with IBD? FAERS cannot link co-medications reliably at
scale in this extract, so we ran the answerable core: JAK-inhibitor x VTE
disproportionality overall and within cases whose recorded indication is IBD
(Crohn's disease / ulcerative colitis / inflammatory bowel disease).

**Data.** FAERS ASCII 2023Q4-2025Q2 (7 quarters), 2,498,773 unique cases
(global dedupe, latest caseversion, suspect roles PS/SS only). Outcome PTs:
pulmonary embolism, deep vein thrombosis, venous thromboembolism,
thrombophlebitis, venous thrombosis (13,049 cases). IBD-indication subset:
81,086 cases via the INDI file.

**Results.**

| Exposure | All cases ROR (95% CI) | IBD-indication ROR (95% CI) |
|---|---|---|
| Tofacitinib | 6.11 (5.67-6.60), n=725 | **9.06 (7.65-10.72), n=177** |
| Upadacitinib | 2.39 (2.14-2.66), n=331 | 1.67 (1.38-2.03), n=121 |
| Baricitinib | 4.71 (3.57-6.23), n=51 | n=0 (2 exposed) |
| Filgotinib | 1.60 (0.22-11.46), n=1 | n=0 (43 exposed) |
| Any JAK | 4.23 (3.97-4.50), n=1,086 | 3.64 (3.16-4.19), n=283 |

**Interpretation.** The class-level VTE signal is confirmed and strong, and it
is largest for tofacitinib within IBD-indication reports (ROR 9.1) - the exact
population of the original question. Upadacitinib shows a materially smaller
signal (1.7 in IBD). This is reporting association, not incidence: notoriety
bias after the ORAL Surveillance warning and channeling (sicker, steroid-exposed
patients get JAKs) both inflate RORs, and tofacitinib's larger IBD signal
partly reflects longer market presence in UC. The estrogen-interaction arm
needs a source with reliable co-medication capture (claims), flagged as the
follow-up design. For the DDW abstract, the headline is the IBD-stratified
gradient across JAK agents.

Data: `results/faers_ror.json`; figure `figures/ror_forest.png`; pipeline
shared with idea 06 (`code/faers_pipeline.py` plus the extraction commands in
this directory's history).
