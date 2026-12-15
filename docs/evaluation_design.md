# Keep the two analyses and two Python result families distinct

| Design element | Analysis 1 (R) | Analysis 2 (Python) |
|---|---|---|
| Main question | Does weather or additional cold-snap history improve prediction? | How do model families and regional training scopes perform on a complete cold season? |
| Test windows | Retained rows in 2024, 2025, January–early April 2026 | October 1, 2025–March 31, 2026 |
| Coverage | 934, 1,008, 487 region-days | 1,092 region-days, 182 per region |
| Training | Earlier calendar years | Through September 30, 2025; earlier 2022/23 and 2023/24 winters select candidates |
| Weather timing | Described as same-day weather in supplied narrative | Observed prior-day weather by default |
| Learned families | Ridge, Random Forest, negative binomial | Ridge, Random Forest, Extra Trees, XGBoost, LightGBM |
| Evidence limitation | No R implementation or individual predictions supplied | Raw panel and saved predictions supplied; raw-source extraction not replayed for packaging |

The Python earlier baseline experiment includes Extra Trees MAE 1.884. The controlled matched-feature experiment includes Extra Trees MAE 1.916 and LightGBM RMSE 3.472. Their settings differ; preserve separate folders and labels. A previous report of 17.1% improvement belongs to the earlier Extra Trees configuration; the controlled Extra Trees improvement over persistence is about 15.6%.

The main season was already inspected during project reporting. Do not tune against it and subsequently describe it as an untouched evaluation. Future revisions need another prospective or untouched season. Daily plots are diagnostic evidence alongside metrics; visual overlap alone does not establish accuracy.

Westchester peak threshold is 23 observed visits from training; 51 main-season days meet it. Separately training Westchester slightly helps some families and worsens others. Bias, MAE, and RMSE answer different questions. Pooled R² also reflects between-region count differences and must not replace regional checks.

All Python default predictions are retrospective daily one-step predictions using observed lagged inputs. Actual publication/reporting latency remains unverified, so these are not validated operational warnings.
