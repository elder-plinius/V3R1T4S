# Exact Build Commands (`nceas-disdat-presence-only-sdm-auc`)

1. Install pinned dependencies from `how-we-built-it/requirements.txt`.
2. Run prediction without any `test_pa` files present:
   ```sh
   python3 how-we-built-it/solve_disdat_sdm.py --mode predict --extdata ./data/extdata --preds ./data/disdat_predictions.npz
   ```
3. Restore `test_pa` files and score the saved prediction artifact:
   ```sh
   python3 how-we-built-it/solve_disdat_sdm.py --mode score --extdata ./data/extdata --preds ./data/disdat_predictions.npz --out-csv ./data/disdat_225_species_auc.csv
   ```
4. Verify standalone checker from package root:
   ```sh
   sh verify-it-yourself/run_checks.sh
   ```
