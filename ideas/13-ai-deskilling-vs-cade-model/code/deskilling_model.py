"""Idea 13: CADe benefit vs AI deskilling - scenario grid + threshold analysis.

Per 100,000 screening colonoscopies, 10-year horizon.
Parameters (literature anchors; verify exact values before publication):
  base ADR 25% (US screening average)
  CADe absolute ADR gain +6pp (CADe RCT meta-analyses, plausible range 3-9pp)
  deskilling = relative ADR loss on non-AI exams by AI-exposed endoscopists;
    published magnitude ~6pp absolute on ~28% baseline = ~21% relative (grid 0-30%)
  interval CRC per 100k screened at base ADR = 500; RR per +1pp ADR = 0.97
    (Corley et al., NEJM 2014 ADR-interval cancer slope)
  CRC deaths = 45% of interval CRCs; extra surveillance colonoscopies = 1000
    per +1pp ADR per 100k screened.
PSA: uniform priors on adoption f in [0.1,0.6], deskilling [0,30%],
CADe gain [3,9]pp, base ADR [20,30]%.
"""
