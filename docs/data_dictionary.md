# Data dictionary

## Primary regional panel

| Field | Meaning |
|---|---|
| `date_clean` | Calendar date, one row per region per date |
| `idph_region` | One of the six IDPH region labels |
| `cold_illness_visits` | Observed daily qualifying ED visit count; zero is a valid covered-day count |
| `2m_temperature_mean/min/max` | Regional unweighted county mean of the corresponding daily temperature metric |
| `wind_chill_hours_below_0/32` | Regional unweighted county mean of daily threshold-hour metrics |
| `wbgt_mean/min/max` | Regional unweighted county mean of daily WBGT metrics |

Temperature/WBGT units and threshold conventions must be confirmed against the source climate dictionary before interpretation or conversion; filenames alone are not a unit specification. The repository retains recorded values unchanged.

## Derived features

Core baselines use prior-day/prior-week visits plus calendar terms and lagged weather as defined in the notebook. History adds visit lags 2, 3, 14, preceding 7/14/28-day means, seven-day variability, and annual cyclic terms. The controlled comparison uses the same history/weather/calendar features across all learned model families. Every health/weather lag is computed within region after calendar completion.

## Results

`MAE` and `RMSE` are in visits per region-day; lower is better. `mean_error` is predicted minus observed (negative means underprediction). `R2` is undefined for constant targets and is missing in that case. `macro_region_MAE` averages regional MAEs. `rows_scored` is the row count for that score. `architecture` identifies shared, dedicated Westchester, split-system, or baseline predictions. A `POOLED` row for Westchester-only contains only Westchester, not all six regions.

Iffat's summary table instead uses `peak_bias`, `peak_MAE`, `peak_days`, and `region_days_scored`; these must not be confused with all-day bias or error. The public county lookup contains 102 rows. A prior narrative mentioned 103 matched county-like labels; this is not a verified count of distinct Illinois counties and should not replace the supplied lookup's count.
