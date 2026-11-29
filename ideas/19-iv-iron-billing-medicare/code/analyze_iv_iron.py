#!/usr/bin/env python3
"""Idea 19: did GI clinicians switch IV iron formulations after the FIRM trial?

FIRM (ECCO abstract May 2021, doi:10.1093/ecco-jcc/jjab073.128; full paper
Gut 2023;72:644): hypophosphatemia 51% with ferric carboxymaltose (FCM,
J1439) vs 8% with ferric derisomaltose (FDI, J1437) in IBD. Interrupted
time series of Medicare Part B IV-iron billing, GI vs other specialties,
2016-2024, pulled per-year from the CMS data API (dataset UUIDs from
data.cms.gov/data.json). Breakpoint 2022 (first full year after the ECCO
presentation), sensitivity 2023 (Gut publication). FDA boxed warning
Sept 2026 is outside the data window.

Grams of iron: J1439 x1mg, J1437 x10mg, J1756 x1mg, J1750 x50mg,
J2916 x12.5mg, Q0138 x1mg (per service unit). Spending = Tot_Srvcs x
Avg_Mdcr_Pymt_Amt.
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
MG = {"J1439": 1, "J1437": 10, "J1756": 1, "J1750": 50, "J2916": 12.5, "Q0138": 1}
NAME = {"J1439": "Ferric carboxymaltose", "J1437": "Ferric derisomaltose",
        "J1756": "Iron sucrose", "J1750": "Iron dextran",
        "J2916": "Ferric gluconate", "Q0138": "Ferumoxytol"}

frames = []
import glob
for path in sorted(glob.glob("/tmp/data/cms_full/iviron_full_*.csv")):
    y = int(path.split("_")[-1].split(".")[0])
    f = pd.read_csv(path)
    f["year"] = y
    frames.append(f)
f24 = pd.read_csv("/downloads/cms_partb_2024_iv_iron_products.csv")
f24["year"] = 2024
frames.append(f24)
df = pd.concat(frames, ignore_index=True)
df["mg"] = df["HCPCS_Cd"].map(MG)
df["grams"] = df["Tot_Srvcs"] * df["mg"] / 1000
df["payment"] = df["Tot_Srvcs"] * df["Avg_Mdcr_Pymt_Amt"]
df["is_gi"] = df["Rndrng_Prvdr_Type"].eq("Gastroenterology")

piv = df.groupby(["year", "is_gi", "HCPCS_Cd"]).agg(
    grams=("grams", "sum"), payment=("payment", "sum"),
    benes=("Tot_Benes", "sum"), providers=("Rndrng_NPI", "nunique")).reset_index()
piv.to_csv(RESULTS / "by_year_specialty_product.csv", index=False)

def shares(sub):
    g = sub.groupby("HCPCS_Cd")["grams"].sum()
    total = g.sum()
    fcm = g.get("J1439", 0)
    fdi = g.get("J1437", 0)
    return pd.Series({"total_grams": total, "fcm_share": fcm / total if total else np.nan,
                      "fcm_vs_fdi": fcm / (fcm + fdi) if (fcm + fdi) else np.nan,
                      "payment_musd": sub["payment"].sum() / 1e6})

gi = piv[piv.is_gi].groupby("year").apply(shares, include_groups=False)
oth = piv[~piv.is_gi].groupby("year").apply(shares, include_groups=False)
cmp = pd.DataFrame({"gi_fcm_share": gi["fcm_share"], "other_fcm_share": oth["fcm_share"],
                    "gi_fcm_vs_fdi": gi["fcm_vs_fdi"], "other_fcm_vs_fdi": oth["fcm_vs_fdi"],
                    "gi_payment_musd": gi["payment_musd"], "other_payment_musd": oth["payment_musd"],
                    "gi_total_grams": gi["total_grams"], "other_total_grams": oth["total_grams"]})
cmp.round(3).to_csv(RESULTS / "fcm_share_by_year.csv")

pre = cmp.loc[2016:2021, "gi_fcm_share"].mean()
post = cmp.loc[2022:2024, "gi_fcm_share"].mean()
pre_o = cmp.loc[2016:2021, "other_fcm_share"].mean()
post_o = cmp.loc[2022:2024, "other_fcm_share"].mean()
summary = dict(
    years=",".join(str(y) for y in sorted(df["year"].unique())), breakpoint=2022,
    gi_fcm_share_pre=round(pre, 3), gi_fcm_share_post=round(post, 3),
    gi_change_pp=round(100 * (post - pre), 1),
    other_fcm_share_pre=round(pre_o, 3), other_fcm_share_post=round(post_o, 3),
    other_change_pp=round(100 * (post_o - pre_o), 1),
    did_pp=round(100 * ((post - pre) - (post_o - pre_o)), 1),
    gi_fcm_vs_fdi_2024=round(cmp.loc[2024, "gi_fcm_vs_fdi"], 3),
    gi_payment_2024_musd=round(cmp.loc[2024, "gi_payment_musd"], 1),
    gi_providers_2024=int(piv[(piv.is_gi) & (piv.year == 2024)]["providers"].sum()),
)
json.dump(summary, open(RESULTS / "summary.json", "w"), indent=2)

sp = df[df.year == 2024].groupby("Rndrng_Prvdr_Type").agg(
    payment=("payment", "sum"), grams=("grams", "sum"),
    providers=("Rndrng_NPI", "nunique")).sort_values("payment", ascending=False).head(12)
sp.round(1).to_csv(RESULTS / "specialty_2024.csv")

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(cmp.index, 100 * cmp["gi_fcm_share"], marker="o", color="#b2182b", label="Gastroenterology")
ax.plot(cmp.index, 100 * cmp["other_fcm_share"], marker="s", color="#2166ac", label="All other specialties")
ax.axvline(2021.5, color="grey", ls="--", lw=1)
ax.text(2021.4, ax.get_ylim()[1] * 0.97, "FIRM trial (ECCO 2021; Gut 2023)", ha="right", fontsize=8, color="grey")
ax.set_xlabel("Year"); ax.set_ylabel("FCM share of IV-iron grams billed (%)")
ax.set_title("Ferric carboxymaltose share of Medicare Part B IV iron, GI vs others")
ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig(FIGS / "fig1_fcm_share.png"); plt.close(fig)

prods = ["J1439", "J1437", "Q0138", "J1756", "J1750", "J2916"]
g = piv[piv.is_gi].pivot_table(index="year", columns="HCPCS_Cd", values="grams", aggfunc="sum").fillna(0)
fig, ax = plt.subplots(figsize=(7, 4))
bottom = np.zeros(len(g))
colors = {"J1439": "#b2182b", "J1437": "#ef8a62", "Q0138": "#67a9cf",
          "J1756": "#2166ac", "J1750": "#d1e5f0", "J2916": "#f7f7f7"}
for c in prods:
    if c in g:
        ax.bar(g.index, g[c], bottom=bottom, color=colors[c], label=NAME[c], edgecolor="white", lw=0.3)
        bottom += g[c].values
ax.set_xlabel("Year"); ax.set_ylabel("Grams of elemental iron billed")
ax.set_title("GI-billed IV iron by product, Medicare Part B")
ax.legend(fontsize=7, ncol=2)
fig.tight_layout(); fig.savefig(FIGS / "fig2_gi_grams.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4))
s = sp.sort_values("payment")
ax.barh(s.index, s["payment"] / 1e6, color="#4393c3")
for i, v in enumerate(s["payment"] / 1e6):
    ax.text(v + 1, i, f"${v:.0f}M", va="center", fontsize=8)
ax.set_xlabel("Medicare Part B payments for IV iron, 2024 ($M)")
ax.set_title("Who bills IV iron: specialty ranking, 2024")
fig.tight_layout(); fig.savefig(FIGS / "fig3_specialty.png"); plt.close(fig)

print(json.dumps(summary, indent=2))
print(cmp.round(3).to_string())
