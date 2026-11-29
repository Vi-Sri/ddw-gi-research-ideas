# ai-08 — The downstream bill for CADe: surveillance colonoscopy burden

**Status: model complete (calibrated to both ADR targets).**

## Draft abstract (DDW)

**Title:** The downstream bill for CADe: 1.1 million additional surveillance colonoscopies per decade in the US from detecting adenomas that do not change cancer risk

**Background:** Computer-aided detection (CADe) is marketed on adenoma detection rate (ADR) gains, but meta-analyses show the gain is confined to diminutive adenomas: ADR rises from 33.0% to 41.4% (RR 1.26) while advanced adenoma detection is unchanged (RR 1.11, 95% CI 0.96-1.27). Every extra detected adenoma can shorten a patient's USMSTF surveillance interval. The system-level cost of that shift is unquantified.

**Methods:** We built a microsimulation of 200,000 screening-age patients per arm: true adenoma burden (zero-inflated Poisson), per-lesion detection sensitivity calibrated to reproduce both ADR points (33.0% standard, 41.4% CADe), and USMSTF 2020 surveillance intervals (1-2 small adenomas: 7-10y; 3-4: 3-5y; 5-10 or high-risk: 3y). Annual surveillance load = colonoscopy volume x mean(1/interval); US volume 15M/yr (SECAP). Uncertainty over 600 parameter draws; tornado analysis of drivers.

**Results:** Universal CADe generates a median 112,900 additional surveillance colonoscopies per year in the US - 1.13 million over a decade (IQR 0.83-1.39M) - roughly 0.75% of annual national volume. Short-interval (<= 5y) surveillance assignment rises from 5.0% to 9.3% of exams. A published pooled RCT analysis independently estimated a ~35% relative increase in early surveillance under US guidelines, consistent in direction. The added exams are concentrated in low-yield, diminutive-adenoma follow-up; advanced adenoma detection, the outcome linked to cancer prevention, does not improve.

**Conclusions:** CADe's celebrated ADR gain carries a hidden recurrent cost: over a million extra US surveillance colonoscopies per decade, against flat advanced-adenoma detection. CADe adoption decisions and quality metrics should price the surveillance bill, and surveillance guidelines may need a diminutive-adenoma carve-out in the CADe era.

## Reproduce

`python code/simulate_cade.py` (no data download; parameters in code with source URLs).
