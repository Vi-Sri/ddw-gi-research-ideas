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
Contents (everything split into 24 MB parts - `cat file.zip.part* > file.zip`
to rejoin): all 7 FAERS quarterly ASCII zips used (2023Q4-2025Q2); NHAMCS
ED files 2018-2022 + SAS layouts; SDUD Xifaxan extracts 2023-2025 (CSV);
Part D rifaximin 2024 prescriber extract (10,439 rows, CSV); WildChat-1M
(14 parquet shards, 141 parts); LMSYS-Chat-1M (6 parquets, 60 parts);
Kaggle bowel-sounds x2 (29 parts); NSDUH 2024 TSV + R bundles (4 parts);
NOAA nClimDiv statewide temp file; WONDER D76 cirrhosis extract;
MIMIC-IV v3.1 hosp + icu, all 33 files mirrored 1 Dec 2026
(mimic-iv-3.1/<relpath>, 24 MB parts where >24 MB - .partNN, .partNNN for
labevents/chartevents - every file sha256-verified against the PhysioNet
SHA256SUMS before upload; SHA256SUMS.txt included). See its README.md.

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
- Drive copy (private mirror folder, regenerated 1 Dec 2026):
  wonder_d76_cirrhosis_state_year_month_1999_2020.txt (10,311 rows, 51
  states; parse with ideas/15 code/build_panel.py parse_wonder_txt).

### NOAA nClimDiv (idea 15)
- Source: https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/statewide/mapping
  (statewide monthly mean temperature, division 002; anomaly vs 1999-2020
  climatology computed in-repo)
- Drive: climdiv-tmpccy-v1.0.0-20261105.gz now also copied into the mirror
  folder (original remains in the other Drive folder)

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
- MIRRORED to Drive (1 Dec 2026): all 14 parquet shards (3.2 GB) as
  wildchat-train-000NN-of-00014.parquet.partMM (141 parts). Rejoin per
  shard: `cat wildchat-train-00000-of-00014.parquet.part* > train-00000-of-00014.parquet`
- Drive also holds: wildchat_shard0_gi_keyword_subset.jsonl.gz (369
  GI/liver-keyword conversations from shard 0)

### LMSYS-Chat-1M (ai-01, ai-07)
- https://huggingface.co/datasets/lmsys/lmsys-chat-1m (gated: HF account +
  license-terms acceptance)
- Access completed 1 Dec 2026: HF account srinivasvishal (UCF email, login
  in the vault as "Hugging Face (UCF)"), email confirmed, terms accepted.
- MIRRORED to Drive (1 Dec 2026): all 6 parquets (1.49 GB) as
  lmsys-train-0000N-of-00006-<hash>.parquet.part00-09 (60 parts).
  Rejoin per shard: `cat 'lmsys-train-00000-of-00006-*.part'* > train-00000-of-00006-4feeb3f83346a0e9.parquet`
  (hashes per shard: 4feeb3f83346a0e9, 4030672591c2f478, 1779b7cec9462180,
  2fa862bfed56af1f, 18f4bdd50c103e71, fe1acc5d10a9f0e2)

### Kaggle bowel-sounds sets (ai-06)
- https://www.kaggle.com/datasets/robertnowak/bowel-sounds (138 MB, the
  canonical set, 700+ downloads) and
  https://www.kaggle.com/datasets/akjt007/bowel-sounds (568 MB) - both
  mirrored so either research direction is covered.
- Access completed 1 Dec 2026: Kaggle account srinivasvishal (UCF email,
  login in the vault as "Kaggle (UCF)"), email verified.
- MIRRORED to Drive (1 Dec 2026): kaggle-robertnowak-bowel-sounds.zip.part00-05
  and kaggle-akjt007-bowel-sounds.zip.part00-22 (29 parts total).
  Rejoin: `cat kaggle-robertnowak-bowel-sounds.zip.part* > robertnowak-bowel-sounds.zip`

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

- TikTok/Meta researcher data: application required
- MIMIC-IV (ideas 04, 12, 16, 17, 23): MIRRORED 1 Dec 2026.
  The owner's PhysioNet account (srinivasvishal7,
  srinivas.venkatanarayanan@ucf.edu) is credentialed (May 13, 2025),
  CITI "Data or Specimens Only Research" training is active, and the
  DUA 1.5.0 is signed for both MIMIC-IV v3.1 (May 15, 2025) and
  MIMIC-IV-Note v2.2 (May 26, 2026). Protected files verified at
  https://physionet.org/files/mimiciv/3.1/.
  Mirrored to Drive (owner's explicit request, 1 Dec 2026): full v3.1
  hosp + icu tree as mimic-iv-3.1/<relpath> (24 MB parts where >24 MB;
  small files unsplit; SHA256SUMS included, all 33 files sha256-verified
  before upload; 446 objects). BigQuery also available (schemas
  mimiciv_v3_1_hosp and mimiciv_v3_1_icu; BigQuery access granted to
  srinivasvishal7@gmail.com 1 Dec 2026; guide: docs/data-access/mimic-bigquery.md).
  Login is in the vault as "PhysioNet (UCF)".
- MIMIC-IV-Note v2.2 (idea 10, clinical-text LLM ideas): MIRRORED 1 Dec
  2026. All 5 files (discharge, radiology + detail files, LICENSE) as
  mimic-iv-note-2.2/<relpath> (24 MB parts where >24 MB; 83 objects,
  all sha256-verified before upload, SHA256SUMS included). Same DUA
  (signed May 26, 2026) and PhysioNet account.
- MIMIC-IV-ED v2.2 (idea 04, 17): NOT mirrored yet - the owner's DUA
  does not cover ED. He signs it at
  https://physionet.org/content/mimic-iv-ed/2.2/ (quick for an
  already-credentialed account), then it mirrors the same way.
- TriNetX, HCUP NIS/SID (https://hcup-us.ahrq.gov/, purchase), Premier/
  PINCAI, Vizient, NLST (https://cdas.cancer.gov/nlst/), T-MSIS
  (https://www.cms.gov/research-statistics-data-systems/cms-research-files,
  ResDAC request): all gated/contracted; named per-idea in each
  `ideas/*/datasets.md` as the source that could answer the question.

---

## Which ideas use which datasets

| Dataset | Ideas |
|---|---|
| FDA FAERS | 01, 02, 03, 06, 08, 09, 11 (signal work) |
| openFDA API | 02 (complement to FAERS zips) |
| NHAMCS ED microdata | 07 |
| CDC WONDER (D76/MCD) | 15 |
| NOAA nClimDiv | 15 |
| PRISM daily (definitive design) | 15 |
| CMS Part D Prescribers | 20, 22 |
| CMS Medicaid SDUD | 22 |
| CMS Part B National Summary / Physician & Other Practitioners | 19 |
| NY DFS external appeals metadata | ai-04 |
| CMS WISeR fact sheet | ai-04 (Aim 2 context), ai-10 |
| NHANES 2021-2023 | ai-02 |
| PubMed E-utilities corpus | ai-03 |
| WildChat-1M | ai-12, ai-01, ai-07 |
| LMSYS-Chat-1M | ai-01, ai-07 (second in-the-wild corpus) |
| Bowel sounds (figshare + Kaggle sets) | ai-06 |
| MIMIC-IV | 01, 04, 11, 12, 16, 17, 23 |
| MIMIC-IV-Note | 12, 16, 17 |
| MIMIC-IV-ED | 04, 17 |
| eICU-CRD | 04 |
| All of Us | 03 |
| OPTN / SRTR transplant data | 05 |
| TriNetX | 06, 08, 09 |
| VA VINCI | 09, 10 |
| Truveta | 10 |
| Premier / PINCAI | 11, 20, 21 |
| Vizient | 20 |
| HCUP NIS / NRD / NEDS / SID | 07, 18, 21 |
| CISNET colorectal model registry + SEER | 13 |
| NLST (NCI CDAS) | 14 |
| T-MSIS TAF | 22 |
| CLIF Consortium | 23 |
| TikTok/Meta researcher data | ai-09 (deepfake gastroenterologists) |
| NSDUH 2024 | no specific idea; general substance-use prevalence reference |
| Open manometry dataset (none exists) | ai-05 |
| HCUP NIS (2016-2022 trend) | 18 |

## Cannot be downloaded by Instinct (as of 1 Dec 2026)

Each entry: why not, and the owner's exact route.

- HCUP NIS/NRD/NEDS/SID (ideas 07, 18, 21): paid files, and the HCUP DUA
  must be signed by the owner personally. Route: purchase at
  https://www.hcup-us.ahrq.gov/tech_assist/centdist.jsp (NIS ~$500/year
  of data for academic users), sign the DUA online, download from the
  HCUP Central Distributor. Needs his explicit purchase approval.
- TriNetX (06, 08, 09): institutional subscription. Route: UCF College of
  Medicine / library data services; UCF researchers request an account
  through the institution's TriNetX liaison.
- VA VINCI (09, 10): VA employees/approved collaborators only. Route:
  needs a VA-affiliated co-investigator.
- Truveta (10): commercial data license. Route: truveta.com/research
  contact form.
- Premier / PINCAI (11, 20, 21) and Vizient (20): commercial hospital
  databases. Route: Premier Applied Sciences / Vizient research sales;
  sometimes available via institutional subscriptions.
- OPTN / SRTR (05): data request applications reviewed per project.
  Route: optn.transplant.hrsa.gov data request + SRTR request form,
  his name and project description.
- NLST imaging (14): NCI CDAS application with project proposal, his
  signature. Route: cdas.cancer.gov/nlst/ -> submit a project.
- T-MSIS TAF (22): ResDAC request, fees apply, his application and DUA.
  Route: resdac.org -> request CMS data.
- All of Us (03): researcher registration + identity verification +
  institutional agreement (UCF is a participating institution - check).
  Route: researchallofus.org/register with the UCF email.
- SEER (13): SEER limited-use data agreement (e-sign, usually fast).
  Route: seer.cancer.gov/data -> request access with institutional email.
- CLIF Consortium (23): consortium data-sharing application.
  Route: clif-icu.com contact.
- TikTok/Meta researcher data (ai-09): application-based researcher
  programs (TikTok Research API, Meta Content Library). Route: apply
  with the UCF email; institutional affiliation helps.
- Open manometry dataset (ai-05): none found anywhere public - this is
  why ai-05 is blocked. Route: none; would need a manometry lab
  collaboration.
- ERA5 reanalysis (15): free but needs a Copernicus CDS account and its
  license acceptance tied to that account. Route: register at
  cds.climate.copernicus.eu (can be created with the UCF email on
  request), then the committed download code works.
- NSDUH 2024 (ai-09): MIRRORED to Drive (1 Dec 2026) as
  nsduh-2024-tsv.zip.part00-01 and nsduh-2024-r.zip.part00-01 (rejoin
  with cat). Note: direct file URLs 403 without a browser User-Agent
  header - that, not a click-through, was the blocker.
- PubMed corpus (ai-03): not mirrored by design - fully reproducible
  from NCBI eutils via ai-ideas/03/code/fetch_pubmed.py.
