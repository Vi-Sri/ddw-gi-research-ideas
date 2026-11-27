"""Idea 2: how many reports does FAERS need before an IBD signal is detectable?

For a target drug with true reporting odds ratio (ROR) vs comparators, simulate
report counts and estimate how often the lower 95% CI of the ROR exceeds 1.
Synthetic. Illustrates the small-count problem for newer agents such as bimekizumab.
"""
import math
import numpy as np

def ror_lower(a, b, c, d):
    if min(a, b, c, d) == 0:
        a, b, c, d = a + .5, b + .5, c + .5, d + .5
    ror = (a * d) / (b * c)
    se = math.sqrt(1/a + 1/b + 1/c + 1/d)
    return ror, math.exp(math.log(ror) - 1.96 * se)

def detect_rate(n_target, true_ror, base_rate=0.004, n_comp=60000, n=1500, seed=0):
    rng = np.random.default_rng(seed)
    odds = base_rate / (1 - base_rate) * true_ror
    p_t = odds / (1 + odds)
    hits = 0
    for _ in range(n):
        a = rng.binomial(n_target, p_t); b = n_target - a
        c = rng.binomial(n_comp, base_rate); d = n_comp - c
        hits += a > 0 and ror_lower(a, b, c, d)[1] > 1
    return hits / n

if __name__ == "__main__":
    print("target reports   ROR=1.5   ROR=2   ROR=3   ROR=5")
    for n_t in (500, 1000, 3000, 10000, 30000):
        print(f"{n_t:>14}  " + "  ".join(f"{detect_rate(n_t, r):6.2f}" for r in (1.5, 2, 3, 5)))
