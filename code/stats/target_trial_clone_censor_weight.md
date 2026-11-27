# Clone-censor-weight outline (ideas 4, 10)

1. Define time zero as the moment eligibility is met (for idea 4, the first Hb result below the highest threshold).
2. Clone each patient into every strategy arm (thresholds 7, 8, 9).
3. Censor a clone when care deviates from its strategy (transfused above its threshold, or not transfused at or below it after a grace period).
4. Weight uncensored person-time by the inverse probability of remaining uncensored, modeled on time-varying covariates.
5. Estimate outcome risks with a weighted pooled logistic model; bootstrap CIs.
