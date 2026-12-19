#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line PASS or FAIL)
# 1) integrity against SHA256SUMS; 2) for each of Pb_120, Al_123, Al_104, Al_130: sha256 of the object,
#    double and 45-digit Decimal energy and gradient, analytic double 3N x 3N Hessian (finite-difference
#    checked), min spacing, connectivity, margins below the CCD table row and below the bundled polished
#    posted structure, and the pair-distance comparison (distinct basin).
# optional: V3R1T4S_GLUE_AL_POINTS / V3R1T4S_GLUE_PB_POINTS = unpacked CCD point directories; adds the
#           10-file calibration per metal and polishes the posted structures.
#           V3R1T4S_GLUE_AL_TABLE / V3R1T4S_GLUE_PB_TABLE = copies of the CCD table pages; re-reads the rows.
cd "$(dirname "$0")/.." || exit 1
export PYTHONDONTWRITEBYTECODE=1
PY=${V3R1T4S_PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
if command -v sha256sum >/dev/null 2>&1; then H="sha256sum"; else H="shasum -a 256"; fi
grep -v ' SHA256SUMS$' SHA256SUMS | $H -c - >/dev/null 2>&1 || fail "SHA256SUMS mismatch"
echo "integrity: all files match SHA256SUMS"
out=$($PY verify-it-yourself/check_glue.py "$V3R1T4S_GLUE_AL_POINTS" "$V3R1T4S_GLUE_PB_POINTS" "$V3R1T4S_GLUE_AL_TABLE" "$V3R1T4S_GLUE_PB_TABLE" 2>&1)
rc=$?
echo "$out" | sed '$d'
[ "$rc" = "0" ] && [ "$(echo "$out" | tail -1)" = "PASS" ] || fail "object check failed"
echo PASS
