"""Idea 19: filter the CMS Part B 'by Provider and Service' file to GI IV iron.

Usage: python filter_gi_iv_iron.py INPUT.csv OUTPUT.csv --hcpcs J1439,J1437
HCPCS codes for IV iron products must be verified against the current CMS HCPCS file.
Column names (e.g. Rndrng_Prvdr_Type, HCPCS_Cd, Tot_Srvcs, Tot_Benes) follow recent
CMS layouts; check the header of the year you download.
"""
import csv, sys, argparse

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("dst")
    ap.add_argument("--hcpcs", required=True)
    ap.add_argument("--specialty", default="Gastroenterology")
    a = ap.parse_args()
    codes = set(a.hcpcs.split(","))
    n = 0
    with open(a.src, newline="", encoding="utf-8") as f, open(a.dst, "w", newline="", encoding="utf-8") as g:
        r = csv.DictReader(f)
        w = csv.DictWriter(g, fieldnames=r.fieldnames); w.writeheader()
        for row in r:
            if row.get("HCPCS_Cd") in codes and row.get("Rndrng_Prvdr_Type") == a.specialty:
                w.writerow(row); n += 1
    print(f"wrote {n} rows", file=sys.stderr)

if __name__ == "__main__":
    main()
