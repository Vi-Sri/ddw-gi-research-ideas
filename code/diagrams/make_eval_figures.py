"""Evaluation plots and novelty diagrams -> docs/figures/eval/.
Run: python code/diagrams/make_eval_figures.py   (needs matplotlib, numpy)
All plots from simulations use synthetic data and placeholder parameters.
Novelty/feasibility positions come from novelty_report.md; feasibility is a
judgement from that report's notes, not a measured quantity."""
import os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, "..", "evaluation"))
import eval_metrics, sim_immortal_time, sim_its_power, sim_faers_power, sim_heat_lag, cade_deskilling_microsim
OUT = os.path.join(HERE, "..", "..", "docs", "figures", "eval")
os.makedirs(OUT, exist_ok=True)

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=150, bbox_inches="tight"); plt.close(fig)

# ---- evaluation plots ----
def confusion_plot():
    t, p, labels = eval_metrics.synthetic()
    m = eval_metrics.confusion(t, p, labels)
    fig, ax = plt.subplots(figsize=(4.8, 4.2))
    ax.imshow(m, cmap="Blues")
    for i in range(3):
        for j in range(3): ax.text(j, i, m[i, j], ha="center", va="center", color="black")
    ax.set_xticks(range(3), labels); ax.set_yticks(range(3), labels)
    ax.set_xlabel("LLM-extracted ASGE risk"); ax.set_ylabel("Chart-review gold standard")
    ax.set_title("Ideas 16/17: extraction check (synthetic, n=300)")
    save(fig, "eval_confusion_asge.png")

def immortal_plot():
    naive, lm = sim_immortal_time.run()
    fig, ax = plt.subplots(figsize=(5.2, 4))
    ax.bar(["True effect", "Naive\n(immortal time)", "Landmark\nat 90 d"], [0, naive, lm], color=["#999", "#d9534f", "#5cb85c"])
    ax.axhline(0, color="k", lw=0.8)
    ax.set_ylabel("180-day mortality difference\n(treated - untreated)")
    ax.set_title("Ideas 4/10: naive design fakes a benefit (synthetic)")
    save(fig, "eval_immortal_time.png")

def its_plot():
    posts = [3, 6, 9, 12, 18]
    fig, ax = plt.subplots(figsize=(5.6, 4))
    for s in (-5, -10, -15):
        ax.plot(posts, [sim_its_power.power(36, p, s, n=800) for p in posts], marker="o", label=f"level shift {s}")
    ax.axhline(0.8, ls="--", color="gray"); ax.text(3, 0.82, "80% power", color="gray")
    ax.set_xlabel("Months after publication"); ax.set_ylabel("Power to detect level change")
    ax.set_title("Idea 19: ITS power vs follow-up (baseline 100/month)"); ax.legend()
    save(fig, "eval_its_power.png")

def faers_plot():
    ns = [500, 1000, 3000, 10000, 30000]
    fig, ax = plt.subplots(figsize=(5.6, 4))
    for r in (1.5, 2, 3, 5):
        ax.plot(ns, [sim_faers_power.detect_rate(n, r, n=600) for n in ns], marker="o", label=f"true ROR {r}")
    ax.set_xscale("log"); ax.axhline(0.8, ls="--", color="gray")
    ax.set_xlabel("Reports for the target drug"); ax.set_ylabel("Chance lower 95% CI > 1")
    ax.set_title("Idea 2: FAERS detection power (synthetic)"); ax.legend()
    save(fig, "eval_faers_power.png")

def heat_plot():
    m, heat, y, true = sim_heat_lag.make()
    X = np.column_stack([np.ones_like(m, float), np.sin(2*np.pi*m/12), np.cos(2*np.pi*m/12)] +
                        [np.roll(heat, k) for k in range(4)])
    est = sim_heat_lag.poisson_irls(X, y)[3:]
    fig, ax = plt.subplots(figsize=(5.2, 4)); w = 0.35; k = np.arange(4)
    ax.bar(k - w/2, true, w, label="True"); ax.bar(k + w/2, est, w, label="Recovered")
    ax.set_xlabel("Lag (months)"); ax.set_ylabel("log RR per degree above 22 C")
    ax.set_title("Idea 15: distributed-lag recovery (synthetic)"); ax.legend()
    save(fig, "eval_heat_lag.png")

def deskill_plot():
    shares = [0.25, 0.5, 0.75, 1.0]; losses = [0.0, 0.05, 0.10, 0.20]
    Z = np.array([[cade_deskilling_microsim.scenario(s, 0.15, l) for s in shares] for l in losses])
    fig, ax = plt.subplots(figsize=(5.4, 4))
    im = ax.imshow(Z, cmap="RdYlGn", aspect="auto", origin="lower")
    ax.set_xticks(range(4), [f"{int(s*100)}%" for s in shares]); ax.set_yticks(range(4), [f"{int(l*100)}%" for l in losses])
    for i in range(4):
        for j in range(4): ax.text(j, i, f"{Z[i,j]:.0f}", ha="center", va="center", fontsize=8)
    ax.set_xlabel("Share of colonoscopies with CADe"); ax.set_ylabel("Deskilling loss (unaided ADR)")
    ax.set_title("Idea 13: extra adenoma-positive per 100k\n(placeholder inputs, CADe gain 15%)")
    fig.colorbar(im, ax=ax); save(fig, "eval_cade_scenarios.png")

# ---- novelty diagrams ----
NOV = {1: 1, 2: 2.5, 3: 2.5, 4: 2, 5: 3, 6: 2.5, 7: 2.5, 8: 3, 9: 2, 10: 2.5, 11: 2, 12: 2.5, 13: 3,
       14: 3, 15: 2.5, 16: 2.5, 17: 3, 18: 2, 19: 3, 20: 2, 21: 2, 22: 3, 23: 3}
FEAS = {1: 3.5, 2: 3, 3: 2, 4: 3.5, 5: 1.2, 6: 1.5, 7: 2, 8: 1, 9: 2, 10: 3, 11: 3.2, 12: 1.8, 13: 2.2,
        14: 2.3, 15: 3.5, 16: 3, 17: 3.8, 18: 3.2, 19: 3.5, 20: 3, 21: 3, 22: 2, 23: 3.5}

def quadrant():
    fig, ax = plt.subplots(figsize=(7.5, 6))
    rng = np.random.default_rng(3)
    for i in NOV:
        x, y = FEAS[i] + rng.normal(0, .12), NOV[i] + rng.normal(0, .1)
        star = i in (17, 23, 19, 16, 14)
        ax.scatter(x, y, s=260 if star else 160, c="#d9534f" if star else "#5b8def", alpha=.85, ec="k")
        ax.text(x, y, str(i), ha="center", va="center", fontsize=8, color="white", weight="bold")
    ax.axvline(2.5, color="gray", ls=":"); ax.axhline(2.25, color="gray", ls=":")
    ax.text(4.05, 3.35, "Do first", ha="right", weight="bold"); ax.text(0.9, 3.35, "Novel, data-limited", weight="bold")
    ax.text(4.05, 0.7, "Replication", ha="right", weight="bold")
    ax.set_xlim(0.8, 4.1); ax.set_ylim(0.6, 3.5)
    ax.set_xlabel("Feasibility (judgement from datasets.md; higher = easier)")
    ax.set_ylabel("Novelty (1 Low, 2 Medium, 2.5 Medium-High, 3 High)")
    ax.set_title("Novelty vs feasibility (red = strongest list in the report)")
    save(fig, "novelty_vs_feasibility.png")

def box(ax, x, y, w, h, text, fc="#eef3fb"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", fc=fc, ec="#345"))
    ax.text(x + w/2, y + h/2, text, ha="center", va="center", fontsize=8)

def arrow(ax, x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color="#345"))

CORE = [  # idea, what exists, our gap (from novelty_report.md)
    ("17 Avoidable ERCP", "LLM triage on 100 synthetic\nvignettes (Caliskan 2026)", "Audit of real ERCPs in MIMIC-IV\nnotes: count avoidable ERCPs\nand pancreatitis"),
    ("23 ACLF comfort care", "Nothing found", "Comfort-measures transition\nbefore death in ACLF at 72 h"),
    ("19 IV iron billing", "FCM vs FDI hypophosphatemia\ntrial (clinical)", "Did GI billing shift IV iron\nafter the trial? (CMS Part B)"),
    ("16 MetALD via LLM", "Nothing exact found (may read\nas follow-on to CT-report pipeline)", "LLM reads drinking in notes\nto reclassify"),
    ("14 CT liver screen", "Nothing found (one unpublished\ncardiac-CT study noted)", "Lung-screening CT (NLST) as\nliver-death screen"),
    ("13 Deskilling model", "Empirical deskilling studies\n(2026)", "US microsimulation of interval\ncancers and surveillance load"),
]

def core_novelty():
    fig, ax = plt.subplots(figsize=(10, 7.5)); ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.text(1.4, 9.6, "Idea", weight="bold", ha="center"); ax.text(4.2, 9.6, "Closest existing work", weight="bold", ha="center")
    ax.text(8.0, 9.6, "Core novelty (the gap)", weight="bold", ha="center")
    for k, (idea, have, gap) in enumerate(CORE):
        y = 8.2 - k * 1.5
        box(ax, 0.2, y, 2.4, 1.1, idea, "#fff4d6"); box(ax, 3.0, y, 2.9, 1.1, have, "#f2f2f2")
        box(ax, 6.4, y, 3.4, 1.1, gap, "#e6f5e6"); arrow(ax, 2.65, y + .55, 2.95, y + .55); arrow(ax, 5.95, y + .55, 6.35, y + .55)
    ax.set_title("Core novelty of the strongest ideas")
    save(fig, "core_novelty_map.png")

def eval_framework():
    fig, ax = plt.subplots(figsize=(10, 4.8)); ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
    steps = [("Define\nexposure,\noutcome,\ntime zero", "#eef3fb"), ("Check data\nagainst\ndataset-\nproperties", "#eef3fb"),
             ("Validate\nmeasures\n(gold sample, kappa)", "#fff4d6"), ("Primary\nanalysis", "#eef3fb"),
             ("Bias checks\n(immortal time,\nnegative controls)", "#fde8e8"), ("Sensitivity\n+ report", "#e6f5e6")]
    for k, (t, c) in enumerate(steps):
        x = 0.1 + k * 1.65; box(ax, x, 2.4, 1.35, 1.6, t, c)
        if k: arrow(ax, x - 0.12, 3.2, x - 0.02, 3.2)
    ax.text(5, 5.2, "Evaluation pipeline used across ideas", ha="center", weight="bold")
    ax.text(5, 1.4, "Code: eval_metrics.py (validation)  |  sim_immortal_time.py, sim_its_power.py, sim_faers_power.py,\n"
            "sim_heat_lag.py, cade_deskilling_microsim.py (design checks on synthetic data)", ha="center", fontsize=8.5)
    save(fig, "evaluation_pipeline.png")

def novelty_bars():
    labs = {"Low": 1, "Medium": 2, "Medium-High": 2.5, "High": 3}
    counts = {k: sum(1 for v in NOV.values() if v == x) for k, x in labs.items()}
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    ax.bar(counts.keys(), counts.values(), color=["#d9534f", "#f0ad4e", "#5bc0de", "#5cb85c"])
    for i, v in enumerate(counts.values()): ax.text(i, v + .1, v, ha="center")
    ax.set_ylabel("Ideas"); ax.set_title("Novelty ratings across the 23 ideas")
    save(fig, "novelty_distribution.png")

if __name__ == "__main__":
    for f in (confusion_plot, immortal_plot, its_plot, faers_plot, heat_plot, deskill_plot,
              quadrant, core_novelty, eval_framework, novelty_bars):
        f()
    print("figures written to", OUT)
