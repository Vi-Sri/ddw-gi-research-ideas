#!/usr/bin/env python3
"""ai-02: risky alcohol use and the recognition gap in liver disease,
NHANES Aug 2021 - Aug 2023 (ALQ_L, LUX_L, DEMO_L, MCQ_L).

Cohort: adults 18+ with complete, reliable vibration-controlled transient
elastography (exam complete, >= 10 valid measurements, IQR/median < 30%).
- elevated liver stiffness (LSM): >= 8.0 kPa (significant-fibrosis risk),
  >= 10.0 kPa (advanced-fibrosis risk)
- steatosis: CAP >= 274 dB/m
- risky drinking: >= 4/5 drinks (F/M) at least weekly in the past year
  (ALQ142 codes 1-5) OR average >= 3 drinks per drinking day (ALQ130 >= 3)
- recognition gap: never told by a provider they have a liver condition
  (MCQ160L != 1) despite LSM >= 8 + risky drinking

Proportions weighted by WTMEC2YR (MEC exam weight); CIs by row-level
bootstrap (500 resamples) - not full Taylor-series survey design, so CIs
are approximate. Download files from
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/ first.
"""
import numpy as np
import pandas as pd
import pyreadstat
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
RESULTS, FIGS = HERE / "results", HERE / "figures"
RESULTS.mkdir(exist_ok=True)
FIGS.mkdir(exist_ok=True)
DATA = Path("/tmp/data")

demo = pd.read_sas(DATA / "DEMO_L.xpt", format="xport", encoding="latin1")
mcq = pd.read_sas(DATA / "MCQ_L.xpt", format="xport", encoding="latin1")
alq, _ = pyreadstat.read_xport(str(DATA / "ALQ_L.xpt"))
lux, _ = pyreadstat.read_xport(str(DATA / "LUX_L.xpt"))

df = (demo[["SEQN", "RIDAGEYR", "RIAGENDR", "RIDRETH3", "WTMEC2YR"]]
      .merge(lux[["SEQN", "LUAXSTAT", "LUANMVGP", "LUXSIQRM", "LUXSMED", "LUXCAPM"]], on="SEQN")
      .merge(alq[["SEQN", "ALQ130", "ALQ142", "ALQ151"]], on="SEQN", how="left")
      .merge(mcq[["SEQN", "MCQ160L"]], on="SEQN", how="left"))

rel = df[(df.RIDAGEYR >= 18) & (df.LUAXSTAT == 1) &
         (df.LUANMVGP >= 10) & (df.LUXSIQRM < 30) & df.LUXSMED.notna()].copy()
rel["lsm_band"] = pd.cut(rel.LUXSMED, [0, 8, 10, np.inf], labels=["<8 kPa", "8-10 kPa", ">=10 kPa"], right=False)
rel["steatosis"] = rel.LUXCAPM >= 274
binge_weekly = rel.ALQ142.isin([1, 2, 3, 4, 5])
heavy_avg = rel.ALQ130.replace(999, np.nan).replace(777, np.nan) >= 3
rel["risky"] = (binge_weekly | heavy_avg).fillna(False)
rel["told_liver"] = rel.MCQ160L.eq(1)
rel.loc[rel.MCQ160L.isna(), "told_liver"] = np.nan

rng = np.random.default_rng(7)

def wprop(sub, col, boots=500):
    sub = sub[sub[col].notna()]
    if len(sub) < 10:
        return (np.nan, np.nan, np.nan, len(sub))
    w, x = sub.WTMEC2YR.values, sub[col].astype(float).values
    p = np.average(x, weights=w)
    bs = []
    n = len(sub)
    for _ in range(boots):
        i = rng.integers(0, n, n)
        if w[i].sum() > 0:
            bs.append(np.average(x[i], weights=w[i]))
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return (100 * p, 100 * lo, 100 * hi, len(sub))

rows = []
for band in ["<8 kPa", "8-10 kPa", ">=10 kPa"]:
    sub = rel[rel.lsm_band == band]
    p = wprop(sub, "risky")
    rows.append({"lsm_band": band, "outcome": "risky_drinking_pct", "pct": p[0], "lo": p[1], "hi": p[2], "n_unweighted": p[3]})
    risky_sub = sub[sub.risky]
    q = wprop(risky_sub, "told_liver")
    rows.append({"lsm_band": band, "outcome": "told_liver_condition_pct_among_risky", "pct": q[0], "lo": q[1], "hi": q[2], "n_unweighted": q[3]})
res = pd.DataFrame(rows)
res.round(1).to_csv(RESULTS / "by_lsm_band.csv", index=False)

elev = rel[rel.LUXSMED >= 8]
elev_risky = elev[elev.risky]
summ = {
    "n_cohort_reliable_elastography": len(rel),
    "n_lsm_ge8": len(elev), "n_lsm_ge10": int((rel.LUXSMED >= 10).sum()),
    "pct_lsm_ge8_weighted": wprop(rel.assign(e=rel.LUXSMED >= 8), "e")[:3],
    "pct_risky_lsm_ge8": wprop(elev, "risky")[:3],
    "pct_risky_lsm_lt8": wprop(rel[rel.LUXSMED < 8], "risky")[:3],
    "pct_told_liver_among_lsm_ge8_risky": wprop(elev_risky, "told_liver")[:3],
    "pct_steatosis_weighted": wprop(rel, "steatosis")[:3],
    "pct_steatosis_and_risky_lsm_ge8": wprop(elev, "risky")[:3],
}
import json
(RESULTS / "summary.json").write_text(json.dumps(summ, indent=2, default=lambda o: [float(v) for v in o] if isinstance(o, tuple) else o))

# Fig 1: risky drinking by LSM band
r = res[res.outcome == "risky_drinking_pct"]
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(r["lsm_band"].astype(str), r["pct"], yerr=[r["pct"] - r["lo"], r["hi"] - r["pct"]],
       color=["#92c5de", "#f4a582", "#b2182b"], capsize=4)
for i, row in enumerate(r.itertuples()):
    ax.text(i, row.pct + 1.5, f"{row.pct:.1f}%\n(n={row.n_unweighted})", ha="center", fontsize=8)
ax.set_ylabel("Risky alcohol use (%)")
ax.set_title("Risky drinking by liver stiffness band (NHANES 2021-23, weighted)")
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(); fig.savefig(FIGS / "fig1_risky_by_lsm.png"); plt.close(fig)

# Fig 2: told liver condition among risky drinkers
r2 = res[res.outcome == "told_liver_condition_pct_among_risky"]
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(r2["lsm_band"].astype(str), r2["pct"], yerr=[r2["pct"] - r2["lo"], r2["hi"] - r2["pct"]],
       color="#4393c3", capsize=4)
for i, row in enumerate(r2.itertuples()):
    ax.text(i, row.pct + 1.5, f"{row.pct:.1f}%\n(n={row.n_unweighted})", ha="center", fontsize=8)
ax.set_ylabel("Ever told they have a liver condition (%)")
ax.set_title("The recognition gap: provider-told liver disease among risky drinkers")
ax.set_ylim(0, 100)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(); fig.savefig(FIGS / "fig2_recognition_gap.png"); plt.close(fig)

print(res.round(1).to_string(index=False))
print(json.dumps(summ, indent=2, default=str))
