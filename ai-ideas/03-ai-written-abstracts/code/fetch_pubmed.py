#!/usr/bin/env python3
"""Fetch abstracts from major GI/hepatology journals, 2015-2026, via NCBI E-utilities.

esearch gets all PMIDs per journal-year; we sample up to --cap PMIDs (seeded),
then efetch XML in batches and keep title + abstract + year + journal.
No API key: stays under 3 requests/second. Output: JSONL, one doc per line.
"""
import json
import random
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

JOURNALS = [
    "Gastroenterology", "Gut", "Gastrointest Endosc", "Clin Gastroenterol Hepatol",
    "Am J Gastroenterol", "Hepatology", "Endoscopy", "Aliment Pharmacol Ther",
    "J Crohns Colitis", "Inflamm Bowel Dis",
]
YEARS = list(range(2015, 2027))
BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(url, retries=4):
    for a in range(retries):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read()
        except Exception as e:
            wait = 2 ** a
            print(f"  retry {a+1} after {e}", file=sys.stderr, flush=True)
            time.sleep(wait)
    raise RuntimeError(f"failed {url}")


def esearch(journal, year):
    term = f'"{journal}"[jour] AND {year}[pdat] AND hasabstract[text]'
    url = (BASE + "esearch.fcgi?db=pubmed&retmax=200000&retmode=json&term="
           + urllib.parse.quote(term))
    data = json.loads(get(url))
    return data["esearchresult"].get("idlist", [])


def efetch(pmids):
    url = (BASE + "efetch.fcgi?db=pubmed&retmode=xml&id=" + ",".join(pmids))
    root = ET.fromstring(get(url))
    docs = []
    for art in root.iter("PubmedArticle"):
        try:
            med = art.find("MedlineCitation")
            pmid = med.findtext("PMID")
            a = med.find("Article")
            title = "".join(a.find("ArticleTitle").itertext()) if a.find("ArticleTitle") is not None else ""
            abst = " ".join("".join(x.itertext()) for x in a.findall("Abstract/AbstractText"))
            jour = a.findtext("Journal/Title") or ""
            year = a.findtext("Journal/JournalIssue/PubDate/Year") or \
                   a.findtext("Journal/JournalIssue/PubDate/MedlineDate") or ""
            if abst.strip():
                docs.append({"pmid": pmid, "journal": jour, "year": str(year)[:4],
                             "title": title.strip(), "abstract": abst.strip()})
        except Exception:
            continue
    return docs


def main(cap=200, out="/tmp/data/pubmed_gi.jsonl"):
    rng = random.Random(42)
    done = set()
    outp = Path(out)
    if outp.exists():
        with open(outp) as f:
            for line in f:
                d = json.loads(line)
                done.add((d["journal_src"], d["year_src"]))
    fo = open(outp, "a")
    for j in JOURNALS:
        for y in YEARS:
            if (j, str(y)) in done:
                continue
            ids = esearch(j, y)
            if len(ids) > cap:
                ids = rng.sample(ids, cap)
            n_docs = 0
            for i in range(0, len(ids), 200):
                for d in efetch(ids[i:i + 200]):
                    d["journal_src"] = j
                    d["year_src"] = str(y)
                    fo.write(json.dumps(d) + "\n")
                    n_docs += 1
                fo.flush()
                time.sleep(0.36)
            print(f"{j} {y}: {len(ids)} pmids -> {n_docs} abstracts", flush=True)
            time.sleep(0.36)
    fo.close()


if __name__ == "__main__":
    cap = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    main(cap)
