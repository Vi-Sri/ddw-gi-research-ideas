# MIMIC-IV on BigQuery: access and querying

Owner setup status: BigQuery access granted to **srinivasvishal7@gmail.com** (Google account linked on the PhysioNet profile) on 1 Dec 2026. DUA signed and training complete. This doc is the how-to for querying MIMIC-IV v3.1 without downloading anything.

## What is available

In the pinned GCP project `physionet-data`:

- `physionet-data.mimiciv_v3_1_hosp` - hosp module (admissions, patients, labevents, prescriptions, diagnoses_icd, procedures_icd, emar, emar_detail, pharmacy, poe, poe_detail, microbiologyevents, omr, hcpcsevents, drgcodes, services, transfers, provider, d_labitems, d_icd_diagnoses, d_icd_procedures, d_hcpcs)
- `physionet-data.mimiciv_v3_1_icu` - icu module (icustays, chartevents, inputevents, outputevents, procedureevents, ingredientevents, datetimeevents, caregiver, d_items)
- `physionet-data.mimiciv_hosp` / `physionet-data.mimiciv_icu` - aliases, repointed to v3.1 on 25 Nov 2024 (per PhysioNet news, 12 Nov 2024)

Source: https://physionet.org/news/post/mimic-iv-v3-1-on-bigquery/

Derived concept tables (`mimiciv_derived` dataset: sofa, sepsis3, icustay_detail, etc.) exist for v2.x; check whether the derived dataset you need covers v3.1 before relying on it (the MIT-LCP mimic-code repo tracks this). Our cohort SQL in `code/mimic_sql/` builds cohorts from raw tables, so it works either way after dialect adaptation.

## Setup (one time, ~10 min)

1. PhysioNet: account profile already linked to srinivasvishal7@gmail.com; cloud access for MIMIC-IV already requested and granted (1 Dec 2026). If access lapses: physionet.org profile > "Cloud" > re-link Google, then MIMIC-IV page > "Files" > BigQuery > request access.
2. GCP project (queries must run in YOUR project, billing on your account; free tier covers 1 TB query + 10 GB storage per month):
   - Go to console.cloud.google.com with srinivasvishal7@gmail.com, create a project (e.g. `mimic-research`), note the project ID.
   - Enable the BigQuery API (console prompts on first use).
3. Pin the data: in BigQuery Studio > Explorer > "+ ADD" > "Star a project by name" > enter `physionet-data`. The `mimiciv_v3_1_hosp` / `mimiciv_v3_1_icu` datasets appear.
4. CLI (optional, for scripted runs):
   ```
   gcloud auth application-default login   # use srinivasvishal7@gmail.com
   gcloud config set project <your-project-id>
   ```

## Dialect: our SQL is PostgreSQL-flavored, BigQuery is StandardSQL

The SQL in `code/mimic_sql/` was written to run on either; adjust:

- Table names need project + backticks: `` `physionet-data.mimiciv_v3_1_icu.icustays` `` instead of `mimiciv_icu.icustays`
- `INTERVAL '72 hours'` -> `INTERVAL 72 HOUR`
- `ILIKE` -> `LOWER(col) LIKE` (BigQuery has no ILIKE)
- `col::text` casts -> `CAST(col AS STRING)`
- Date diff: `DATETIME_DIFF(a, b, HOUR)`

## Example queries (the cohorts we use)

Smoke test (counts by ICU type):

```sql
SELECT first_careunit, COUNT(*) AS stays
FROM `physionet-data.mimiciv_v3_1_icu.icustays`
GROUP BY first_careunit
ORDER BY stays DESC;
```

Idea 23 ACLF / comfort-measures feasibility (adapted from `code/mimic_sql/aclf_comfort_measures_feasibility.sql`; look up real code-status itemids first):

```sql
-- code status itemids
SELECT itemid, label FROM `physionet-data.mimiciv_v3_1_icu.d_items`
WHERE LOWER(label) LIKE '%code status%';

-- ICU stays alive and in ICU at 72 h, cirrhosis admission
WITH stays72 AS (
  SELECT i.stay_id, i.hadm_id, i.subject_id, i.intime, i.outtime
  FROM `physionet-data.mimiciv_v3_1_icu.icustays` i
  WHERE i.outtime >= DATETIME_ADD(i.intime, INTERVAL 72 HOUR)
),
cirrhosis AS (
  SELECT DISTINCT hadm_id FROM `physionet-data.mimiciv_v3_1_hosp.diagnoses_icd`
  WHERE (icd_version = 10 AND (icd_code LIKE 'K74%' OR icd_code LIKE 'K703%'))
     OR (icd_version = 9 AND icd_code LIKE '5715%')
),
cmo AS (
  SELECT c.stay_id, MIN(c.charttime) AS cmo_time
  FROM `physionet-data.mimiciv_v3_1_icu.chartevents` c
  WHERE c.itemid IN (/* code status itemids */ 0)
    AND LOWER(c.value) LIKE '%comfort%'
  GROUP BY c.stay_id
)
SELECT
  COUNT(*)                                        AS stays_72h_cirrhosis,
  COUNTIF(a.deathtime IS NOT NULL)                AS died_in_hospital,
  COUNT(cmo.stay_id)                              AS with_cmo_entry
FROM stays72 s
JOIN cirrhosis ci USING (hadm_id)
JOIN `physionet-data.mimiciv_v3_1_hosp.admissions` a USING (hadm_id)
LEFT JOIN cmo USING (stay_id);
```

chartevents is ~330 M rows: always filter by itemid + stay_id ranges, never scan it bare (cost control: dry-run or check bytes processed before running).

## Python access

```python
from google.cloud import bigquery
client = bigquery.client.Client(project="<your-project-id>")  # uses application-default credentials
df = client.query("SELECT * FROM `physionet-data.mimiciv_v3_1_icu.icustays` LIMIT 10").to_dataframe()
```

`pip install google-cloud-bigquery pandas-gbq`

## Rules (DUA, non-negotiable)

- Patient-level data stays in the cloud project or the private Drive mirror; never commit it to this repo, never post it.
- No re-identification attempts, no sharing access with non-credentialed people.
- Do not send MIMIC-IV-Note text (or any PHI) to external LLM APIs without a PhysioNet-compliant setup.
- Cite MIMIC-IV per the PhysioNet requirements in any abstract.

## Fallback: the Drive mirror

If BigQuery access breaks, the full v3.1 download (all 33 files, sha256-verified) is mirrored in the private Drive folder - see `docs/dataset-links.md` for the part list and rejoin commands.
