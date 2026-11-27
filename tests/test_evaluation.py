import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code", "evaluation"))
import numpy as np
import eval_metrics, sim_immortal_time, sim_its_power, sim_heat_lag, cade_deskilling_microsim

def test_kappa_perfect_and_chance():
    m = eval_metrics.confusion(["a", "b"] * 10, ["a", "b"] * 10, ["a", "b"])
    assert eval_metrics.kappa(m) == 1.0
    m2 = np.array([[5, 5], [5, 5]])
    assert abs(eval_metrics.kappa(m2)) < 1e-9

def test_immortal_time_bias_removed_by_landmark():
    naive, lm = sim_immortal_time.run()
    assert naive < -0.05 and abs(lm) < 0.03

def test_its_power_grows_with_followup():
    assert sim_its_power.power(36, 18, -10, n=400) > sim_its_power.power(36, 3, -10, n=400)

def test_heat_lag_recovered():
    m, heat, y, true = sim_heat_lag.make()
    X = np.column_stack([np.ones_like(m, float), np.sin(2*np.pi*m/12), np.cos(2*np.pi*m/12)] +
                        [np.roll(heat, k) for k in range(4)])
    est = sim_heat_lag.poisson_irls(X, y)[3:]
    assert abs(est.sum() - true.sum()) < 0.015

def test_deskilling_monotone():
    assert cade_deskilling_microsim.scenario(0.5, 0.15, 0.2) < cade_deskilling_microsim.scenario(0.5, 0.15, 0.0)
