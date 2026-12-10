#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# 1) integrity: every file listed in SHA256SUMS matches. 2) the manifest's energy beats every recorded row and the
# published RNN value by the bank margin. 3) if V3R1T4S_MPS_TAR points at the 0.36 GB archive (not in git; see
# object/MANIFEST.txt) and V3R1T4S_PYTHON at a Python with block2 0.5.4, its sha256 must match and an exact
# contraction of <H> (SU(2) MPOs built three ways) must reproduce the manifest energy to 1e-8. Last line: PASS or FAIL.
PY=${V3R1T4S_PYTHON:-python3}
fail() { echo "$1"; echo FAIL; exit 1; }
if command -v sha256sum >/dev/null 2>&1; then H="sha256sum"; else H="shasum -a 256"; fi
grep -v ' SHA256SUMS$' SHA256SUMS | $H -c - >/dev/null 2>&1 || fail "SHA256SUMS mismatch"
echo "integrity: all files match SHA256SUMS"
python3 verify-it-yourself/check_manifest.py object/MANIFEST.txt the-record-we-beat/TABLE.md || fail "manifest check failed"
if [ -n "$V3R1T4S_MPS_TAR" ] && [ -f "$V3R1T4S_MPS_TAR" ]; then
  want=$(sed -n 's/^sha256: //p' object/MANIFEST.txt)
  got=$($H "$V3R1T4S_MPS_TAR" | cut -c1-64)
  [ "$want" = "$got" ] || fail "archive sha256 $got does not match manifest $want"
  echo "archive sha256 matches"
  T=$(mktemp -d) || fail "no temp dir"
  tar -xf "$V3R1T4S_MPS_TAR" -C "$T" || fail "cannot unpack archive"
  out=$($PY verify-it-yourself/check_energy.py "$T/mps" CLEAN_M800 diag 4) || { rm -rf "$T"; fail "energy check crashed"; }
  rm -rf "$T"
  echo "$out"
  python3 verify-it-yourself/check_manifest.py object/MANIFEST.txt the-record-we-beat/TABLE.md --energy-output "$out" || fail "re-evaluated energy does not match"
  echo "full check: state re-evaluated"
else
  echo "note: V3R1T4S_MPS_TAR not set, so the 0.36 GB state was not re-evaluated (integrity and margin checks only)"
fi
echo PASS
