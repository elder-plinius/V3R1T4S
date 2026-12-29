# Run It Yourself — `nceas-disdat-presence-only-sdm-auc`

## 1. Fast Pure-Stdlib Verification (`< 1` second)

From this package folder:
```sh
sh verify-it-yourself/run_checks.sh
```
This verifies all 225 species ROC-AUCs directly from `verify-it-yourself/data/disdat_pa_eval_*.json.gz` and `object/disdat_225_species_auc.csv`, printing `PASS`.

## 2. Full Two-Stage Reproduction (Zero `test_pa` Reads During Prediction)

With `disdat` 1.1-0 `.rds` files placed in `./data/extdata` (requires `numpy`, `pandas`, `scipy`, `scikit-learn`, `pyreadr` from `how-we-built-it/requirements.txt`):

1. **Prediction stage** (runs identically even when all `*test_pa*.rds` files are withheld):
```sh
python3 how-we-built-it/solve_disdat_sdm.py --mode predict --extdata ./data/extdata --preds ./data/disdat_predictions.npz
```

2. **Scoring stage** (reads saved predictions and `*test_pa*.rds` only to compute AUCs):
```sh
python3 how-we-built-it/solve_disdat_sdm.py --mode score --extdata ./data/extdata --preds ./data/disdat_predictions.npz --out-csv ./data/disdat_225_species_auc.csv
```
