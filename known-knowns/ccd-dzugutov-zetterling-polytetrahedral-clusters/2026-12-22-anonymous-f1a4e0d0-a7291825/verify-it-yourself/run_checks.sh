#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh   (last line PASS or FAIL)
PY=${V3R1T4S_PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
if command -v sha256sum >/dev/null 2>&1; then H="sha256sum"; else H="shasum -a 256"; fi
grep -v ' SHA256SUMS$' SHA256SUMS | $H -c - >/dev/null 2>&1 || fail "SHA256SUMS mismatch"
echo "integrity: all files match SHA256SUMS"
T=$(sed -n 's/^table_value: //p' the-record-we-beat/TABLE.md)
"$PY" verify-it-yourself/check_mdz.py object/mdz_223.xyz "$T" || {
    status=$?
    echo FAIL
    exit "$status"
}
echo PASS
