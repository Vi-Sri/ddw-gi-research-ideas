"""Idea 15: synthetic lag-response of cirrhosis deaths to heat, recovered by distributed lags.

Generates monthly temperature and death counts with a known lagged heat effect, then
fits a Poisson regression with lags 0-3 (numpy IRLS, no statsmodels). Checks that the
cumulative rate ratio is recovered. Template for the real CDC WONDER x NOAA analysis
(see code/stats/dlnm_heat_template.R for the full DLNM version).
"""
import numpy as np

def make(n_months=240, seed=0):
    rng = np.random.default_rng(seed)
    m = np.arange(n_months)
    temp = 12 + 12 * np.sin(2 * np.pi * (m - 3) / 12) + rng.normal(0, 1.5, n_months)
    heat = np.clip(temp - 22, 0, None)             # degrees above 22 C
    true = np.array([0.020, 0.012, 0.006, 0.002])  # log RR per degree at lag 0..3
    eta = np.log(400) + 0.1 * np.cos(2 * np.pi * m / 12)
    for k, b in enumerate(true):
        eta += b * np.roll(heat, k)
    y = rng.poisson(np.exp(eta))
    return m, heat, y, true

def poisson_irls(X, y, it=50):
    b = np.zeros(X.shape[1]); b[0] = np.log(y.mean())
    for _ in range(it):
        mu = np.exp(X @ b)
        W = mu
        z = X @ b + (y - mu) / mu
        b = np.linalg.solve(X.T @ (W[:, None] * X), X.T @ (W * z))
    return b

if __name__ == "__main__":
    m, heat, y, true = make()
    X = np.column_stack([np.ones_like(m, float), np.sin(2*np.pi*m/12), np.cos(2*np.pi*m/12)] +
                        [np.roll(heat, k) for k in range(4)])
    b = poisson_irls(X, y)
    est = b[3:]
    print("lag  true   estimated (log RR per degree above 22 C)")
    for k in range(4): print(f"{k:>3}  {true[k]:.3f}  {est[k]:.3f}")
    print(f"cumulative RR for +5 C: true {np.exp(5*true.sum()):.3f}, estimated {np.exp(5*est.sum()):.3f}")
