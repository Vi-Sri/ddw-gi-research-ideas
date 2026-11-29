# Idea 13 - deskilling vs CADe model run, 28 Nov 2026

Question: does AI-related deskilling cancel out what CADe adds? Modeled per
100,000 US screening colonoscopies over 10 years: interval cancers, CRC
deaths, extra surveillance colonoscopies.

**Model.** Net ADR = base 25% + f x CADe gain (+6pp) - delta x base ADR x (1-f),
f = fraction of colonoscopies with CADe, delta = relative ADR loss on non-AI
exams by AI-exposed endoscopists (deskilling). Interval CRC = 500/100k at base
ADR x 0.97^(net ADR - 25). Deaths = 45% of interval CRCs. Extra surveillance =
1,000 colonoscopies per +1pp ADR. Code: code/deskilling_model.py; full grid in
results/model.json.

**Headline results.**
- At 30% CADe adoption, the break-even deskilling magnitude is only 10.3%
  relative ADR loss; the published deskilling estimate (~21% relative: ~6pp off
  a 28.4% baseline) is roughly double that. At the published deskilling
  magnitude and 30% adoption, net ADR FALLS 25.0% to 22.9%, raising modeled
  interval CRCs from 500 to ~545/100k (about +9 CRCs and +4 deaths per 100k,
  before counting any surveillance benefit).
- Break-even adoption (at 21% deskilling): CADe only nets out positive above
  ~47% adoption.
- PSA over wide priors (f 10-60%, deskilling 0-30%, CADe gain 3-9pp, base ADR
  20-30%): probability that CADe yields ANY net ADR gain = 47.3%.
- Surveillance cost direction flips with sign: deskilling-dominant scenarios
  avoid surveillance colonoscopies but pay in interval cancers; CADe-dominant
  scenarios prevent cancers and add ~6,000 surveillance colonoscopies per
  100k per +6pp ADR.

**Interpretation.** Whether CADe nets out positive nationally is not a
question about CADe's trial efficacy; it is a race between adoption share and
deskilling severity, and at current published deskilling magnitudes the race
is lost below ~50% adoption. This makes the case for measuring and
mitigating deskilling (periodic non-AI audit lists, skills maintenance) as a
national-quality question, not an ergonomics footnote. All parameters are
literature-anchored estimates with ranges in the code header; the model is
deliberately transparent rather than CISNET-calibrated, and every number is
in results/model.json for reruns with updated effect sizes.

Figure: figures/threshold.png (interval-CRC curves + break-even threshold).
