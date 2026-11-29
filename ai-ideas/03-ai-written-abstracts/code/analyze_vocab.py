#!/usr/bin/env python3
"""ai-03: LLM-style excess vocabulary in GI journal abstracts, 2015-2026.

Marker list: words tagged "style" (plus style/* blends) in
results/excess_words.csv of berenslab/llm-excess-vocab (Kobak et al.,
Science Advances 2025), which identified them as excess words in post-2022
PubMed across all of biomedicine. Here we apply the list to abstracts from
10 major GI/hepatology/endoscopy journals fetched by fetch_pubmed.py.

Metrics per year: (a) mean marker-word occurrences per 1,000 abstract words,
(b) % of abstracts containing >= 1 marker word. Also per-word lift
2024-2025 vs 2019-2021.
"""
import json
import re
from collections import Counter
from pathlib import Path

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

vocab = pd.read_csv("/tmp/data/llm-excess-vocab-main/results/excess_words.csv")
markers = sorted(set(vocab[vocab["type"].str.startswith("style")]["word"]))
pattern = re.compile(r"\b(" + "|".join(re.escape(w) for w in markers) + r")\b")
word_re = re.compile(r"[a-z][a-z'-]+")

rows = []
word_counts = {}
with open("/tmp/data/pubmed_gi.jsonl") as f:
    for line in f:
        d = json.loads(line)
        text = (d["title"] + " " + d["abstract"]).lower()
        tokens = word_re.findall(text)
        hits = pattern.findall(text)
        y = d["year_src"]
        rows.append({"year": y, "journal": d["journal_src"], "n_words": len(tokens),
                     "n_markers": len(hits), "has_marker": len(hits) > 0})
        wc = word_counts.setdefault(y, Counter())
        wc.update(hits)

df = pd.DataFrame(rows)
df.to_csv(RESULTS / "per_abstract.csv", index=False)

per_year = df.groupby("year").agg(
    n=("has_marker", "size"), words=("n_words", "sum"),
    markers=("n_markers", "sum"), pct_with_marker=("has_marker", lambda s: 100 * s.mean()))
per_year["markers_per_1000w"] = 1000 * per_year["markers"] / per_year["words"]
per_year.round(3).to_csv(RESULTS / "by_year.csv")

per_journal = df.groupby(["journal", "year"]).apply(
    lambda g: pd.Series({"markers_per_1000w": 1000 * g["n_markers"].sum() / g["n_words"].sum()}),
    include_groups=False).unstack(0)
per_journal.round(3).to_csv(RESULTS / "by_journal_year.csv")

# per-word lift 2024-25 vs 2019-21 (per million words)
w_recent, w_base = Counter(), Counter()
for y, c in word_counts.items():
    if y in ("2024", "2025"):
        w_recent.update(c)
    elif y in ("2019", "2020", "2021"):
        w_base.update(c)
words_recent = df[df.year.isin(["2024", "2025"])]["n_words"].sum()
words_base = df[df.year.isin(["2019", "2020", "2021"])]["n_words"].sum()
lift = []
for w in set(w_recent) | set(w_base):
    r = 1e6 * w_recent.get(w, 0) / words_recent
    b = 1e6 * w_base.get(w, 0) / words_base
    lift.append({"word": w, "per_mw_2024_25": r, "per_mw_2019_21": b,
                 "ratio": (r + 0.5) / (b + 0.5)})
lift = pd.DataFrame(lift).sort_values("ratio", ascending=False)
lift.round(2).to_csv(RESULTS / "word_lift.csv", index=False)

# Fig 1: trend
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(per_year.index.astype(int), per_year["markers_per_1000w"], marker="o", color="#2166ac",
        label="Marker words per 1,000 words")
ax.set_ylabel("LLM-style marker words per 1,000 words", color="#2166ac")
ax2 = ax.twinx()
ax2.plot(per_year.index.astype(int), per_year["pct_with_marker"], marker="s",
         color="#b2182b", label="% abstracts with >= 1 marker")
ax2.set_ylabel("Abstracts containing >= 1 marker (%)", color="#b2182b")
ax2.tick_params(axis="y", labelcolor="#b2182b")
ax2.spines["top"].set_visible(False)
ax.axvline(2022.9, color="grey", ls="--", lw=1)
ax.text(2022.75, ax.get_ylim()[1] * 0.95, "ChatGPT\n(Nov 2022)", ha="right", fontsize=8, color="grey")
ax.set_xlabel("Publication year")
ax.set_title("LLM-style vocabulary in GI journal abstracts (10 journals, n = %s)"
             % f"{len(df):,}")
fig.tight_layout()
fig.savefig(FIGS / "fig1_marker_trend.png")
plt.close(fig)

# Fig 2: top lift words
top = lift[lift["per_mw_2024_25"] >= 5].head(15).iloc[::-1]
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.barh(top["word"], top["per_mw_2019_21"], color="#d1e5f0", label="2019-21")
ax.barh(top["word"], top["per_mw_2024_25"], color="#b2182b", alpha=0.85, label="2024-25")
ax.set_xlabel("Occurrences per million words")
ax.set_title("Fastest-rising LLM-style words in GI abstracts")
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(FIGS / "fig2_word_lift.png")
plt.close(fig)

# Fig 3: per-journal trend
fig, ax = plt.subplots(figsize=(7, 4.5))
for j in per_journal.columns:
    ax.plot(per_journal.index.astype(int), per_journal[j], marker=".", lw=1, label=j)
ax.set_xlabel("Publication year")
ax.set_ylabel("Marker words per 1,000 words")
ax.set_title("LLM-style vocabulary trend by journal")
ax.legend(fontsize=6.5, ncol=2)
fig.tight_layout()
fig.savefig(FIGS / "fig3_by_journal.png")
plt.close(fig)

print(f"markers used: {len(markers)}")
print(per_year.round(2).to_string())
print("\ntop lift words:\n", lift.head(15).round(1).to_string(index=False))
