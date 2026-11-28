# Public datasets for the Nov 27 AI-in-GI ideas (downloaded 28 Nov 2026)
Drive folder: https://drive.google.com/drive/folders/1ucKFdCoLnZRgRKah0qT6NLD6LAEMzVZJ (private to the owner).
Drive uploads cap at 25 MB per file, so big sources are subsets, converted or split. Numbering follows the 11-study evaluation PDF.

## aiidea04 and 10: NY DFS external appeals + WISeR
- ny_dfs_external_appeals_digestive_GI_metadata.csv: 6,812 closed external appeals with diagnosis "Digestive System/ Gastrointestinal" (4,295 upheld, 2,453 overturned, 64 overturned in part). Scraped from https://www.dfs.ny.gov/public-appeal/search (case pages https://www.dfs.ny.gov/public-appeals/case-number-<number>). About 33 of the 6,845 listed cases failed to load. The case pages hold metadata only (diagnosis, treatment category, plan, decision, appeal type, sex, age range, year, agent). They do NOT hold the clinical narrative or drug names, so building paired Crohn's/ustekinumab cases needs another source for the clinical facts. Check DFS terms before redistributing.
- wiser-provider-fact-sheet.pdf from https://www.cms.gov/priorities/innovation/files/wiser-provider-fact-sheet.pdf (check whether GI services are in PY1 before claiming relevance).

## aiidea01, 07, 12: WildChat subset
wildchat_shard0_gi_keyword_subset.jsonl.gz: 369 English conversations from shard 0 (of 14) of https://huggingface.co/datasets/allenai/WildChat-1M matching GI/liver/palliative keywords (colonoscopy, cirrhosis, Crohn, bowel, reflux, etc). Other shards: https://huggingface.co/datasets/allenai/WildChat-1M/tree/main/data (about 230 MB each). Not gated when checked.

## aiidea02: NHANES (alcohol, liver stiffness)
ALQ_L.xpt (alcohol use), LUX_L.xpt (liver elastography), DEMO_L.xpt (demographics), 2021-2023 cycle, from https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/. Merge on SEQN.

## aiidea03: AI-written text in biomedical literature
llm-excess-vocab-main.zip.part00/01: code and results from https://github.com/berenslab/llm-excess-vocab (35 MB zip split in two). Rejoin: cat llm-excess-vocab-main.zip.part* > llm-excess-vocab-main.zip

## aiidea06: bowel sounds
Seven recordings from https://figshare.com/articles/media/Bowel_sounds_signal/28595741 with annotation .txt files. The original WAVs are 67-217 MB, so I converted them to 16 kHz mono 48 kbps MP3. Re-download the WAVs from figshare for signal work. Two more clips from https://figshare.com/articles/media/Bowel_Sounds_Audio_Files/25772346 (physiological and inguinal hernia peristalsis). I did not check the licence or the class labels.

## Not pulled
- NSDUH 2024: https://www.samhsa.gov/data/data-we-collect/nsduh-national-survey-drug-use-and-health/datafiles/2024 (download needs a manual click; direct file links were refused)
- LMSYS-Chat-1M (needs a Hugging Face login and terms), Kaggle bowel-sounds set (needs a Kaggle login), CADe national colonoscopy volumes, TikTok/Meta researcher data (application needed), manometry images (no open set found).
