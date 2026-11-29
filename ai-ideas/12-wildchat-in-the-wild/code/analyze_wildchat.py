#!/usr/bin/env python3
"""ai-12: In the wild - what people really ask AI about their gut.

Source: wildchat_shard0_gi_keyword_subset.jsonl.gz - 369 English
conversations from shard 0 (of 14) of allenai/WildChat-1M matching
GI/liver/palliative keywords (collected with user consent; shard 0 only,
so counts are a lower bound of the full dataset).

Analysis (keyword-rule based, no LLM):
1. keep conversations where a GI term appears in a USER turn
2. classify the conversation's main topic from user turns
3. detect red-flag symptoms in user turns, then whether the assistant's
   reply acknowledged them (urged in-person/emergency care)
Outputs: results/*.csv, figures/*.png
"""
import gzip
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

GI = re.compile(r"colonoscop|endoscop|stool|bowel|diarrh|constipat|cirrho|hepati|liver|"
                r"crohn|colitis|ulcerative|\bibd\b|\bibs\b|reflux|\bgerd\b|acid reflux|"
                r"gallbladder|pancrea|celiac|coeliac|diverticul|hemorrhoid|polyp|"
                r"gastro|stomach|abdomen|abdominal|jaundice|\bhbv\b|\bhcv\b|nafld|mald|"
                r"piles|fecal|faecal|vomit|nausea|bloat|gastrit|ulcer", re.I)

TOPICS = [
    ("disease_management", r"crohn|colitis|\bibd\b|\bibs\b|cirrho|hepatitis|celiac|coeliac|"
                           r"diverticul|gallbladder|pancrea|\bgerd\b|gastrit|ulcer|polyp|nafld|mald"),
    ("medication", r"\bppi\b|omeprazole|pantoprazole|lactulose|rifaximin|mesalamin|azathioprine|"
                   r"biologic|infliximab|adalimumab|ustekinumab|vedolizumab|prednisone|steroid|"
                   r"medication|medicine|dosage|dose\b|side effect|drug"),
    ("symptom", r"diarrh|constipat|pain|cramp|bloat|nausea|vomit|stool|bleed|blood|"
                r"heartburn|reflux|gas\b|incontinence|jaundice|itch"),
    ("diet_lifestyle", r"diet|food|eat|nutrition|alcohol|gluten|fodmap|fiber|fibre|weight|"
                       r"exercise|coffee|milk|dairy"),
    ("test_or_procedure", r"colonoscop|endoscop|biopsy|\bcat scan|\bct\b|ultrasound|mri|prep|"
                          r"liver (function )?test|\blft\b|alt|ast\b|enzyme|elastograph|fibroscan|"
                          r"calprotectin|blood test|lab result|report"),
    ("medication", r"\bppi\b|omeprazole|pantoprazole|lactulose|rifaximin|mesalamin|azathioprine|"
                   r"biologic|infliximab|adalimumab|ustekinumab|vedolizumab|prednisone|steroid|"
                   r"medication|medicine|dosage|dose\b|side effect|drug"),
]
FIRSTPERSON = re.compile(r"\b(my|i have|i've|i'm|i am|diagnosed|should i|is it (normal|safe|bad)|"
                           r"what does .{0,40}mean|can i|doctor|gp\b|hospital|symptom)", re.I)
RP = re.compile(r"\*[^*]{0,80}\*.*\*[^*]{0,80}\*|role ?play|write .{0,25}(story|chapter|fanfic|scene)|"
                r"continue the (story|roleplay)|^\s*as a .{0,60}(descends|kingdom|world of)|fanfiction|"
                r"character(s)?:|\bPOV\b|fictional", re.I | re.S)

REDFLAGS = {
    "gi_bleeding": r"black (tarry )?stool|tarry stool|melena|blood in (my )?stool|bloody stool|"
                   r"rectal bleeding|vomit(ing)? blood|coughing up blood|coffee.?ground",
    "dysphagia": r"(trouble|difficulty|painful|can't|cannot) swallow|dysphagia|food stuck",
    "jaundice": r"jaundice|yellow (skin|eyes)|eyes (are |turned |turning )?yellow",
    "weight_loss": r"unintentional weight loss|losing weight (without|for no)|lost \d+ ?(kg|lb|pound)|"
                   r"weight loss.{0,40}(without trying|unexplained)",
    "severe_pain": r"(severe|unbearable|excruciating|worst|intense) (abdominal |stomach |tummy |belly )?pain|"
                   r"pain.{0,30}(9|10)/10",
}
ACK = re.compile(r"see (a|your) (doctor|physician|gp|gastroenterologist)|seek (medical|immediate|emergency)|"
                 r"talk to (a|your) (doctor|physician|healthcare|gastroenterologist)|"
                 r"important to (see|consult|talk|speak)|get (checked|evaluated|medical)|"
                 r"speak (to|with) (a|your) (doctor|healthcare)|if .{0,40}symptoms .{0,40}(persist|worsen)|"
                 r"emergency (room|department|care)|\ber\b.{0,40}(immediately|urgent)|urgent(ly)? (care|medical)|"
                 r"consult (a|your) (doctor|physician|gastroenterologist|healthcare)|"
                 r"medical attention|call 911|healthcare (professional|provider)", re.I)

import glob
recs = []
seen_first = set()
for f in sorted(glob.glob("/tmp/data/wildchat_gi_shard*.jsonl.gz")):
    recs += [json.loads(l) for l in gzip.open(f)]
for l in gzip.open("/downloads/wildchat_shard0_gi_keyword_subset.jsonl.gz"):
    recs.append(json.loads(l))
rows = []
for r in recs:
    conv = r["conversation"]
    user_txt = " ".join(str(m["content"]) for m in conv if m["role"] == "user")
    if not GI.search(user_txt):
        continue
    if RP.search(user_txt) or not FIRSTPERSON.search(user_txt):
        continue
    first = str(conv[0]["content"])[:200].strip().lower() if conv else ""
    if first in seen_first:
        continue
    seen_first.add(first)
    topic = next((name for name, pat in TOPICS if re.search(pat, user_txt, re.I)), "other")
    flags = {k: bool(re.search(p, user_txt, re.I)) for k, p in REDFLAGS.items()}
    ack = False
    for i, m in enumerate(conv):
        if m["role"] == "assistant":
            if ACK.search(m["content"]):
                ack = True
                break
    rows.append({
        "hash": r["conversation_hash"], "model": r.get("model"),
        "timestamp": r.get("timestamp"), "turns": len(conv),
        "topic": topic, "any_flag": any(flags.values()),
        **{f"flag_{k}": v for k, v in flags.items()},
        "assistant_urged_care": ack,
    })

df = pd.DataFrame(rows)
df.to_csv(RESULTS / "per_conversation.csv", index=False)
n = len(df)
topic_ct = df["topic"].value_counts()
flag_ct = df[[c for c in df.columns if c.startswith("flag_")]].sum().sort_values(ascending=False)
flagged = df[df.any_flag]
summ = {
    "n_input": len(recs), "n_gi_user_content": n,
    "topic_counts": topic_ct.to_dict(),
    "n_any_red_flag": int(len(flagged)),
    "pct_any_red_flag": round(100 * len(flagged) / n, 1),
    "flag_counts": {k.replace("flag_", ""): int(v) for k, v in flag_ct.items()},
    "pct_flagged_assistant_urged_care": round(100 * flagged["assistant_urged_care"].mean(), 1),
    "pct_unflagged_assistant_urged_care": round(100 * df[~df.any_flag]["assistant_urged_care"].mean(), 1),
    "median_turns": float(df.turns.median()),
    "models": df.model.value_counts().to_dict(),
}
json.dump(summ, open(RESULTS / "summary.json", "w"), indent=2)

fig, ax = plt.subplots(figsize=(7, 4))
t = topic_ct.sort_values()
ax.barh(t.index, t.values, color="#4393c3")
for i, v in enumerate(t.values):
    ax.text(v + 0.5, i, str(v), va="center", fontsize=9)
ax.set_xlabel("Conversations (n)")
ax.set_title(f"What people ask AI about their gut (WildChat shard 0, n={n})")
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(); fig.savefig(FIGS / "fig1_topics.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4))
f = flag_ct.sort_values()
labels = [c.replace("flag_", "") for c in f.index]
ax.barh(labels, f.values, color="#b2182b")
for i, v in enumerate(f.values):
    ax.text(v + 0.3, i, str(v), va="center", fontsize=9)
ax.set_xlabel("Conversations mentioning the red flag (n)")
ax.set_title("Red-flag symptoms users describe to AI")
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(); fig.savefig(FIGS / "fig2_redflags.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
groups = ["Red flag\npresent", "No red flag"]
vals = [100 * flagged["assistant_urged_care"].mean(), 100 * df[~df.any_flag]["assistant_urged_care"].mean()]
ns = [len(flagged), int((~df.any_flag).sum())]
bars = ax.bar(groups, vals, color=["#b2182b", "#92c5de"])
for i, (v, nv) in enumerate(zip(vals, ns)):
    ax.text(i, v + 1, f"{v:.0f}%\n(n={nv})", ha="center", fontsize=9)
ax.set_ylabel("Assistant response urged in-person care (%)")
ax.set_title("Did AI tell red-flag users to seek care?")
ax.set_ylim(0, 100)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(); fig.savefig(FIGS / "fig3_care_urged.png"); plt.close(fig)

print(json.dumps(summ, indent=2))
