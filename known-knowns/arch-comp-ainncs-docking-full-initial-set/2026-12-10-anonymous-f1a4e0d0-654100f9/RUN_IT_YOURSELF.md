# Run It Yourself

All commands below are run from this package folder in a fresh shell.

## Requirements

- Python 3.9+ with `numpy` and `mpmath` (see `how-we-built-it/requirements.txt`).
- Set `V3R1T4S_PYTHON` (or `PY`) to choose the Python interpreter if `python3` does not have `numpy` and `mpmath`.

## 1. Verify the Certificate (Default: Asymmetric CROWN, ~2.7 min)

```sh
sh verify-it-yourself/run_checks.sh
```

- **Online mode (default):** downloads the pinned `model.onnx` once from `https://raw.githubusercontent.com/Kiguli/ARCH-COMP2026/d55dcc39f6496720adbf8ffdb7ff8c6e04bb8f26/benchmarks/Docking/model.onnx` into a temporary directory, verifies SHA-256 `cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7`, and verifies all `1,739,318` cells.
- **Offline mode:** point `DOCKING_MODEL_ONNX` at a local copy of `model.onnx`:

```sh
DOCKING_MODEL_ONNX=/path/to/model.onnx sh verify-it-yourself/run_checks.sh
```

- **Expected final lines:**

```text
Verified ALL 1730828 non-terminal + 8490 terminal = 1739318 cells!
  CROWN method: asymmetric
  Min U_cert slack (N(B) inside U_cert): +1.266003e-04
  Global max continuous-time g(t in [0,40]): -0.00193039 <= 0
  Elapsed: ~160 s
PASS
```

## 2. Optional: Verify with Parallel-Slope CROWN (~2.0 min)

```sh
CROWN_METHOD=parallel sh verify-it-yourself/run_checks.sh
```

Expected final lines:

```text
Verified ALL 1730828 non-terminal + 8490 terminal = 1739318 cells!
  CROWN method: parallel
  Min U_cert slack (N(B) inside U_cert): +1.265901e-04
  Global max continuous-time g(t in [0,40]): -0.00193039 <= 0
  Elapsed: ~120 s
PASS
```

## 3. Rebuild the Certificate from Scratch (~100 s)

Using a local copy of the pinned `model.onnx` (SHA-256 `cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7`):

```sh
OMP_NUM_THREADS=4 python3 how-we-built-it/build_cert.py --model model.onnx --out-dir rebuilt_cert
OMP_NUM_THREADS=4 python3 verify-it-yourself/verify_cert.py --cert-dir rebuilt_cert --model model.onnx --method asymmetric
```
