"""Idea 10 (early rifaximin) and idea 4: why the naive comparison is biased.

Simulates a cohort where treatment has NO effect on death. Patients who start
rifaximin must survive until the start time, so the "treated" group gets free
survival. A landmark / time-varying analysis removes this.
Synthetic, numpy only. Run: python sim_immortal_time.py
"""
import numpy as np

def simulate(n=20000, seed=0):
    rng = np.random.default_rng(seed)
    death_t = rng.exponential(365, n)                 # days from first HE episode, no treatment effect
    start_t = rng.exponential(60, n)                  # would-be rifaximin start
    treated_ever = rng.random(n) < 0.5
    treated = treated_ever & (start_t < death_t)      # must be alive at start to count as treated
    return death_t, start_t, treated

def mortality_180(death_t, mask):
    return (death_t[mask] < 180).mean()

def run():
    d, s, tr = simulate()
    naive = mortality_180(d, tr) - mortality_180(d, ~tr)
    # landmark at 90 days: only patients alive at 90 d, classify by exposure up to 90 d
    alive = d > 90
    exposed = alive & tr & (s < 90)
    unexposed = alive & ~exposed
    lm = (d[exposed] < 270).mean() - (d[unexposed] < 270).mean()
    print(f"True effect: 0.000")
    print(f"Naive 180-day mortality difference (treated - untreated): {naive:+.3f}")
    print(f"Landmark (90 d) 180-day-after-landmark difference:        {lm:+.3f}")
    return naive, lm

if __name__ == "__main__":
    run()
