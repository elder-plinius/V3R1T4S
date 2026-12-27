#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line PASS or FAIL)
# 1) integrity against SHA256SUMS; 2) 40-digit Decimal energy and gradient, analytic double Hessian,
#    margins of object/Fe_74.txt and of the bundled polished posted structure.
# optional: V3R1T4S_FS_FE_POINTS=<CCD FS_Fe points dir or points.tgz> adds the 10-file calibration and the
#           posted Fe_74 polish; V3R1T4S_FS_FE_TABLE=<CCD FS_Fe iron_fs.html> re-reads the table row.
cd "$(dirname "$0")/.." || exit 1
PY=${V3R1T4S_PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
if command -v sha256sum >/dev/null 2>&1; then H="sha256sum"; else H="shasum -a 256"; fi
grep -v ' SHA256SUMS$' SHA256SUMS | $H -c - >/dev/null 2>&1 || fail "SHA256SUMS mismatch"
echo "integrity: all files match SHA256SUMS"
out=$($PY verify-it-yourself/check_fe74.py object/Fe_74.txt "$V3R1T4S_FS_FE_POINTS" "$V3R1T4S_FS_FE_TABLE" 2>&1)
rc=$?
echo "$out" | sed '$d'
[ "$rc" = "0" ] && [ "$(echo "$out" | tail -1)" = "PASS" ] || fail "object check failed"
echo PASS
