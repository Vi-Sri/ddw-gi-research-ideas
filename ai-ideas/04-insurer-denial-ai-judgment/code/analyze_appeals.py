#!/usr/bin/env python3
"""Idea ai-04: NY DFS external appeals, digestive/gastrointestinal diagnosis.

Analyzes how often independent external review overturns insurer denials for
GI-related care, overall and by year, appeal type, treatment category,
coverage type, health plan, age and gender.

Input: ny_dfs_external_appeals_digestive_GI_metadata.csv
  Scraped 2026-11-28 from https://www.dfs.ny.gov/public-appeal/search
  (case pages: https://www.dfs.ny.gov/public-appeals/case-number-<number>).
  Rows are closed external appeals whose listed diagnosis includes
  "Digestive System/ Gastrointestinal". The CSV is NOT committed (check DFS
  terms before redistribution); aggregated outputs only.

Outputs: results/*.csv, results/summary.json, figures/*.png
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

HERE = Path(__file__).resolve().parent.parent
RESULTS = HERE / "results"
FIGS = HERE / "figures"
RESULTS.mkdir(exist_ok=True)
FIGS.mkdir(exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 150, "savefig.dpi": 200, "font.size": 10,
    "axes.spines.top": False, "axes.spines.right": False,
})


def wilson(k, n, z=1.959964):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    d = 1 + z**2 / n
    c = p + z**2 / (2 * n)
    m = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2))
    return ((c - m) / d, (c + m) / d)


def cochran_armitage(k, n):
    """Trend test for proportions over ordered groups with scores 1..g."""
    k, n = np.asarray(k, float), np.asarray(n, float)
    x = np.arange(1, len(n) + 1)
    N = n.sum()
    p = k.sum() / N
    xbar = (n * x).sum() / N
    num = (x * (k - n * p)).sum()
    var = p * (1 - p) * (n * (x - xbar) ** 2).sum()
    z = num / np.sqrt(var)
    return z, 2 * (1 - stats.norm.cdf(abs(z)))


def normalize_plan(name):
    if pd.isna(name):
        return "Unknown"
    s = str(name).strip()
    s = s.replace(",", "").replace(" Inc.", "").replace(" Inc", "").replace(" LLC", "")
    s = " ".join(s.split())
    mapping = {
        "Healthfirst": "Healthfirst",
        "Fidelis Care New York": "Fidelis Care",
        "Anthem BlueCross BlueShield HealthPlus": "Anthem/Empire BCBS",
        "Anthem BlueCross Blue Shield": "Anthem/Empire BCBS",
        "Empire BlueCross BlueShield HealthPlus": "Anthem/Empire BCBS",
        "Empire Healthchoice Assurance": "Anthem/Empire BCBS",
        "Empire BCBS HealthPlus": "Anthem/Empire BCBS",
        "United Healthcare Plan of New York": "UnitedHealthcare",
        "UnitedHealthcare of New York": "UnitedHealthcare",
        "Oxford": "UnitedHealthcare (Oxford)",
    }
    return mapping.get(s, s)


def rate_table(df, by, min_n=30):
    g = df.groupby(by).agg(
        n=("overturn_any", "size"),
        overturned_full=("overturn_full", "sum"),
        overturned_any=("overturn_any", "sum"),
    )
    g["pct_any"] = 100 * g["overturned_any"] / g["n"]
    ci = g.apply(lambda r: wilson(r["overturned_any"], r["n"]), axis=1)
    g["ci_lo"] = [100 * c[0] for c in ci]
    g["ci_hi"] = [100 * c[1] for c in ci]
    g = g[g["n"] >= min_n].sort_values("pct_any", ascending=False)
    return g


def main(csv_path):
    df = pd.read_csv(csv_path)
    df["overturn_full"] = df["Decision"].eq("Overturned")
    df["overturn_any"] = df["Decision"].isin(["Overturned", "Overturned in Part"])
    df["plan_norm"] = df["Health Plan"].map(normalize_plan)
    df["treat_group"] = df["Treatment"].replace({
        "Advanced Imaging Services (Including PET MRI CT)": "Advanced Imaging Services (Including PET/ MRI/ CT)",
        "Surgical Services Inpatient Hospital": "Surgical Services",
        "Inpatient Hospital Inpatient Hospital": "Inpatient Hospital",
        "Inpatient Hospital Infusion Therapy": "Infusion Therapy",
        "Inpatient Hospital Surgical Services": "Surgical Services",
    })
    df["coverage_group"] = df["Coverage Type"].map(
        lambda c: "Medicaid/CHIP/MLTC" if c in ("Medicaid", "CHIP", "Managed Long Term Care")
        else ("Commercial/other" if pd.notna(c) else "Unknown"))
    df["is_drug"] = df["treat_group"].eq("Pharmacy/ Prescription Drugs") | df["Appeal Type"].isin(
        ["Formulary Exception", "Step Therapy"])

    n_total = len(df)
    n_full = int(df["overturn_full"].sum())
    n_any = int(df["overturn_any"].sum())
    pct_any = 100 * n_any / n_total
    lo, hi = wilson(n_any, n_total)

    # --- tables ---
    t_year = rate_table(df, "Decision Year", min_n=1).sort_index()
    t_appeal = rate_table(df, "Appeal Type", min_n=1)
    t_treat = rate_table(df, "treat_group", min_n=30)
    t_cov = rate_table(df, "coverage_group", min_n=1)
    t_plan = rate_table(df[df["plan_norm"] != "Unknown"], "plan_norm", min_n=50)
    t_age = rate_table(df, "Age Range", min_n=1)
    t_gender = rate_table(df[df["Gender"] != "Not Designated/Other"], "Gender", min_n=1)
    t_agent = rate_table(df, "Appeal Agent", min_n=1)
    t_drug_year = rate_table(df[df["is_drug"]], "Decision Year", min_n=1).sort_index()

    for name, t in [("by_year", t_year), ("by_appeal_type", t_appeal), ("by_treatment", t_treat),
                    ("by_coverage", t_cov), ("by_plan", t_plan), ("by_age", t_age),
                    ("by_gender", t_gender), ("by_review_agent", t_agent),
                    ("drug_appeals_by_year", t_drug_year)]:
        t.round(2).to_csv(RESULTS / f"{name}.csv")

    # --- tests ---
    z, p_trend = cochran_armitage(t_year["overturned_any"], t_year["n"])
    drug = df[df["is_drug"]]
    drug_pct = 100 * drug["overturn_any"].mean()
    d_lo, d_hi = wilson(int(drug["overturn_any"].sum()), len(drug))
    # pharmacy vs all others
    a = df[df["is_drug"]]["overturn_any"]
    b = df[~df["is_drug"]]["overturn_any"]
    chi2, p_drug = stats.chi2_contingency(
        [[a.sum(), len(a) - a.sum()], [b.sum(), len(b) - b.sum()]])[:2]
    med = df[df["coverage_group"] == "Medicaid/CHIP/MLTC"]["overturn_any"]
    com = df[df["coverage_group"] == "Commercial/other"]["overturn_any"]
    chi2_mc, p_mc = stats.chi2_contingency(
        [[med.sum(), len(med) - med.sum()], [com.sum(), len(com) - com.sum()]])[:2]

    summary = {
        "n_total": n_total,
        "n_overturned_full": n_full,
        "n_overturned_any": n_any,
        "pct_overturn_any": round(pct_any, 1),
        "pct_overturn_any_ci95": [round(100 * lo, 1), round(100 * hi, 1)],
        "pct_overturn_full": round(100 * n_full / n_total, 1),
        "trend_z": round(float(z), 2), "trend_p": float(p_trend),
        "year_first": {"year": int(t_year.index[0]), "pct": round(t_year["pct_any"].iloc[0], 1), "n": int(t_year["n"].iloc[0])},
        "year_last": {"year": int(t_year.index[-1]), "pct": round(t_year["pct_any"].iloc[-1], 1), "n": int(t_year["n"].iloc[-1])},
        "drug_appeals": {"n": len(drug), "pct_overturn_any": round(drug_pct, 1),
                          "ci95": [round(100 * d_lo, 1), round(100 * d_hi, 1)], "p_vs_other": float(p_drug)},
        "medicaid_pct": round(100 * med.mean(), 1), "commercial_pct": round(100 * com.mean(), 1),
        "p_medicaid_vs_commercial": float(p_mc),
        "n_plans": int(df["plan_norm"].nunique()),
        "span": f"{int(df['Decision Year'].min())}-{int(df['Decision Year'].max())}",
    }
    (RESULTS / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- figures ---
    # Fig 1: overturn rate by year with CI + volume
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.errorbar(t_year.index.astype(int), t_year["pct_any"],
                yerr=[t_year["pct_any"] - t_year["ci_lo"], t_year["ci_hi"] - t_year["pct_any"]],
                marker="o", color="#b2182b", capsize=3, lw=1.5, label="Overturn rate (95% CI)")
    for x, y, n in zip(t_year.index.astype(int), t_year["pct_any"], t_year["n"]):
        ax.annotate(f"{y:.0f}%", (x, y), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8)
    ax2 = ax.twinx()
    ax2.bar(t_year.index.astype(int), t_year["n"], alpha=0.15, color="#2166ac", label="Appeals (n)")
    ax2.set_ylabel("Closed GI appeals (n)", color="#2166ac")
    ax2.tick_params(axis="y", labelcolor="#2166ac")
    ax2.spines["top"].set_visible(False)
    ax.set_ylabel("Denials overturned on external review (%)")
    ax.set_xlabel("Decision year")
    ax.set_ylim(0, 60)
    ax.set_title("NY external appeals, GI diagnoses: overturn rate by year")
    fig.tight_layout()
    fig.savefig(FIGS / "fig1_overturn_by_year.png")
    plt.close(fig)

    # Fig 2: by treatment category
    t = t_treat.sort_values("pct_any")
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.barh(t.index, t["pct_any"], color="#4393c3")
    for i, (v, n) in enumerate(zip(t["pct_any"], t["n"])):
        ax.text(v + 0.5, i, f"{v:.0f}% (n={n})", va="center", fontsize=8)
    ax.axvline(pct_any, color="#b2182b", ls="--", lw=1, label=f"Overall {pct_any:.1f}%")
    ax.set_xlabel("Denials overturned (%)")
    ax.set_title("Overturn rate by treatment category (n >= 30)")
    ax.legend(loc="lower right", fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGS / "fig2_overturn_by_treatment.png")
    plt.close(fig)

    # Fig 3: top plans by volume, colored by overturn rate
    pv = df[df["plan_norm"] != "Unknown"].groupby("plan_norm").agg(
        n=("overturn_any", "size"), rate=("overturn_any", "mean"))
    pv = pv[pv["n"] >= 100].sort_values("n", ascending=True).tail(12)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    sc = ax.barh(pv.index, pv["n"], color=plt.cm.RdYlBu_r(pv["rate"]), edgecolor="grey", lw=0.3)
    for i, (n, r) in enumerate(zip(pv["n"], pv["rate"])):
        ax.text(n + 5, i, f"{100*r:.0f}% overturned", va="center", fontsize=8)
    ax.set_xlabel("Closed GI appeals (n)")
    ax.set_title("Largest plans by GI appeal volume (overturn rate labelled)")
    fig.tight_layout()
    fig.savefig(FIGS / "fig3_plans.png")
    plt.close(fig)

    # Fig 4: drug appeals trend
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(t_drug_year.index.astype(int), t_drug_year["pct_any"], marker="s", color="#542788", label="Drug/formulary appeals")
    ax.plot(t_year.index.astype(int), t_year["pct_any"], marker="o", color="#b2182b", alpha=0.6, label="All GI appeals")
    ax.set_ylabel("Denials overturned (%)")
    ax.set_xlabel("Decision year")
    ax.set_title("Drug and formulary denials: overturn rate by year")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGS / "fig4_drug_appeals_by_year.png")
    plt.close(fig)

    print(json.dumps(summary, indent=2))
    print("\nby_year:\n", t_year.round(1).to_string())
    print("\ndrug_appeals_by_year:\n", t_drug_year.round(1).to_string())
    print("\nby_appeal_type:\n", t_appeal.round(1).to_string())


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/downloads/ny_dfs_external_appeals_digestive_GI_metadata.csv")
