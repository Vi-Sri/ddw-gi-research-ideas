"""NHAMCS ED 2018-2022: opioid use at DGBI-pain visits vs abdominal pain vs all other adult visits.

Downloads: https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHAMCS/ed<yyyy>.zip (2018-2022)
Layout: SAS input statements ed<yy>inp.txt (Dataset_Documentation/NHAMCS/sas/).
DGBI = any of DIAG1-5 starting K580/K589 (IBS), K30 (functional dyspepsia), K318 (gastroparesis).
Comparison = R10* abdominal pain without DGBI dx; all other adult visits.
Opioid = any of RX1CAT1-RX30CAT4 in Multum categories 060 (narcotic analgesics) or
191 (narcotic analgesic combinations). GPMED 1/3 = given in ED, 2/3 = Rx at discharge.
Weighted with PATWT. Analysis body: see analysis-note.md numbers (results/nhamcs_opioid.json).
"""
