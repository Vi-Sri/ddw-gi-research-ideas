# ai-02 — Alcohol use and the recognition gap in liver disease (NHANES 2021-23)

**Status: analysis complete.**

## Draft abstract (DDW)

**Title:** Risky drinking is as common in Americans with elevated liver stiffness as without, and 4 in 5 high-risk drinkers with significant fibrosis risk have never been told they have liver disease: NHANES 2021-2023

**Background:** Alcohol-associated liver disease is rising, yet treatment and even recognition lag. Population data on drinking among people with objectively elevated liver stiffness are limited.

**Methods:** We analyzed NHANES August 2021-August 2023 participants aged 18+ with complete, reliable vibration-controlled transient elastography (>= 10 valid measurements, IQR/median < 30%; n=5,526). Elevated liver stiffness (LSM) was >= 8.0 kPa (significant fibrosis risk) and >= 10 kPa (advanced). Risky drinking was >= 4/5 drinks (F/M) at least weekly in the past year or an average of >= 3 drinks per drinking day. Recognition was a participant report of ever being told by a provider that they have a liver condition. Proportions were examination-weighted with bootstrap CIs.

**Results:** 11.7% (95% CI 10.8-12.7) of US adults had LSM >= 8 kPa and 39.7% had steatosis (CAP >= 274 dB/m). Risky drinking was equally common across stiffness bands: 27.6% with LSM < 8, 28.3% with 8-10, 29.0% with >= 10 kPa. Among risky drinkers, provider-told liver disease rose with stiffness but stayed rare: 2.8% (< 8 kPa), 11.9% (8-10) and 17.8% (>= 10 kPa). Overall, 84.5% of risky drinkers with LSM >= 8 kPa had never been told they had any liver condition.

**Conclusions:** Americans with elevated liver stiffness drink at the same risky levels as everyone else, and the overwhelming majority of high-risk drinkers with fibrosis-risk stiffness are unrecognized. Elastography-based case finding paired with alcohol brief intervention is a missed opportunity at population scale, and a natural target for AI-flagging in primary care workflows.

## Reproduce

Download ALQ_L, LUX_L, DEMO_L, MCQ_L .xpt from
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/ into /tmp/data, then
`python code/analyze_nhanes.py`. Caveat: bootstrap CIs, not full survey design variance.
