# Data locations

The public repository contains mapping keys and documentation. Working health panels, daily actual/predicted records, and historical input archives belong under ignored `data/private/` or in the authorized NCSA environment. The separately delivered private bundle uses repository-relative paths; unzip it at the repository root.

## Canonical panel

`data/private/panels/idph_regional_daily_2017_2026.csv`

- Source bytes are unchanged; SHA-256: `95468705665858811451378a13e886542cb24bc5447efb097ba0c3c14156fe27`.
- 20,262 rows, January 1, 2017–March 31, 2026, six regions.
- Exactly 1,092 unique region-days in October 2025–March 2026; no missing required target/weather values in that window.
- Its main-season targets exactly match all controlled prediction targets.

The uploaded `idph_regional_daily_2017_2025.parquet` matches the 19,722-row historical prefix on keys and numeric values within floating-point tolerance. It is omitted as a redundant input copy. The final panel is the default input.

## Other private material

- `legacy/`: earlier county and region caches with different feature columns. Their original names ended in `2017_2024`, but both actually extend through December 31, 2025. Filenames now reflect their verified date coverage; bytes are unchanged. They are not required for the final notebook.
- `reference/county_to_idph_region_lookup_full.csv`: original mapping including confidence diagnostics. The public reference retains only county key, FIPS, and region.
- `results/controlled/tables/`: one copy of daily controlled/development predictions and eligibility files.
- `results/baselines/`: earlier baseline daily predictions.
- `historical/CHIME_Midpoint_Results.zip`: historical input archive. Its required prediction and coverage members were checked. The final cold-season notebook does not depend on it; it is retained for the older audit's provenance.

## Authorized source access

The recorded source root is `/projects/illinois/ovcri/ncsa/cs2018/idph-ch-datasets/read_only`. The pipeline uses daily ESSENCE extracts, daily county climate metrics, and county/region mapping. Access is controlled outside this repository. This repository does not grant data redistribution rights. Missing outcomes must never be replaced with zero merely to satisfy coverage checks.
