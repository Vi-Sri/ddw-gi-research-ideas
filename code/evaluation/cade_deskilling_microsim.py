"""Idea 13: scenario model for AI deskilling vs CADe benefit (skeleton).

Cohort of screening colonoscopies per year. Detection of adenomas depends on
the share done with CADe and on a post-exposure deskilling loss when CADe is
unavailable. ALL PARAMETERS BELOW ARE PLACEHOLDERS for illustration. Replace them
with effect sizes extracted from the empirical studies in papers/README.md
(Pedersen 2026, Dominitz 2026) and a validated adenoma-to-cancer model (e.g. CISNET).
Outputs: relative change in missed adenomas per 100,000 colonoscopies by scenario.
"""
import itertools
import numpy as np

def scenario(cade_share, cade_gain, deskill_loss, adr_base=0.30, n=100_000):
    """cade_gain: relative ADR gain with CADe. deskill_loss: relative ADR loss
    for non-CADe colonoscopies by endoscopists routinely using CADe."""
    adr_cade = adr_base * (1 + cade_gain)
    adr_unaided = adr_base * (1 - deskill_loss)
    adr_mix = cade_share * adr_cade + (1 - cade_share) * adr_unaided
    return n * (adr_mix - adr_base)  # extra patients with an adenoma found vs baseline

def grid(shares=(0.25, 0.5, 0.75, 1.0), gains=(0.10, 0.20), losses=(0.0, 0.05, 0.10, 0.20)):
    return {(s, g, l): scenario(s, g, l) for s, g, l in itertools.product(shares, gains, losses)}

if __name__ == "__main__":
    res = grid()
    print("share  gain  loss  extra adenoma-positive per 100k (placeholder inputs)")
    for (s, g, l), v in res.items():
        print(f"{s:5.2f} {g:5.2f} {l:5.2f}  {v:9.0f}")
