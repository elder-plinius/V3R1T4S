# Run It Yourself (`2026-10-20-mizopl-cfaa8987`)

## 1. Clean-Environment Verification of Saved Predictions & ONNX Models (`~1` second)

Both verification (§1) and the full scratch rebuild (§2) use a single **`Python 3.12–3.13`** environment (tested on **`Python 3.12.9`**; `scipy==1.16.3` and `onnxruntime==1.31.0` require `Python >= 3.11`, `xgboost==3.4.1` in §2 requires `Python >= 3.12`, and `numpy==2.2.6` ships wheels through `Python 3.13`).

1. From a fresh shell (creating the virtual environment **outside** the package directory so the package tree stays clean for `cp -R` and manifest checks), create an isolated `Python 3.12` virtual environment and install the pinned verification dependencies:
   ```sh
   VENV_DIR="$(mktemp -d)"
   python3.12 -m venv "$VENV_DIR"
   . "$VENV_DIR/bin/activate"
   python -m pip install --upgrade pip
   python -m pip install numpy==2.2.6 scipy==1.16.3 scikit-learn==1.7.2 onnxruntime==1.31.0
   ```
2. From the root of this package directory (with `"$VENV_DIR"` active, or passing an explicit `PYTHON=/path/to/python3` override), execute:
   ```sh
   sh verify-it-yourself/run_checks.sh
   ```
   `verify-it-yourself/run_checks.sh` honors the selected `python3` on `PATH` (or `$PYTHON`) and does not override an active virtual environment with `/opt/homebrew/bin/python3`.
3. The standalone verifier (`verify-it-yourself/check_jarvis_clss_package.py`, `13,726` bytes, `sha256: 0183cfe775ca0cc9d8a0f2fbfcc6c18944d31bff0d9e293f469b4ed189afadd3`) imports **zero contributor code**, verifies the SHA-256 digests of `object/jarvis_clss_results_manifest.json` (`sha256: cfaa8987d6f3c03197247f4b2695f24100ec166623b09ca71fc7c7238a194eed`), all per-material feature CSV shards (`object/features_*_part*.csv`), standard-operator ONNX models (`object/model_dft_3d_exfoliation_energy.onnx`, `14,286` bytes, and `object/model_tinnet_N_ead.onnx`, `3,612` bytes), two-column (`id,prediction`) test prediction CSVs, and 5-fold CV CSVs (`object/cv5_oof_*.csv`), audits disjoint `train`/`val`/`test` split hygiene, evaluates both ONNX graphs directly via `onnxruntime.InferenceSession` on the named graph inputs `{"X_eval": X_te, "X_support": X_tv}` to produce output `["prediction"]` and confirm agreement (`max |diff| < 1e-8`) with the submitted `id,prediction` CSVs, fetches the official NIST JARVIS-Leaderboard benchmark archives (`dft_3d_exfoliation_energy.json.zip`, `sha256: d7a3127002098c3da40292bee8d78de0e45ca42bef81adc73a07bc47e900a9a4`, and `tinnet_N_ead.json.zip`, `sha256: 14da9466b46ccd69aea116c6d6ef456da2c2cfe955b45b89105bb9f21acdfc49`) to verify exact split IDs and independently compute `sklearn.metrics.mean_absolute_error` and 1,000-sample bootstrap 90% CIs across seeds `0..9`, verifies the `p2` 5-fold CV paired superiority results and negative controls, and prints `PASS` on the final line.

## 2. Full From-Scratch Rebuild of Both Output Sets in a Scratch Copy (`~60` seconds)

Because `how-we-built-it/train_and_predict_jarvis_clss.py` writes directly into `object/`, always run the trainer inside a **scratch copy** so the packaged originals remain untouched:

1. In the same isolated `Python 3.12` virtual environment, install the pinned training/export dependencies:
   ```sh
   python -m pip install onnx==1.23.2 xgboost==3.4.1 jarvis-tools==2026.6.12
   ```
2. Copy the package to a fresh scratch directory and run the full training, 5-fold CV (`p2`), 400-permutation null control, ONNX export, and prediction rebuild for both `dft_3d_exfoliation_energy` and `tinnet_N_ead`:
   ```sh
   SCRATCH_DIR="$(mktemp -d)"
   cp -R . "$SCRATCH_DIR/pkg"
   (cd "$SCRATCH_DIR/pkg" && python3 -B how-we-built-it/train_and_predict_jarvis_clss.py)
   ```
3. Confirm that the original package directory was not modified:
   ```sh
   shasum -a 256 -c SHA256SUMS
   ```
   - The trainer fetches the official NIST JARVIS-Leaderboard benchmark splits (checked by SHA-256) and crystal structures via `jarvis-tools`, and writes both rebuilt output sets (`AI-SinglePropertyPrediction-exfoliation_energy-dft_3d-test-mae.csv`, `AI-SinglePropertyPrediction-ead-tinnet_N-test-mae.csv`, `cv5_oof_*.csv`, `features_*_part*.csv`, `model_*.onnx`, and `jarvis_clss_results_manifest.json`) strictly inside `$SCRATCH_DIR/pkg/object/`.
   - Under the pinned dependencies above, the scratch rebuild reproduces `tinnet_N_ead` Test MAE `0.068908 eV` (`max |diff| = 0.0` matched by ID) and `dft_3d_exfoliation_energy` Test MAE `28.194232 meV/atom` (within `0.0017 meV/atom` of the saved `28.195924 meV/atom` due to upstream `jarvis-tools` `dft_3d` snapshot / unsorted JSON key order, well inside the `-31.04%` margin vs `40.887 meV/atom`).
