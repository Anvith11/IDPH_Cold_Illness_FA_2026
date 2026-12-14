# IDPH Cold Illness, Fall 2026

CHIME-in Illinois research on retrospective daily cold-illness ED visit prediction across Champaign, Marion, Metro East, Peoria, Rockford, and Westchester.

## Start here

1. Read [evaluation design](docs/evaluation_design.md) to distinguish the two analyses.
2. Follow [Analysis 2 instructions](analysis_2_cold_season/README.md) for the complete Python workflow.
3. Obtain authorized inputs described in [data/README.md](data/README.md). Health panels and daily prediction records are not distributed in this public repository.
4. Run `python scripts/validate_handoff.py` to check the committed artifacts; add `--private` to check locally supplied panels and prediction exports.

## Organization

| Location | Purpose |
|---|---|
| `analysis_1_weather/` | Iffat's R-analysis summary results and a recreated weather figure; actual R implementation is pending |
| `analysis_2_cold_season/notebooks/` | One historical panel-preparation notebook and one final cold-season evaluation notebook |
| `analysis_2_cold_season/results/baselines/` | Earlier five-model shared baseline reference |
| `analysis_2_cold_season/results/controlled/` | November 18 matched-feature model-family and scope comparison |
| `analysis_2_cold_season/results/figures/` | Three selected report figures, without duplicating the full diagnostics gallery |
| `data/reference/` | County-to-region mapping keys |
| `data/private/` | Ignored local panels, daily predictions, and historical input archive |
| `docs/` | Source inventory, data dictionary, provenance, and evaluation interpretation |
| `reports/` | Links to the joint report and presentation |
| `run_outputs/` | Ignored outputs from new executions |

## What the saved results establish

The main Python evaluation covers October 1, 2025–March 31, 2026: 1,092 region-days. Training stops September 30, 2025. Inputs are lagged observed health/weather values, so these are daily retrospective predictions, not a six-month forecast issued in September.

In the controlled shared comparison, Extra Trees has MAE 1.916 and LightGBM has RMSE 3.472. The earlier Extra Trees reference has MAE 1.884 under different settings. Keep these experiments separate. Dedicated Westchester training has small, inconsistent effects and does not consistently solve missed peaks.

Analysis 1 compares no-weather, weather, and cold-snap features on incomplete retained calendar-year cohorts. Its scores must not be directly ranked against Analysis 2. Warm-day weather missingness is a likely explanation proposed by Iffat, not a verified cause or established seasonal distribution.

## Setup

Python 3.11 or newer is recommended. Install the declared dependencies in a dedicated environment:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab
```

The requirements are a compatibility specification, not a recovered training-environment lock. The saved experiment metadata records XGBoost 3.4.1 and LightGBM 4.7.0. Other original package versions are not fully recovered. A new installation may produce slightly different fitted results.

## Contributions and handoff status

Anvith Mulpuri's supplied Python workflow and results were organized for this handoff. Iffat Noor supplied the Analysis 1 narrative and model-year score table; her actual R scripts and environment specification still need to be added by her. Connector-assisted organization commits document packaging work and do not replace the authors' research contribution narratives.

The source files remain unchanged outside this repository. Notebook outputs and execution metadata were removed, installation cells were replaced by `requirements.txt`, and path configuration was parameterized. Model algorithms, seeds, candidate grids, and recorded date windows were retained. See [source inventory](docs/source_inventory.json) for hashes, renamed files, omitted duplicates, and provenance.
