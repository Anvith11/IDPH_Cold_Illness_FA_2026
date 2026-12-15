# Analysis 2: complete cold-season evaluation

## Supported workflow

`notebooks/cold_season_evaluation.ipynb` is the canonical modeling notebook, recovered from the previously supplied `november_17th.ipynb`. It contains baseline fitting, optional 2026 extension, chronological development folds, the five-family controlled experiment, scope comparisons, and plotting. Its original source hash is recorded in `docs/source_inventory.json`. Do not run all older notebooks in sequence: their historical experiments are not prerequisites for this final notebook.

The only other retained notebook, `historical_panel_preparation.ipynb`, reconstructs and diagnoses the older 2017–2025 panel from authorized raw sources. It is optional when the complete 2026 panel is already available. Launch it from the repository root and provide the NCSA source directory. It preserves its historical validation/test design and must not be confused with the final October–March experiment.

## Run using the complete panel

Unpack the private input bundle in the repository root, or obtain the same authorized input independently. The expected file is:

`data/private/panels/idph_regional_daily_2017_2026.csv`

From the repository root:

```bash
python -m pip install -r requirements.txt
python scripts/validate_handoff.py --private
jupyter lab
```

Open `analysis_2_cold_season/notebooks/cold_season_evaluation.ipynb` and run top to bottom. The full notebook fits both earlier shared baselines and controlled experiments, so it can take several minutes. It writes fresh outputs below `run_outputs/baselines/` and `run_outputs/controlled/`, preserving the committed reference results.

For headless execution:

```bash
python -m jupyter nbconvert --to notebook --execute \
  analysis_2_cold_season/notebooks/cold_season_evaluation.ipynb \
  --ExecutePreprocessor.timeout=-1 --output executed_cold_season.ipynb \
  --output-dir run_outputs
```

Create `run_outputs` first if using nbconvert: `mkdir -p run_outputs`. Executed notebooks are ignored because their outputs may contain health data.

## Configuration

| Environment variable | Default / purpose |
|---|---|
| `IDPH_REPO_ROOT` | Repository root; inferred from current directory and parents in the final notebook |
| `IDPH_PANEL_PATH` | Complete private panel CSV; parquet is also accepted for loading |
| `IDPH_OUTPUT_DIR` | `run_outputs`, containing new baselines and controlled outputs |
| `IDPH_DATA_ROOT` | NCSA read-only project source root |
| `IDPH_LOOKUP_PATH` | `data/reference/county_to_idph_region_lookup.csv` |
| `IDPH_REBUILD_PANEL` | `0`; set `1` only to rebuild the 2026 extension from raw health/weather sources |
| `IDPH_OLD_PANEL_PATH` | Historical CSV needed only for the optional rebuild |
| `IDPH_RUN_CONTROLLED` | `1`; set `0` to explicitly skip expanded model fits |
| `IDPH_PREPARATION_OUTPUT` | Optional historical-preparation notebook output directory |

Example: `export IDPH_PANEL_PATH=/authorized/location/idph_regional_daily_2017_2026.csv`.

## Optional raw-source reconstruction

The final notebook's extension requires the earlier regional panel as CSV, the original county lookup, daily `essence/raw/2026/YYYY-MM-DD.csv` files, and `climate/metrics/climate_county_daily_2026.csv`. The default complete panel skips this stage. If rebuilding, first run the historical preparation notebook and set `IDPH_OLD_PANEL_PATH` to its exported CSV. Set `IDPH_PANEL_PATH` to a new private CSV destination so source inputs are preserved. Full raw-source replay requires NCSA access and has not been rerun for this organization-only handoff.

## Saved result families

- `results/baselines/new_shared_model_scores.csv`: earlier five-model baseline experiment, including Extra Trees MAE 1.884 and RF core features.
- `results/controlled/tables/`: final matched-feature model/scope scores, peak scores, development scores, selected parameters, and fit log. Controlled Extra Trees MAE is 1.916, not 1.884.
- `results/controlled/experiment_status.json`: saved original fitted-run metadata; it is historical evidence, not a claim that this repository checkout was just refitted.
- `results/figures/`: selected report figures. The notebook can regenerate the full diagnostics gallery.
- Private bundle: controlled/development and earlier-baseline daily predictions plus detailed eligibility tables for metric reconstruction.

Two earlier winters determine candidate selection. The main season is only scored after selection. A split system uses a separate five-region model plus the dedicated Westchester component. Compare shared and split systems on all 1,092 region-days, and dedicated Westchester on its 182 days. Never compare a Westchester-only pooled score directly with the six-region pooled score as though the cohorts matched.

## Verification performed for packaging

The code is syntax-checked and notebooks have no saved outputs. Saved metrics are reconstructed from private prediction files, development selections are checked, input coverage and targets are validated, and feature/lag cohort checks are run without refitting the full model grid. See `docs/handoff_validation.json` for exact results and limitations.
