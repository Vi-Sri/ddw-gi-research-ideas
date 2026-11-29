#!/usr/bin/env python3
"""ai-08: The downstream bill for CADe - surveillance colonoscopy burden.

Microsimulation: CADe raises ADR from 33.0% to 41.4% (RR 1.26, 95% CI
1.18-1.35; 12 RCTs, 11,340 patients; PMC12851087,
https://pmc.ncbi.nlm.nih.gov/articles/PMC12851087/) almost entirely through
diminutive adenomas, with NO increase in advanced-adenoma detection
(RR 1.11, CI 0.96-1.27). Under USMSTF 2020 intervals
(https://journals.lww.com/ajg/fulltext/2020/03000/recommendations_for_follow_up_after_colonoscopy.19.aspx;
summary https://www.aafp.org/afp/2021/0301/p314), more detected adenomas
mean shorter surveillance intervals. We model true adenoma burden and
per-lesion detection sensitivity, calibrate sensitivity to both ADR points,
assign USMSTF intervals, and compute annual + 10-year surveillance
colonoscopy volume for a US program of ~15M colonoscopies/yr
(SECAP survey, 15M in 2012 with 10.5M spare capacity:
https://pmc.ncbi.nlm.nih.gov/articles/PMC5559728/).
A pooled RCT analysis cited in PMC12851087 found AI raised early
surveillance assignment ~35% under US guidelines - a cross-check.

Uncertainty: Monte Carlo over parameter ranges; tornado plot of the
10-year additional-colonoscopy estimate.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent.parent
RESULTS, FIGS = HERE / "results", HERE / "figures"
RESULTS.mkdir(exist_ok=True)
FIGS.mkdir(exist_ok=True)
plt.rcParams.update({"figure.dpi": 150, "savefig.dpi": 200, "font.size": 10,
                     "axes.spines.top": False, "axes.spines.right": False})

N = 200_000


def simulate(p, rng):
    """One parameter draw. Returns per-arm mean annual surveillance per index exam."""
    # true adenoma count: zero-inflated Poisson
    has = rng.random(N) < p["prev_any_adenoma"]
    k = np.zeros(N, dtype=int)
    k[has] = 1 + rng.poisson(p["lambda_extra"], has.sum())
    out = {}
    for arm, sens in [("standard", p["sens_sc"]), ("cade", p["sens_cade"])]:
        det = np.zeros(N, dtype=int)
        for cnt in np.unique(k[k > 0]):
            idx = np.where(k == cnt)[0]
            det[idx] = rng.binomial(cnt, sens, len(idx))
        high_risk = (det > 0) & (rng.random(N) < p["p_high_risk"])
        interval = np.full(N, 10.0)                       # normal -> 10y
        interval[(det >= 1) & (det <= 2)] = p["int_1_2"]  # 1-2 small -> 7-10y
        interval[(det >= 3) & (det <= 4)] = p["int_3_4"]  # 3-4 -> 3-5y
        interval[det >= 5] = p["int_5p"]                  # 5-10 -> 3y
        interval[high_risk] = 3.0                         # high-risk -> 3y
        out[arm] = dict(adr=float((det > 0).mean()),
                        annual_per_exam=float((1 / interval).mean()),
                        pct_short_interval=float((interval <= 5).mean()))
    return out


BASE = dict(
    prev_any_adenoma=0.48,      # true prevalence of >=1 adenoma (calibrated so both ADR targets are reachable)
    lambda_extra=1.1,           # Poisson extra adenomas beyond the first
    sens_sc=0.475, sens_cade=0.70,  # per-lesion detection sensitivity (calibrated to ADR 0.33/0.414)
    p_high_risk=0.07,           # share of adenoma-positive exams with high-risk features
    int_1_2=8.5, int_3_4=4.0, int_5p=3.0,
    volume_m=15.0,              # US colonoscopies per year, millions
)
RANGES = dict(
    prev_any_adenoma=(0.40, 0.55), lambda_extra=(0.7, 1.6),
    sens_sc=(0.40, 0.55), sens_cade=(0.60, 0.78),
    p_high_risk=(0.04, 0.10),
    int_1_2=(7.0, 10.0), int_3_4=(3.0, 5.0), int_5p=(3.0, 3.0),
    volume_m=(12.0, 18.0),
)

rng = np.random.default_rng(11)

# calibrate check with base params
chk = simulate(BASE, rng)
print(f"calibration: ADR standard={chk['standard']['adr']:.3f} (target 0.33), "
      f"CADe={chk['cade']['adr']:.3f} (target 0.414)")

# Monte Carlo over ranges
DRAWS = 600
rows = []
for d in range(DRAWS):
    p = dict(BASE)
    for k2, (lo, hi) in RANGES.items():
        p[k2] = rng.uniform(lo, hi)
    if p["sens_cade"] <= p["sens_sc"]:
        continue
    r = simulate(p, rng)
    extra_annual = (r["cade"]["annual_per_exam"] - r["standard"]["annual_per_exam"]) * p["volume_m"] * 1e6
    rows.append(dict(
        draw=d, extra_annual=extra_annual, extra_10y=10 * extra_annual,
        rel_short_interval=r["cade"]["pct_short_interval"] / max(r["standard"]["pct_short_interval"], 1e-9) - 1,
        **{f"param_{k2}": p[k2] for k2 in RANGES}))
res = pd.DataFrame(rows)
res.to_csv(RESULTS / "monte_carlo_draws.csv", index=False)

med = res["extra_10y"].median()
q = res["extra_10y"].quantile([0.05, 0.25, 0.75, 0.95])
annual_med = res["extra_annual"].median()
rel_short = res["rel_short_interval"].median()
summary = dict(
    extra_10y_median=float(med), extra_10y_iqr=[float(q[0.25]), float(q[0.75])],
    extra_10y_90ci=[float(q[0.05]), float(q[0.95])],
    extra_annual_median=float(annual_med),
    extra_annual_pct_of_volume=float(100 * annual_med / 15e6),
    rel_increase_short_interval_median=float(rel_short),
    adr_check=chk,
)
json.dump(summary, open(RESULTS / "summary.json", "w"), indent=2)
print(json.dumps(summary, indent=2, default=str))

# tornado: median extra_10y when each param at low/high, others at base
tor = []
for k2, (lo, hi) in RANGES.items():
    if k2 in ("int_5p",):
        continue
    vals = []
    for v in (lo, hi):
        p = dict(BASE); p[k2] = v
        if k2 == "volume_m":
            r0 = simulate(BASE, rng)
            r = simulate(p, rng)
            extra = (r["cade"]["annual_per_exam"] - r0["cade"]["annual_per_exam"] + 0) * 0
            # volume scales linearly
            base_r = simulate(BASE, rng)
            e = (base_r["cade"]["annual_per_exam"] - base_r["standard"]["annual_per_exam"]) * v * 1e6 * 10
        else:
            r = simulate(p, rng)
            e = (r["cade"]["annual_per_exam"] - r["standard"]["annual_per_exam"]) * BASE["volume_m"] * 1e6 * 10
        vals.append(e)
    tor.append((k2, min(vals), max(vals)))
tor.sort(key=lambda t: abs(t[2] - t[1]), reverse=True)
pd.DataFrame(tor, columns=["param", "low_est", "high_est"]).to_csv(RESULTS / "tornado.csv", index=False)

fig, ax = plt.subplots(figsize=(7, 4.5))
base_r = simulate(BASE, rng)
base_extra = (base_r["cade"]["annual_per_exam"] - base_r["standard"]["annual_per_exam"]) * BASE["volume_m"] * 1e6 * 10
labels = {"prev_any_adenoma": "True adenoma prevalence", "lambda_extra": "Adenomas per positive exam",
          "sens_sc": "Detection sensitivity (standard)", "sens_cade": "Detection sensitivity (CADe)",
          "p_high_risk": "High-risk-feature share", "int_1_2": "Interval, 1-2 adenomas",
          "int_3_4": "Interval, 3-4 adenomas", "volume_m": "Annual colonoscopy volume"}
for i, (k2, lo, hi) in enumerate(tor[::-1]):
    ax.barh(i, hi - base_extra, left=base_extra, color="#b2182b", alpha=0.85, height=0.6)
    ax.barh(i, lo - base_extra, left=base_extra, color="#2166ac", alpha=0.85, height=0.6)
    ax.text(min(lo, base_extra) - 0.02e6, i, f"{lo/1e6:.1f}M", va="center", ha="right", fontsize=7)
    ax.text(max(hi, base_extra) + 0.02e6, i, f"{hi/1e6:.1f}M", va="center", fontsize=7)
ax.axvline(base_extra, color="black", lw=1)
ax.set_yticks(range(len(tor)))
ax.set_yticklabels([labels.get(k, k) for k, _, _ in tor[::-1]], fontsize=8)
ax.set_xlabel("Additional surveillance colonoscopies over 10 years")
ax.set_title("Tornado: drivers of the CADe surveillance bill (base case shown by line)")
fig.tight_layout(); fig.savefig(FIGS / "fig1_tornado.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(res["extra_10y"] / 1e6, bins=40, color="#4393c3")
ax.axvline(med / 1e6, color="#b2182b", lw=1.5, label=f"median {med/1e6:.2f}M")
ax.set_xlabel("Additional surveillance colonoscopies over 10 years (millions)")
ax.set_ylabel("Parameter draws (n)")
ax.set_title("CADe downstream surveillance burden, 10-year horizon")
ax.legend()
fig.tight_layout(); fig.savefig(FIGS / "fig2_distribution.png"); plt.close(fig)
print(f"base-case extra 10y: {base_extra/1e6:.2f}M")
