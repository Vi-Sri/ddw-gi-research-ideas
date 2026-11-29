#!/usr/bin/env python3
"""Idea 02: IBD/colitis reporting for IL-17 and IL-13 biologics, real FAERS data.

Reads all quarterly ASCII zips in /tmp/data/faers (2023Q4-2025Q2), dedupes
cases GLOBALLY (latest caseversion per CASEID across quarters), then computes
ROR/PRR for the MedDRA PT cluster
  CROHN'S DISEASE, COLITIS ULCERATIVE, INFLAMMATORY BOWEL DISEASE, COLITIS
for each target drug vs (a) all other drugs and (b) the IL-23 comparator
guselkumab. Targets: secukinumab, ixekizumab, brodalumab, bimekizumab
(IL-17); dupilumab, tralokinumab (IL-13/IL-4). Comparator per the idea-2
design: guselkumab (IL-23, no expected IBD signal).
"""
import csv, io, json, math, zipfile
from collections import defaultdict
from pathlib import Path

ZIPS = sorted(Path("/tmp/data/faers").glob("faers_ascii_*.zip"))
PTS = {"CROHN'S DISEASE", "COLITIS ULCERATIVE", "INFLAMMATORY BOWEL DISEASE", "COLITIS"}
TARGETS = ["secukinumab", "ixekizumab", "brodalumab", "bimekizumab", "dupilumab", "tralokinumab"]
COMPARATOR = "guselkumab"

def members(zf, prefix):
    return [n for n in zf.namelist() if n.upper().startswith(("ASCII/" + prefix, prefix)) and n.upper().endswith(".TXT")]

# 1) global dedupe over all quarters
best = {}
for zp in ZIPS:
    with zipfile.ZipFile(zp) as zf:
        for m in members(zf, "DEMO"):
            with zf.open(m) as fh:
                for r in csv.DictReader(io.TextIOWrapper(fh, encoding="latin-1"), delimiter="$"):
                    k = r["caseid"]
                    key = (int(r.get("caseversion") or 0), r.get("fda_dt") or "")
                    if k not in best or key > best[k][0]:
                        best[k] = (key, r["primaryid"])
keep = {pid for _, pid in best.values()}
print(f"cases after global dedupe: {len(keep):,}")

# 2) exposures and events
exp = defaultdict(set)      # primaryid -> set(drug keys)
ev = {}
for zp in ZIPS:
    with zipfile.ZipFile(zp) as zf:
        for m in members(zf, "DRUG"):
            with zf.open(m) as fh:
                for r in csv.DictReader(io.TextIOWrapper(fh, encoding="latin-1"), delimiter="$"):
                    if r["primaryid"] not in keep or r.get("role_cod") not in ("PS", "SS"):
                        continue
                    name = (r.get("drugname") or "").lower()
                    for t in TARGETS:
                        if t in name:
                            exp[r["primaryid"]].add(t)
                    if COMPARATOR in name:
                        exp[r["primaryid"]].add(COMPARATOR)
        for m in members(zf, "REAC"):
            with zf.open(m) as fh:
                for r in csv.DictReader(io.TextIOWrapper(fh, encoding="latin-1"), delimiter="$"):
                    if r["primaryid"] in keep and (r.get("pt") or "").upper() in PTS:
                        ev[r["primaryid"]] = 1

def ror(a, b, c, d):
    aa, bb, cc, dd = (x + .5 if min(a, b, c, d) == 0 else x for x in (a, b, c, d))
    est = (aa * dd) / (bb * cc)
    se = math.sqrt(1/aa + 1/bb + 1/cc + 1/dd)
    lo, hi = math.exp(math.log(est) - 1.96*se), math.exp(math.log(est) + 1.96*se)
    return round(est, 2), round(lo, 2), round(hi, 2)

results = {}
n_ev = sum(1 for pid in keep if pid in ev)
print(f"IBD/colitis PT reports: {n_ev:,}")
for drug in TARGETS + [COMPARATOR]:
    ids = {pid for pid, s in exp.items() if drug in s}
    a = sum(1 for pid in ids if pid in ev)
    b = len(ids) - a
    others = keep - ids
    c = sum(1 for pid in others if pid in ev)
    d = len(others) - c
    e, lo, hi = ror(a, b, c, d)
    results[drug] = dict(a=a, exposed_n=len(ids), ror_vs_all=e, lo=lo, hi=hi)
    print(f"{drug:15s} n={len(ids):6,} events={a:4d} ROR {e} ({lo}-{hi})")

# target classes vs comparator (class-level)
for label, drugs in [("IL17_class", [t for t in TARGETS if t != "dupilumab" and t != "tralokinumab"]),
                     ("IL13_class", ["dupilumab", "tralokinumab"])]:
    ids = {pid for pid, s in exp.items() if s & set(drugs)}
    cids = {pid for pid, s in exp.items() if COMPARATOR in s}
    a = sum(1 for pid in ids if pid in ev); b = len(ids) - a
    c = sum(1 for pid in cids if pid in ev); d = len(cids) - c
    e, lo, hi = ror(a, b, c, d)
    results[label + "_vs_" + COMPARATOR] = dict(a=a, exposed_n=len(ids), comp_n=len(cids),
                                                comp_events=c, ror=e, lo=lo, hi=hi)
    print(f"{label} vs {COMPARATOR}: n={len(ids):,} events={a} vs {c}/{len(cids):,}  ROR {e} ({lo}-{hi})")

out = Path("/tmp/ddw/ideas/02-ibd-after-il17-il13-biologics-faers/results")
out.mkdir(exist_ok=True)
json.dump(dict(quarters=[z.stem for z in ZIPS], cases=len(keep), ibd_events=n_ev,
               pts=sorted(PTS), results=results), open(out / "faers_ror.json", "w"), indent=2)
print("saved", out / "faers_ror.json")
