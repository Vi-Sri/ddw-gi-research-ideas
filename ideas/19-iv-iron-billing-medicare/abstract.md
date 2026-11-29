# Idea 19 — draft abstract (DDW)

**Title:** The FIRM trial changed IV iron prescribing, but not where gastroenterologists bill it: a decade of Medicare Part B claims shows the ferric carboxymaltose switch happened outside GI

**Background:** The FIRM trial (ECCO 2021; Gut 2023;72:644) found hypophosphatemia in 51% of IBD patients given ferric carboxymaltose (FCM) versus 8% given ferric derisomaltose (FDI), and the FDA added a boxed warning to Injectafer in September 2026. Whether US practice shifted formulations after FIRM, and who administers IV iron to IBD patients, is unknown.

**Aims:** (1) Measure the formulation mix of IV iron billed to Medicare Part B before and after FIRM. (2) Compare gastroenterology with other specialties. (3) Quantify how much IV iron GI practices bill directly.

**Methods:** We extracted every IV-iron claim line (J1439 FCM, J1437 FDI, Q0138 ferumoxytol, J1756 iron sucrose, J1750 iron dextran, J2916 ferric gluconate) from the CMS Part B Physician & Other Practitioners "by Provider and Service" files for 2015-2024 (2016 pending), converted service units to elemental-iron grams, and computed FCM share of grams by year for GI versus all other specialties, testing a 2022 breakpoint (first full year after the FIRM presentation) with a difference-in-differences in percentage points.

**Results:** IV iron billed under Part B totals roughly $104M and 122 kg of elemental iron per year (2024), dominated by hematology-oncology billers. GI practices bill a small and shrinking slice: $0.6M, 763 g and 26 billing entities in 2024, down from $1.1M and 1,440 g in 2018. Before FIRM, GI billers used FCM for 94.0% of grams versus 46.3% for other specialties. After FIRM, FCM share fell 10.6 points among other specialties (46.3% to 35.7%) but only 4.3 points among GI billers (94.0% to 89.7%; DiD +6.3 points). The contrast is sharpest between the two FIRM comparators: among FCM plus FDI grams, other specialties moved from 96% FCM in 2021 to 50% in 2024, while GI-billed use stayed at 98% FCM.

**Conclusions:** A substantial formulation switch away from ferric carboxymaltose followed the FIRM trial, but it occurred among hematology, oncology and infusion providers, not in GI billing, because gastroenterologists have largely ceded IV iron administration. Safety messaging aimed at GI prescribers may miss the clinicians who actually give the drug. Where GI practices do still bill IV iron, it remains almost entirely the formulation FIRM linked to hypophosphatemia, a target for guideline implementation.

## Reproduce

```
python code/analyze_iv_iron.py   # reads extracted per-year IV-iron CSVs; results/, figures/
```

Extraction procedure and per-year sources in `analysis-note.md`; source files are the CMS Part B Provider and Service releases (data.cms.gov, R25/R26). 2016 file pending (rate-limited download); 2015 release is smaller in coverage and flagged in the note.
