#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line PASS or FAIL)
# 1) integrity against SHA256SUMS; 2) 40-digit Decimal energy and gradient, numpy Hessian, margin of object/mDzugutov_138.txt;
# optional: V3R1T4S_POSTED_138=<CCD mDzugutov/points/138> also polishes the posted file (numpy only).
cd "$(dirname "$0")/.." || exit 1
PY=${V3R1T4S_PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
if command -v sha256sum >/dev/null 2>&1; then H="sha256sum"; else H="shasum -a 256"; fi
grep -v ' SHA256SUMS$' SHA256SUMS | $H -c - >/dev/null 2>&1 || fail "SHA256SUMS mismatch"
echo "integrity: all files match SHA256SUMS"
if [ -n "$V3R1T4S_POSTED_138" ]; then
  out=$($PY verify-it-yourself/check_mdz138.py object/mDzugutov_138.txt "$V3R1T4S_POSTED_138")
else
  out=$($PY verify-it-yourself/check_mdz138.py object/mDzugutov_138.txt)
fi
rc=$?
echo "$out" | sed '$d'
[ "$rc" = "0" ] && [ "$(echo "$out" | tail -1)" = "PASS" ] || fail "object check failed"
echo PASS
