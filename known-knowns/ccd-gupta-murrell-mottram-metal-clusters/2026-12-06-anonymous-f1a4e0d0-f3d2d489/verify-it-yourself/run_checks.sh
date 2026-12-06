#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line PASS or FAIL)
# 1) integrity against SHA256SUMS; 2) Decimal energy, gradient, margin and the double Hessian (numpy) of object/Zn107.txt;
# optional: V3R1T4S_POSTED_107=<CCD Gupta/Zn/points member 107> also polishes the posted file (needs scipy).
PY=${V3R1T4S_PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
if command -v sha256sum >/dev/null 2>&1; then H="sha256sum"; else H="shasum -a 256"; fi
grep -v ' SHA256SUMS$' SHA256SUMS | $H -c - >/dev/null 2>&1 || fail "SHA256SUMS mismatch"
echo "integrity: all files match SHA256SUMS"
out=$($PY verify-it-yourself/check_zn107.py object/Zn107.txt) ; echo "$out" | sed '$d'
[ "$(echo "$out" | tail -1)" = "PASS" ] || fail "object check failed"
echo PASS
