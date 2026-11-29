"""FAERS disproportionality: ADHD stimulants and ischemic colitis.

Streams quarterly FAERS ASCII zips, dedupes cases globally by caseid keeping the
latest caseversion, restricts to suspect drugs (PS/SS), and computes RORs for
ischemic colitis (MedDRA PT) with stimulant exposures vs all other drugs.
"""
import zipfile, io, re, json, sys
import pandas as pd
import numpy as np

ZIPS = [
    "/tmp/data/faers/faers_ascii_2023q4.zip",
    "/tmp/data/faers/faers_ascii_2024q1.zip",
    "/tmp/data/faers/faers_ascii_2024q2.zip",
    "/tmp/data/faers/faers_ascii_2024q3.zip",
    "/tmp/data/faers/faers_ascii_2024q4.zip",
    "/tmp/data/faers/faers_ascii_2025q1.zip",
    "/tmp/data/faers/faers_ascii_2025q2.zip",
]

DRUG_PATTERNS = {
    "lisdexamfetamine": r"LISDEXAMFETAMINE|VYVANSE|ELVANSE",
    "methylphenidate": r"METHYLPHENIDATE|RITALIN|CONCERTA|FOCALIN|METADATE|QUILLIVANT|DAYTRANA|APTENSIO|JORNAY|ADHANSIA|COTEMPLA|AZSTARYS",
    "amphetamine": r"\bAMPHETAMINE\b|ADDERALL|DEXEDRINE|MYDAYIS|EVEKEO|ADZENYS|DYANAVEL|ZENZEDI|PROCENTRA|XELSTRYM|DEXTROAMPHETAMINE",
    "atomoxetine": r"ATOMOXETINE|STRATTERA",
}
STIMULANTS = ["lisdexamfetamine", "methylphenidate", "amphetamine"]
IC_PT = re.compile(r"ISCH[A]?EMIC COLITIS", re.I)


def load_zip(path):
    """Return per-case frames: demo (primaryid, caseid, caseversion, age, sex),
    drug suspect rows (primaryid, drug), ic case ids."""
    z = zipfile.ZipFile(path)
    names = z.namelist()
    def find(prefix):
        for n in names:
            base = n.split("/")[-1].upper()
            if base.startswith(prefix) and base.endswith(".TXT"):
                return n
        raise KeyError(prefix + " in " + path)

    demo = pd.read_csv(z.open(find("DEMO")), sep="$", dtype=str,
                       usecols=["primaryid", "caseid", "caseversion", "age", "age_cod", "sex"],
                       on_bad_lines="skip", encoding="latin1")
    drug = pd.read_csv(z.open(find("DRUG")), sep="$", dtype=str,
                       usecols=["primaryid", "drugname", "role_cod"],
                       on_bad_lines="skip", encoding="latin1")
    reac = pd.read_csv(z.open(find("REAC")), sep="$", dtype=str,
                       usecols=["primaryid", "pt"],
                       on_bad_lines="skip", encoding="latin1")

    drug = drug[drug.role_cod.isin(["PS", "SS"])]
    drug["drugname"] = drug.drugname.str.upper().fillna("")
    matched = {}
    for label, pat in DRUG_PATTERNS.items():
        hit = drug[drug.drugname.str.contains(pat, regex=True, na=False)]
        matched[label] = set(hit.primaryid)
    ic_cases = set(reac[reac.pt.str.upper().str.contains("ISCH", na=False)
                        & reac.pt.str.upper().str.contains("COLITIS", na=False)].primaryid)
    # age in years
    demo["age_years"] = pd.to_numeric(demo.age, errors="coerce")
    conv = {"YR": 1.0, "YEAR": 1.0, "MON": 1/12, "WK": 1/52, "DY": 1/365, "HR": 1/8760, "DEC": 10.0}
    demo["mult"] = demo.age_cod.str.upper().map(conv)
    demo["age_years"] = demo.age_years * demo.mult
    return demo[["primaryid", "caseid", "caseversion", "age_years", "sex"]], matched, ic_cases


def ror(a, b, c, d):
    """ROR with 95% CI (normal approx on log), Haldane correction if any zero."""
    if min(a, b, c, d) == 0:
        a, b, c, d = a + .5, b + .5, c + .5, d + .5
    r = (a / b) / (c / d)
    se = np.sqrt(1/a + 1/b + 1/c + 1/d)
    return round(r, 2), round(np.exp(np.log(r) - 1.96*se), 2), round(np.exp(np.log(r) + 1.96*se), 2), int(a)


def main():
    demos, matched_all, ic_all = [], {k: set() for k in DRUG_PATTERNS}, set()
    for zp in ZIPS:
        demo, matched, ic = load_zip(zp)
        demos.append(demo)
        for k in matched_all: matched_all[k] |= matched[k]
        ic_all |= ic
        print("loaded", zp.split("/")[-1], len(demo), file=sys.stderr)
    demo = pd.concat(demos)
    demo["caseversion"] = pd.to_numeric(demo.caseversion, errors="coerce").fillna(1)
    demo = demo.sort_values("caseversion").drop_duplicates("caseid", keep="last")
    cases = set(demo.primaryid)
    for k in matched_all: matched_all[k] &= cases
    ic_all &= cases
    n = len(cases)
    print("unique cases:", n, "IC cases:", len(ic_all), file=sys.stderr)

    age_map = demo.set_index("primaryid").age_years
    out = {"n_cases": n, "n_ic": len(ic_all)}
    groups = dict(STIMULANTS)
    groups["any_stimulant"] = set().union(*[matched_all[k] for k in STIMULANTS])
    for scope_name, case_filter in [("all_ages", None), ("under_50", "u50")]:
        if case_filter == "u50":
            elig = set(age_map[age_map < 50].index)
        else:
            elig = cases
        res = {}
        ic = ic_all & elig
        for label, ids in groups.items():
            ids = ids & elig
            a = len(ids & ic); b = len(ids - ic)
            c = len(ic - ids); d = len(elig - ids - (ic - ids))
            res[label] = dict(zip(["ror", "lo", "hi", "a"], ror(a, b, c, d)),
                              n_exposed=len(ids), n_exposed_ic=a)
        out[scope_name] = res
    json.dump(out, open("/tmp/data/faers_stim_ic.json", "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
