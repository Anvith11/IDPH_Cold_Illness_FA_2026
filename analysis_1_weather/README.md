# Analysis 1: weather and cold-snap comparisons

Owner: Iffat Noor. The actual R modeling script/notebook and package environment have not yet been supplied. `_RWelcome.rmd` was excluded because it is RStudio orientation material, not this analysis.

## Available evidence

- `results/R_model_year_results.csv`: 36 rows, covering 12 model/feature-set combinations in each of three test periods.
- `results/weather_comparison.png`: recreated from this score table for the joint report. It is not the original R plotting implementation.

The feature comparisons are Ridge, Random Forest, and negative binomial regression with no weather, weather, or weather plus cold-snap features. Baselines are regional mean, regional monthly mean, and yesterday's count. Each model-year comparison uses the same retained row count. The table supplies MAE, RMSE, peak MAE, peak bias, peak-day counts, and region-days scored, but no individual prediction records.

Calendar-year targets were evaluated chronologically, using earlier years for training. Scored region-days are 934 in 2024, 1,008 in 2025, and 487 in January–early April 2026. Full-year potential coverage is 2,196 in leap year 2024 and 2,190 in 2025; 2026 is an intentionally partial-year test with an unconfirmed exact endpoint. A wind-chill or other weather variable being missing on warm days is a likely explanation proposed by Iffat, not a checked mechanism or verified seasonal distribution.

## Remaining handoff

Iffat should add her own R code and dependency information, document same-day weather timing and source precedence, confirm the exact early-2026 endpoint, and provide date/region/field missingness diagnostics. No R implementation has been fabricated from the summary results.
