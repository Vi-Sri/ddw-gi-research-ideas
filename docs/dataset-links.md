# Dataset links

Every dataset used or attempted, with its canonical public URL, the exact
access route that worked, and (where applicable) the owner's Google Drive
copy. Compiled 1 Dec 2026.

**Owner's Google Drive folder (private):**
https://drive.google.com/drive/folders/1ucKFdCoLnZRgRKah0qT6NLD6LAEMzVZJ
Contents are listed in `docs/data-access/ai-evaluation-datasets-drive.md`
(25 MB per-file upload cap, so large sources there are subsets or splits).

**New 1 Dec 2026 - bulk public-dataset mirror (subfolder `ddw-public-datasets`):**
https://drive.google.com/drive/folders/1kDLxu7Hc6PgDNfYzATPw3ZWqMVaolRCU
Contains: all 7 FAERS quarterly ASCII zips used (2023Q4-2025Q2, split into
24 MB parts - `cat file.zip.part* > file.zip` to rejoin); NHAMCS ED files
2018-2022 + SAS layouts; SDUD Xifaxan extracts 2023-2025 (CSV); Part D
rifaximin 2024 prescriber extract (10,439 rows, CSV). See its README.md.

---

## Used in completed analyses

### FDA FAERS (ideas 01, 02, 03, 06, 08, 09, 11)
- Source: https://fis.fda.gov/extensions/FPD-QDE-FAERS/FPD-QDE-FAERS.html
  (quarterly ASCII zips; 2023Q4-2025Q2 used here, 7 quarters)
- Format: zipped ASCII tables (DEMO, DRUG, REAC, INDI, OUTC, RPSR, THER).
  Extraction pipeline and dedup rules: HANDOFF.md, section "FAERS pipeline".

### NHAMCS ED microdata (idea 07)
- Source: https://www.cdc.gov/nchs/nhamcs/ (ED public-use files 2018-2022,
  fixed-width; SAS layouts `ed{yy}inp.txt` on the same pages)
- Opioid identification: Multum therapeutic categories 060/191 in the
  RX1CAT1-RX*CAT* variables (NOT drug-name matching).

### CDC WONDER (idea 15)
- Source: https://wonder.cdc.gov/ucd-icd10.html (dataset D76,
  underlying-cause, 1999-2020)
- Route that worked: the interactive form, grouped State x Year x Month,
  ICD-10 K70/K73/K74. The WONDER API refuses state-level grouping for D76;
  2005+ NVSS microdata strips geography.

### NOAA nClimDiv (idea 15)
- Source: https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/statewide/mapping
  (statewide monthly mean temperature, division 002; anomaly vs 1999-2020
  climatology computed in-repo)

### CMS Medicare Part D Prescribers by Provider and Drug (ideas 20, 22)
- Data API base: https://data.cms.gov/data-api/v1/dataset/{uuid}/data
  - 2024 file uuid `9552739e-3d05-4c1b-8eff-ecabf391e2e5`
  - 2023 file uuid `e54db557-cd82-4e91-a0fe-61aad5865d69`
- Server-side filters on Gnrc_Name/Brnd_Name work; paginate size=5000 +
  offset. Catalog page: https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers/medicare-part-d-prescribers-by-provider-and-drug

### CMS Medicaid SDUD (idea 22)
- Portal: https://data.medicaid.gov (State Drug Utilization Data)
- DKAN datastore query: /api/1/datastore/query/{uuid}/0 with
  conditions[0][property]/[value]/[operator] (the filter[field][value]
  form is silently ignored - see `ideas/22-rifaximin-medicaid-coverage-tips/code/pull_sdud.py`)
  - 2023 uuid `d890d3a9-6b00-43fd-8b31-fcba4c8e2909`
  - 2024 uuid `61729e5a-7aa8-448c-8903-ba3e0cd0ea3c`
  - 2025 uuid `158a1baa-5506-400a-8ec3-97756f0b0536`

### CMS Part B National Summary / Physician & Other Practitioners (idea 19)
- Portal: https://data.cms.gov (Part B National Summary Data File;
  Physician & Other Practitioners by Geography and Service), years
  2015-2024, same data.cms.gov API pattern.

### NY DFS external appeals (ai-04)
- Search portal: https://www.dfs.ny.gov/public-appeal/search
- Case pages: https://www.dfs.ny.gov/public-appeals/case-number-<number>
- Metadata only (no clinical narrative). Drive copy:
  ny_dfs_external_appeals_digestive_GI_metadata.csv (6,812 GI appeals).
  Check DFS redistribution terms before reposting raw rows; the repo
  carries aggregates only.

### NHANES 2021-2023 (ai-02)
- https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/
  Files used: ALQ_L.xpt (alcohol), LUX_L.xpt (elastography), DEMO_L.xpt.
  Merge on SEQN. Drive copies present.

### PubMed E-utilities (ai-03)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/ (esearch + efetch;
  journal-year sampling code in `ai-ideas/03-ai-written-abstracts/code/fetch_pubmed.py`)
- Excess-vocabulary marker list + reference implementation:
  https://github.com/berenslab/llm-excess-vocab (Drive: zip split in two,
  rejoin with `cat llm-excess-vocab-main.zip.part* > llm-excess-vocab-main.zip`)

### WildChat-1M (ai-12, and staged for ai-01/07)
- https://huggingface.co/datasets/allenai/WildChat-1M (14 data shards,
  ~230 MB each, public when checked)
- Drive copy: wildchat_shard0_gi_keyword_subset.jsonl.gz (369
  GI/liver-keyword conversations from shard 0)

### Bowel sounds (ai-06)
- https://figshare.com/articles/media/Bowel_sounds_signal/28595741
  (7 annotated recordings; WAVs 67-217 MB, Drive holds 16 kHz mono MP3
  conversions + annotation .txt)
- https://figshare.com/articles/media/Bowel_Sounds_Audio_Files/25772346
  (2 more clips; license/labels not verified)

### CMS WISeR model fact sheet (ai-04 Aim 2 context)
- https://www.cms.gov/priorities/innovation/files/wiser-provider-fact-sheet.pdf
  (Drive copy present; verify GI services are in PY1 before citing)

---

## Attempted, not pulled (access barriers)

- NSDUH 2024: https://www.samhsa.gov/data/data-we-collect/nsduh-national-survey-drug-use-and-health/datafiles/2024
  (download needs a manual click-through; direct file links refused)
- LMSYS-Chat-1M: Hugging Face login + terms required
- Kaggle bowel-sounds set: Kaggle login required
- TikTok/Meta researcher data: application required
- MIMIC-IV (ideas 04, 12, 16, 17, 23): ACCESS CONFIRMED (Dec 1, 2026).
  The owner's PhysioNet account (srinivasvishal7,
  srinivas.venkatanarayanan@ucf.edu) is credentialed (May 13, 2025),
  CITI "Data or Specimens Only Research" training is active, and the
  DUA 1.5.0 is signed for both MIMIC-IV v3.1 (May 15, 2025) and
  MIMIC-IV-Note v2.2 (May 26, 2026). Protected files verified at
  https://physionet.org/files/mimiciv/3.1/.
  Decision (owner, Dec 1, 2026): NO Drive mirror - use the BigQuery
  mirror instead (schemas mimiciv_v3_1_hosp and mimiciv_v3_1_icu;
  request access via the MIMIC-IV page's BigQuery section).
  ~10.6 GB compressed; a Drive copy would be ~450 x 24 MB parts.
  Login is in the vault as "PhysioNet (UCF)" if a bulk wget is ever
  wanted.
- TriNetX, HCUP NIS/SID (https://hcup-us.ahrq.gov/, purchase), Premier/
  PINCAI, Vizient, NLST (https://cdas.cancer.gov/nlst/), T-MSIS
  (https://www.cms.gov/research-statistics-data-systems/cms-research-files,
  ResDAC request): all gated/contracted; named per-idea in each
  `ideas/*/datasets.md` as the source that could answer the question.
