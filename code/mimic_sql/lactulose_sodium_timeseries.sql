-- Idea 1: sodium measurements after first lactulose dose in cirrhosis + HE admissions.
-- NOT RUN. HE codes: ICD-10 K76.82 (verify), ICD-9 572.2. Lactulose in mimiciv_hosp.prescriptions / emar.
WITH he AS (
  SELECT DISTINCT hadm_id FROM mimiciv_hosp.diagnoses_icd
  WHERE (icd_version=10 AND icd_code='K7682') OR (icd_version=9 AND icd_code='5722')
),
lac AS (
  SELECT hadm_id, MIN(starttime) AS first_lactulose
  FROM mimiciv_hosp.prescriptions
  WHERE drug ILIKE '%lactulose%'
  GROUP BY hadm_id
)
SELECT lac.hadm_id, le.charttime, le.valuenum AS sodium,
       EXTRACT(EPOCH FROM (le.charttime - lac.first_lactulose))/3600 AS hours_since_lactulose
FROM he
JOIN lac USING (hadm_id)
JOIN mimiciv_hosp.labevents le ON le.hadm_id = lac.hadm_id
JOIN mimiciv_hosp.d_labitems d ON d.itemid = le.itemid AND d.label ILIKE 'sodium%'
WHERE le.charttime >= lac.first_lactulose
ORDER BY lac.hadm_id, le.charttime;
