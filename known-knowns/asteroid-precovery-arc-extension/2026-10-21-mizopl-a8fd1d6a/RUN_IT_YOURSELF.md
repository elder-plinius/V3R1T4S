# Run It Yourself — `2026-10-21-mizopl-a8fd1d6a` (`asteroid-precovery-arc-extension`: `2019 QT15`)

## 0. Environment Setup (`Python >= 3.12`, `NumPy`, and `SciPy`)

Requires `Python >= 3.12` (tested on **`Python 3.12.9`**; both pinned releases `numpy==2.6.0` and `scipy==1.18.1` require `Python >= 3.12`).

From a fresh shell (creating the virtual environment **outside** the package directory so the package tree stays clean), create an isolated `Python 3.12` virtual environment and install the pinned packages:

```sh
VENV_DIR="$(mktemp -d)"
python3.12 -m venv "$VENV_DIR"
. "$VENV_DIR/bin/activate"
python -m pip install --upgrade pip
python -m pip install numpy==2.6.0 scipy==1.18.1
```

## 1. Verification of Saved FITS Cutouts, Astrometry, N-Body Propagation, and Orbit Refit (`~7` seconds)

From the root of this package directory (with the virtual environment active, or passing `PYTHON=/path/to/python3`):

```sh
sh verify-it-yourself/run_checks.sh
```

- `verify-it-yourself/run_checks.sh` honors the active `python3` on `PATH` (or `$PYTHON`).
- The verifier (`verify-it-yourself/check_precovery_claim.py` & `verify-it-yourself/nbody_precovery.py`) automatically locates or downloads the public NASA/JPL DE421 planetary ephemeris (`https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de421.bsp`, `16,788,480` bytes, `sha256: a20a7139da04cbc462454634918e9a9ca69127044e2cc9d4f9c16e238d2deedc`; or NAIF mirror `https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/a_old_versions/de421.bsp`, `16,790,528` bytes, `sha256: 08b20db2ae22488650641c5a9033e5bfda4b1c4b440cfeaf20f621cfa18ecdb3`), halts immediately on any hash mismatch, extracts the 2009–2027 Chebyshev polynomial coefficients, and verifies `object/precovery_2019_QT15/`, ending with `PASS`.

## 2. Live Archival Re-Fetch & Bundle Rebuild into a Fresh Directory (`how-we-built-it/`)

To re-query JPL SBDB (`fetch_sbdb_full_cov`), the MPC `get-obs` API (`fetch_mpc_obs`), STScI Pan-STARRS DR2 (`ps1filenames.py` & `fitscut.cgi`), ESA Gaia DR3, MAST PS1 DR2 `MeanObject`, and IMCCE SkyBoT from scratch for `2019 QT15` using the bundled fetch helpers (`how-we-built-it/verify_ztf_precovery_bundle.py`):

```sh
python3 -B how-we-built-it/build_both_precovery_bundles.py --out-dir ./rebuild_2019_QT15
```

- Omitting `--out-dir` writes into a newly created temporary directory (`precovery_2019_QT15_rebuild_*`).
- `build_both_precovery_bundles.py` refuses to write inside `object/` and executes the SBDB and MPC fetches before creating any output files, so a network outage or failed first fetch leaves every original packaged file and checksum in `object/precovery_2019_QT15/` untouched.
