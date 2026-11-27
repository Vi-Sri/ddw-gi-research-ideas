-- Idea 23 feasibility counts on MIMIC-IV (BigQuery or PostgreSQL; adjust schema names).
-- NOT RUN: item IDs below must be looked up in mimiciv_icu.d_items before use.
-- Step 1: ICU stays alive and still in the ICU at 72 h.
WITH stays72 AS (
  SELECT i.stay_id, i.hadm_id, i.subject_id, i.intime, i.outtime
  FROM mimiciv_icu.icustays i
  WHERE i.outtime >= i.intime + INTERVAL '72 hours'
),
-- Step 2: cirrhosis admissions (ICD-10 K74.x, K70.3x, K76.6/K76.7 etc.; verify list, also ICD-9 571.5).
cirrhosis AS (
  SELECT DISTINCT hadm_id FROM mimiciv_hosp.diagnoses_icd
  WHERE (icd_version = 10 AND (icd_code LIKE 'K74%' OR icd_code LIKE 'K703%'))
     OR (icd_version = 9 AND icd_code LIKE '5715%')
),
-- Step 3: comfort-measures-only entries. Find code-status itemids with:
--   SELECT itemid,label FROM mimiciv_icu.d_items WHERE label ILIKE '%code status%';
cmo AS (
  SELECT c.stay_id, MIN(c.charttime) AS cmo_time
  FROM mimiciv_icu.chartevents c
  WHERE c.itemid IN (/* code status itemids */ 0)
    AND c.value ILIKE '%comfort%'
  GROUP BY c.stay_id
)
SELECT
  COUNT(*)                                             AS stays_72h_cirrhosis,
  COUNT(*) FILTER (WHERE a.deathtime IS NOT NULL)      AS died_in_hospital,
  COUNT(cmo.stay_id)                                   AS with_cmo_entry
FROM stays72 s
JOIN cirrhosis ci USING (hadm_id)
JOIN mimiciv_hosp.admissions a USING (hadm_id)
LEFT JOIN cmo USING (stay_id);
-- Next: require ventilation (procedureevents), vasopressors (inputevents) or dialysis at 72 h,
-- exclude CMO before 72 h, then build the ACLF organ-failure definition from labs and support.
