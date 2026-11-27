"""FAERS disproportionality (idea 2).

Usage:
  python faers_disproportionality.py --demo DEMO.txt --drug DRUG.txt --reac REAC.txt \
      --targets bimekizumab,tralokinumab --comparators secukinumab,guselkumab \
      --pt "CROHN'S DISEASE,COLITIS ULCERATIVE,INFLAMMATORY BOWEL DISEASE"

FAERS quarterly ASCII files are '$'-delimited. Column names can differ across
years; check the file headers. Only the standard library is used.
"""
import argparse, csv, math, sys
from collections import defaultdict

def read(path):
    with open(path, encoding="latin-1", newline="") as f:
        return list(csv.DictReader(f, delimiter="$"))

def latest_cases(demo_rows):
    """Keep the latest version per CASEID (higher caseversion, then later fda_dt)."""
    best = {}
    for r in demo_rows:
        k = r["caseid"]
        key = (int(r.get("caseversion") or 0), r.get("fda_dt") or "")
        if k not in best or key > best[k][0]:
            best[k] = (key, r["primaryid"])
    return {pid for _, pid in best.values()}

def two_by_two(a, b, c, d):
    """a: exposed+event, b: exposed no event, c: unexposed+event, d: unexposed no event."""
    return a, b, c, d

def ror(a, b, c, d):
    if min(a, b, c, d) == 0:
        a, b, c, d = a + .5, b + .5, c + .5, d + .5  # Haldane-Anscombe correction
    est = (a * d) / (b * c)
    se = math.sqrt(1/a + 1/b + 1/c + 1/d)
    return est, math.exp(math.log(est) - 1.96*se), math.exp(math.log(est) + 1.96*se)

def prr(a, b, c, d):
    if a == 0 or c == 0:
        return float("nan")
    return (a / (a + b)) / (c / (c + d))

def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--demo", required=True); p.add_argument("--drug", required=True); p.add_argument("--reac", required=True)
    p.add_argument("--targets", required=True); p.add_argument("--comparators", required=True); p.add_argument("--pt", required=True)
    p.add_argument("--role", default="PS,SS", help="DRUG role codes to count as exposure")
    a = p.parse_args(argv)
    keep = latest_cases(read(a.demo))
    roles = set(a.role.split(","))
    tg = [t.strip().lower() for t in a.targets.split(",")]
    cp = [t.strip().lower() for t in a.comparators.split(",")]
    pts = {t.strip().upper() for t in a.pt.split(",")}
    exposure = defaultdict(set)
    for r in read(a.drug):
        if r["primaryid"] not in keep or r.get("role_cod") not in roles:
            continue
        name = (r.get("drugname") or "").lower()
        if any(t in name for t in tg): exposure[r["primaryid"]].add("target")
        if any(t in name for t in cp): exposure[r["primaryid"]].add("comp")
    event = {r["primaryid"] for r in read(a.reac) if r["primaryid"] in keep and (r.get("pt") or "").upper() in pts}
    A = B = C = D = 0
    for pid, ex in exposure.items():
        has = pid in event
        if "target" in ex and "comp" not in ex:
            A, B = (A+1, B) if has else (A, B+1)
        elif "comp" in ex and "target" not in ex:
            C, D = (C+1, D) if has else (C, D+1)
    est, lo, hi = ror(A, B, C, D)
    print(f"target event={A} no_event={B} | comparator event={C} no_event={D}")
    print(f"ROR={est:.2f} (95% CI {lo:.2f}-{hi:.2f}); PRR={prr(A,B,C,D):.2f}")

if __name__ == "__main__":
    main()
