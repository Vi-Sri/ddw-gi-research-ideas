# Data access guide: links, steps and ways to get the data

![Access routes](../figures/methods/data_access_routes.png)

Links were opened on 27 Nov 2026. Terms, prices and waits change, so confirm on the source page. Keep all patient-level data out of this repository.
Typical waits are estimates, not promises.

## 1. Public: download now

| Source | Ideas | Where to get it | How |
|---|---|---|---|
| FAERS quarterly files | 2 | [FDA quarterly data files page](https://www.fda.gov/drugs/fdas-adverse-event-reporting-system-faers/fda-adverse-event-reporting-system-faers-latest-quarterly-data-files) (FDA now labels it "AEMS") | Direct zips follow `https://fis.fda.gov/content/Exports/faers_ascii_YYYYqN.zip` (for example 2024q4 and 2025q2 resolve). Files are not cumulative. Dedup by CASEID |
| openFDA drug event API | 2 | [open.fda.gov/apis/drug/event](https://open.fda.gov/apis/drug/event/) | `https://api.fda.gov/drug/event.json?search=patient.drug.openfda.generic_name:secukinumab&count=patient.reaction.reactionmeddrapt.exact` returned data on 27 Nov 2026. Good for pilots, use quarterly files for the full analysis |
| CMS Part B by Provider and Service | 19 | [Dataset page](https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider-and-service) | One CSV per year, 2013-2024 listed as of 27 Nov 2026. 2024 CSV: [PHY_R26_P05_V10_D24_Prov_Svc.csv](https://data.cms.gov/sites/default/files/2026-05/b5ebab5a-f490-418a-9bce-4b9f31419356/PHY_R26_P05_V10_D24_Prov_Svc.csv). API (2024): `https://data.cms.gov/data-api/v1/dataset/335e5f35-eca6-482d-87b3-f99883e213e3/data?size=100&column=HCPCS_Cd&keyword=J1439`. Script: `code/data_access/download_public.sh` |
| CDC WONDER, Multiple Cause of Death | 15 | [wonder.cdc.gov/mcd.html](https://wonder.cdc.gov/mcd.html) | Web query form: accept terms, pick ICD-10 codes (K70, K74, K76.6 etc., verify), group by state and month. Counts under 10 are suppressed |
| NOAA nClimDiv (county monthly temperature) | 15 | [Landing page](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc:C00005), [file index](https://www.ncei.noaa.gov/monitoring-content/data/us/climdiv/monthly/current/) | County files `climdiv-tmpccy-v1.0.0-YYYYMMDD` (mean), `-tmaxcy-` (max), `-tmincy-` (min). Date stamp on 27 Nov 2026: 20261105. Script finds the current stamp |
| PRISM gridded climate | 15 | [prism.oregonstate.edu](https://prism.oregonstate.edu/) | Daily or monthly grids; aggregate to county |
| ERA5 | 15 | [CDS: ERA5 single levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels) | Free CDS account and API key; hourly grids from 1940 |
| Medicaid State Drug Utilization Data | 22 | [data.medicaid.gov (2023 example)](https://data.medicaid.gov/dataset/d890d3a9-6b00-43fd-8b31-fcba4c8e2909), [program page](https://www.medicaid.gov/medicaid/prescription-drugs/state-drug-utilization-data/index.html) | One file per year; filter product name to Xifaxan. Drug level only, no patient history |
| State Medicaid PDL and prior-auth criteria | 22 | Examples: [Oregon PA criteria guide](https://www.oregon.gov/oha/HSD/OHP/Tools/Oregon%20Medicaid%20PA%20Criteria%20Guide%20-%20June%201,%202026.pdf), [Montana PDL](https://medicaidprovider.mt.gov/docs/pharmacy/2026/January2026508CompliantBlackPDL.pdf), [North Carolina Xifaxan criteria](https://medicaid.ncdhhs.gov/documents/getinvolved/public-notices/public-comment-pa-criteria-xifaxan-v2/open), [Nebraska PDL](https://nebraska.fhsc.com/downloads/PDL/NE_PDL-20250501.pdf) | One document per state; save the PDF with its date. These four are samples, the other states need their own search |
| CISNET colorectal models (inputs for idea 13) | 13 | [Model registry](https://www.cisnet.cancer.gov/resources/model-registry/colorectal-models/) | Model profiles are public; running a model needs the model group's agreement |
| SEER incidence | 13 | [seer.cancer.gov/data](https://seer.cancer.gov/data/) | Free; requires a signed data-use agreement for the research files |
| CMS HCPCS codes (to confirm J-codes) | 19 | [HCPCS page](https://www.cms.gov/medicare/coding-billing/healthcare-common-procedure-system) | Check current IV iron J-codes before filtering |

## 2. Free but credentialed (days)

| Source | Ideas | Where | Steps |
|---|---|---|---|
| MIMIC-IV (v3.1 on PhysioNet) | 1, 4, 10, 11, 12, 16, 17, 23 | [physionet.org/content/mimiciv](https://physionet.org/content/mimiciv/) | PhysioNet account > CITI course ([instructions](https://physionet.org/about/citi-course/)) > upload certificate > sign DUA > request access > download or use the cloud route |
| MIMIC-IV-Note (v2.2) | 16, 17 | [physionet.org/content/mimic-iv-note](https://physionet.org/content/mimic-iv-note/) | Same credentialing. LLM use: no sending text to external APIs without a PhysioNet-compliant setup |
| MIMIC-IV-ED (v2.2) | 4, 17 | [physionet.org/content/mimic-iv-ed](https://physionet.org/content/mimic-iv-ed/) | Same credentialing |
| eICU-CRD (v2.0) | backup for 1, 4, 12, 23 | [physionet.org/content/eicu-crd](https://physionet.org/content/eicu-crd/) | Same credentialing |
| Open demos, no credentialing | any SQL or pipeline test | [MIMIC-IV demo](https://physionet.org/content/mimic-iv-demo/), [MIMIC-IV-ED demo](https://physionet.org/content/mimic-iv-ed-demo/), [eICU demo](https://physionet.org/content/eicu-crd-demo/) | Use to test the SQL in `code/mimic_sql/` before real access arrives. Demo is a small sample, not for results |
| CLIF Consortium | 23 (backup) | [clif-icu.com](https://clif-icu.com/), [data dictionary](https://clif-icu.com/data-dictionary/), [GitHub](https://github.com/Common-Longitudinal-ICU-data-Format/CLIF) | Common ICU data format; analysis runs at member sites. Ask the consortium about joining |

## 3. Apply or purchase (weeks)

| Source | Ideas | Where | Steps |
|---|---|---|---|
| HCUP NIS / NEDS / NRD | 7, 18, 21 | [HCUP databases](https://hcup-us.ahrq.gov/databases.jsp), [how to purchase](https://www.hcup-us.ahrq.gov/tech_assist/centdist.jsp), overviews: [NIS](https://www.hcup-us.ahrq.gov/nisoverview.jsp), [NEDS](https://www.hcup-us.ahrq.gov/nedsoverview.jsp) | Complete the HCUP data-use agreement training > purchase from the HCUP Central Distributor > receive files |
| NLST images and data | 14 | [NCI CDAS: NLST](https://cdas.cancer.gov/nlst/), [imaging info](https://cdas.cancer.gov/learn/nlst/images/) | Create CDAS account > submit project request > sign agreement > receive data (imaging is separate and large) |
| UNOS/OPTN data | 5 | [OPTN data request page](https://optn.transplant.hrsa.gov/data/view-data-reports/request-data/) | Submit a data request; STAR files carry listing labs |
| SRTR standard analysis files | 5 | [SRTR data requests](https://srtr.hrsa.gov/requesting-data/data-requests/), [about SAFs](https://srtr.hrsa.gov/requesting-data/about-srtr-standard-analysis-files-safs/) | SRTR aims to fulfil requests within 30 days of a finalized request; simple aggregate requests are free |
| All of Us Researcher Workbench | 3 | [Register](https://www.researchallofus.org/register/), [data access tiers](https://www.researchallofus.org/data-tools/data-access/) | Institutional agreement > register > training > Workbench |
| NVSS restricted-use files (county-month deaths) | 15 | [NCHS restricted-use data](https://www.cdc.gov/nchs/nvss/nvss-restricted-data.htm) | Apply through NCHS; use only if WONDER suppression blocks the design |
| T-MSIS Analytic Files (TAF) | 22 | [TAF page](https://www.medicaid.gov/medicaid/data-systems/macbis/medicaid-chip-research-files/transformed-medicaid-statistical-information-system-t-msis-analytic-files-taf/index.html) | Request through CMS/ResDAC; months and fees |
| MESA | 14 (backup) | [mesa-nhlbi.org](https://www.mesa-nhlbi.org/) | Ancillary-study or BioLINCC-style request; check current route |

## 4. License or collaborator

| Source | Ideas | Where | Route |
|---|---|---|---|
| TriNetX | 1, 4, 6, 8, 9 | [trinetx.com](https://trinetx.com/) | Via a member institution; ask the DDW mentor's department |
| Epic Cosmos / Epic Research | backup for several | [epicresearch.org](https://www.epicresearch.org/) | Via an Epic health system collaborator |
| Truveta | 10 | [truveta.com/research](https://www.truveta.com/research/) | Research access through the company or a member |
| Premier Healthcare Database | 11, 20, 21 | [Premier Applied Sciences](https://www.premierinc.com/newsroom/premier-applied-sciences) | License or collaborator |
| Vizient | 20 (backup) | [vizientinc.com](https://www.vizientinc.com/) | Institutional member access |
| Optum Clinformatics, MarketScan, Komodo | 3, 6, 7, 8, 9, 10 | Vendor sites (not verified here) | Institutional license |
| VA Corporate Data Warehouse | 9, 10, 11 | [VINCI](https://www.research.va.gov/programs/vinci/), [VA data primer](https://med.stanford.edu/content/dam/sm/s-spire/documents/VA_Data_Primer_2024_Graham.pdf) | VA investigator, approved protocol, VINCI workspace |

## If you have no access yet

1. Start the free credentialing now (PhysioNet CITI + DUA, All of Us registration, CDAS account). Waits overlap with design work.
2. Build and test code on the public demos and the public files (FAERS, CMS Part B, WONDER, nClimDiv). Ideas 2, 15 and 19 can run end to end on public data alone.
3. For licensed sources, ask a senior author, the GI division research office or the hospital informatics team which of TriNetX, Epic Cosmos, Premier or VA access already exists. One existing license can cover several ideas.
4. For aggregate-only needs (idea 22 drug counts), public State Drug Utilization Data is enough to start.

## Checklist before any request

- Write the exact variables needed (see `docs/dataset-properties.md`) so the request is narrow.
- Check whether the licence allows LLM use (ideas 16, 17).
- Check the small-cell suppression rule of the source.

## Drive copies of the public datasets (ideas 2, 15, 19)
Owner's Google Drive folder with a README: https://drive.google.com/drive/folders/1STo3UrfEqVGrnMyXz4XYpgnmDZYTmEe8
FAERS is split into 24 MB parts, NOAA is gzipped, CMS is an IV iron extract only (Drive upload cap is 25 MB per file).

AI-evaluation datasets (Nov 27 list): see [ai-evaluation-datasets-drive.md](ai-evaluation-datasets-drive.md)
