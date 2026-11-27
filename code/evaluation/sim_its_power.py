"""Idea 19: power of an interrupted time series on monthly Part B IV iron claims.

Simulates a baseline trend, a level change after a publication date, and noise.
Fits segmented OLS and counts how often the level change is detected (p<0.05,
normal approximation). Illustrates why a short post window limits power.
Synthetic parameters; replace with real baseline counts from the CMS file.
"""
import numpy as np

def one(pre, post, shift, rng, base=100.0, trend=0.3, sd=8.0):
    t = np.arange(pre + post)
    d = (t >= pre).astype(float)
    y = base + trend * t + shift * d + rng.normal(0, sd, len(t))
    X = np.column_stack([np.ones_like(t, float), t, d, d * (t - pre)])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ beta
    s2 = r @ r / (len(y) - 4)
    cov = s2 * np.linalg.inv(X.T @ X)
    z = beta[2] / np.sqrt(cov[2, 2])
    return abs(z) > 1.96

def power(pre, post, shift, n=2000, seed=0):
    rng = np.random.default_rng(seed)
    return np.mean([one(pre, post, shift, rng) for _ in range(n)])

if __name__ == "__main__":
    print("post-months  shift=-5  shift=-10  shift=-15")
    for post in (3, 6, 9, 12, 18):
        print(f"{post:>10}  " + "  ".join(f"{power(36, post, s):8.2f}" for s in (-5, -10, -15)))
