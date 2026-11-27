"""Generate the figures in docs/figures. Run: python code/diagrams/make_diagrams.py
Requires matplotlib. Synthetic illustration only, no real data."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "docs", "figures")
os.makedirs(OUT, exist_ok=True)

def box(ax, x, y, w, h, text, fc="#eef3fb"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", fc=fc, ec="#345"))
    ax.text(x + w/2, y + h/2, text, ha="center", va="center", fontsize=9, wrap=True)

def arrow(ax, x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color="#345"))

def blank(w=8, h=6):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off"); return fig, ax

def asge_flow():
    fig, ax = blank()
    box(ax, 2.5, 8.6, 5, 1.0, "Suspected choledocholithiasis,\nERCP performed")
    box(ax, 2.5, 6.8, 5, 1.2, "High: stone on imaging, OR cholangitis,\nOR bilirubin >4 + dilated CBD", "#fde8e8")
    box(ax, 2.5, 5.0, 5, 1.2, "Intermediate: abnormal LFTs, OR age >55,\nOR dilated CBD", "#fff4d6")
    box(ax, 2.5, 3.2, 5, 1.2, "Low: none of the criteria", "#e6f5e6")
    box(ax, 2.5, 1.2, 5, 1.2, "Avoidable ERCP = low risk,\nno stone found. Count pancreatitis.")
    for y in (8.6, 6.8, 5.0, 3.2): arrow(ax, 5, y, 5, y - 0.6)
    ax.set_title("Idea 17: ASGE 2019 risk strata (cutoffs: verify)")
    fig.savefig(os.path.join(OUT, "idea17_asge_flow.png"), dpi=150, bbox_inches="tight"); plt.close(fig)

def cohort_flow():
    fig, ax = blank()
    labels = ["All ICU stays", "Alive in ICU at 72 h", "Cirrhosis / ACLF criteria met",
              "On ventilation, pressors or dialysis at 72 h,\nno earlier comfort-measures entry", "ICU deaths", "Comfort-measures entry before death"]
    ys = [9, 7.4, 5.8, 4.2, 2.6, 1.0]
    for t, y in zip(labels, ys): box(ax, 2, y - 0.5, 6, 1.0, t)
    for y in ys[:-1]: arrow(ax, 5, y - 0.5, 5, y - 0.9)
    ax.set_title("Idea 23: cohort flow (counts to fill from the feasibility query)")
    fig.savefig(os.path.join(OUT, "idea23_cohort_flow.png"), dpi=150, bbox_inches="tight"); plt.close(fig)

def clone_censor():
    fig, ax = blank(8, 5)
    box(ax, 0.3, 4.0, 2.6, 1.6, "Eligible patient\n(time zero)")
    for i, (lab, y) in enumerate([("Clone: transfuse at Hb<7", 7.0), ("Clone: transfuse at Hb<8", 4.0), ("Clone: transfuse at Hb<9", 1.0)]):
        box(ax, 4.2, y, 3.0, 1.6, lab); arrow(ax, 2.9, 4.8, 4.2, y + 0.8)
        box(ax, 7.6, y, 2.2, 1.6, "Censor on\ndeviation;\nweight", "#fff4d6"); arrow(ax, 7.2, y + 0.8, 7.6, y + 0.8)
    ax.set_title("Idea 4: clone-censor-weight")
    fig.savefig(os.path.join(OUT, "idea4_clone_censor_weight.png"), dpi=150, bbox_inches="tight"); plt.close(fig)

def its_example():
    import random
    random.seed(1)
    years = list(range(2016, 2025)); share = []
    for y in years:
        base = 0.55 if y < 2021 else 0.55 - 0.05 * (y - 2020)
        share.append(base + random.uniform(-0.02, 0.02))
    fig, ax = plt.subplots(figsize=(6, 3.6))
    ax.plot(years, share, "o-"); ax.axvline(2020.5, ls="--", c="gray")
    ax.set_xlabel("Year"); ax.set_ylabel("Share of IV iron billed as FCM"); ax.set_title("Idea 19: interrupted time series layout (SYNTHETIC)")
    fig.savefig(os.path.join(OUT, "idea19_its_layout_synthetic.png"), dpi=150, bbox_inches="tight"); plt.close(fig)

def novelty_chart():
    import re
    here = os.path.join(os.path.dirname(__file__), "..", "..", "novelty_report.md")
    rows = [l for l in open(here, encoding="utf-8") if re.match(r"\| \d+ \|", l)]
    score = {"Low-Medium": 1.5, "Low": 1, "Medium-High": 3.5, "Medium": 3, "High": 4}
    xs, ys = [], []
    for l in rows:
        c = [x.strip() for x in l.split("|")]
        nov = c[3]; key = next((k for k in ("Low-Medium", "Medium-High", "Medium", "High", "Low") if nov.startswith(k)), None)
        xs.append(int(c[1])); ys.append(score.get(key, 0))
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.bar(xs, ys, color="#4a7ab8"); ax.set_xticks(xs)
    ax.set_yticks([1, 1.5, 3, 3.5, 4]); ax.set_yticklabels(["Low", "Low-Med", "Medium", "Med-High", "High"])
    ax.set_xlabel("Idea number"); ax.set_title("Novelty screen by idea (first pass, see novelty_report.md)")
    fig.savefig(os.path.join(OUT, "novelty_overview.png"), dpi=150, bbox_inches="tight"); plt.close(fig)

if __name__ == "__main__":
    asge_flow(); cohort_flow(); clone_censor(); its_example(); novelty_chart()
    print("figures written to", os.path.abspath(OUT))
