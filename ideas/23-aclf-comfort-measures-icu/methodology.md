# Methodology: ACLF at 72 h in ICU: transition to comfort measures before death

![Methodology diagram](../../docs/figures/methods/idea23_method.png)

## Design
Cohort: ICU patients alive at 72 h on ventilation, vasopressors or dialysis, no earlier comfort-measures-only entry, regardless of transplant eligibility. Primary result among ICU deaths: percent with a documented comfort-measures-only transition, median hours from that entry to death, percent first documented in the final 24 h. DNR/DNI is a separate status.

## Analysis plan
Descriptive primary analysis. First feasibility check: count patients with enough data to establish ACLF, ICU deaths, and timestamped comfort-measures entries. CLIF-C ACLF >70 only as a secondary analysis if day-3 West Haven grade can be rebuilt (sedation makes GCS unreliable).

## Pitfalls
Code-status timestamp is charting time, not decision time; ACLF reconstruction from MIMIC variables is imperfect; single center.

## First steps
1. Run the feasibility counts
2. Locate code-status item IDs in d_items
3. Primary descriptive analysis
4. Secondary CLIF-C analysis if grade is reconstructable
