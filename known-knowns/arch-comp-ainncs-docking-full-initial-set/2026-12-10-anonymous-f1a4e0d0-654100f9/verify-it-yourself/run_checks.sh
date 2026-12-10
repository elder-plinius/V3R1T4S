#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Requires Python 3.9+ with numpy and mpmath (set PY or V3R1T4S_PYTHON to choose interpreter).
# Online mode (default): downloads the sha256-pinned model.onnx once from Kiguli/ARCH-COMP2026.
# Offline mode: set DOCKING_MODEL_ONNX to a local copy of model.onnx (sha256 cc46c45e...18368bf7).
# Set CROWN_METHOD=parallel for the faster (~2.0 min) parallel-slope CROWN check (default: asymmetric, ~2.7 min).
set -eu

PY="${PY:-${V3R1T4S_PYTHON:-python3}}"
METHOD="${CROWN_METHOD:-asymmetric}"
THREADS="${OMP_NUM_THREADS:-4}"
EXPECTED_SHA="cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7"
MODEL_URL="https://raw.githubusercontent.com/Kiguli/ARCH-COMP2026/d55dcc39f6496720adbf8ffdb7ff8c6e04bb8f26/benchmarks/Docking/model.onnx"

WORK=""
cleanup() {
  if [ -n "$WORK" ] && [ -d "$WORK" ]; then
    rm -rf "$WORK"
  fi
}
trap cleanup EXIT

MODEL="${DOCKING_MODEL_ONNX:-}"
if [ -z "$MODEL" ]; then
  WORK="$(mktemp -d)" || { echo "mktemp failed"; echo FAIL; exit 1; }
  MODEL="$WORK/model.onnx"
  "$PY" - "$MODEL_URL" "$MODEL" "$EXPECTED_SHA" <<'PYEOF' || { echo "model.onnx download failed"; echo FAIL; exit 1; }
import hashlib, sys, urllib.request
url, dst, want = sys.argv[1], sys.argv[2], sys.argv[3]
req = urllib.request.Request(url, headers={"User-Agent": "V3R1T4S-verify"})
data = urllib.request.urlopen(req, timeout=120).read()
got = hashlib.sha256(data).hexdigest()
if got != want:
    print(f"model.onnx sha256 mismatch: {got} != {want}")
    sys.exit(1)
with open(dst, "wb") as f:
    f.write(data)
PYEOF
fi

OMP_NUM_THREADS="$THREADS" "$PY" verify-it-yourself/verify_cert.py \
  --cert-dir object \
  --model "$MODEL" \
  --method "$METHOD"
