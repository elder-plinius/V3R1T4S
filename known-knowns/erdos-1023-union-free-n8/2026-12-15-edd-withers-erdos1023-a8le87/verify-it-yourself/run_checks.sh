#!/bin/sh
# FAST INTEGRITY CHECK ONLY (does NOT replay the LRAT proof certificate).
# To run the strict full proof-replay check (which MUST FAIL if the proof
# is missing or truncated even when both logs are intact), run:
#   python3 verify-it-yourself/full_check.py <path/to/n8_k88.lrat.zst>
set -eu
HERE="$(cd "$(dirname "$0")" && pwd)"
PKG="$(cd "$HERE/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
CNF_SHA="8a88d32307539a593de10ff5845c9bcda09e62dab9acd111d2c33a5b92393d78"
check_sha() {
  EXPECTED="$1"; FILE="$2"; ACTUAL=$(shasum -a 256 "$FILE" | cut -d' ' -f1)
  [ "$ACTUAL" = "$EXPECTED" ] || { echo "sha256 mismatch for $FILE"; echo "FAIL"; exit 1; }
}
check_sha 7fb4f9511d078685269212432976a1b3951e14803a5c50ebb45cee9d4ac3b40a "$PKG/object/n8_k88.cnf.gz"
check_sha bde6e1eede96772c07c8ce29fd18088863815bd043aa59a06f11f5838cf8a162 "$PKG/object/n8_k88.sol"
check_sha 553fcd86c7c7c842b2eac9d00ce5f31a2fad25d2a97e208dbae54aadcea5ae95 "$PKG/object/n8_k88_cadical.log"
check_sha e0fa88dbf7ca51a29f07f7465370a2aeaee2618f8a745e9965d699c12aa2575e "$PKG/object/n8_k88_drat_trim.log"
python3 "$HERE/gen_cnf.py" 8 88 "$TMP/regen.cnf" || { echo "encoder error"; echo "FAIL"; exit 1; }
check_sha "$CNF_SHA" "$TMP/regen.cnf"
gunzip -c "$PKG/object/n8_k88.cnf.gz" > "$TMP/shipped.cnf" || { echo "shipped CNF gz corrupt"; echo "FAIL"; exit 1; }
check_sha "$CNF_SHA" "$TMP/shipped.cnf"
grep -q "s UNSATISFIABLE" "$PKG/object/n8_k88.sol" || { echo "witness lacks s UNSATISFIABLE"; echo "FAIL"; exit 1; }
grep -q "s VERIFIED" "$PKG/object/n8_k88_drat_trim.log" || { echo "drat-trim log lacks s VERIFIED"; echo "FAIL"; exit 1; }
echo "PASS (FAST INTEGRITY ONLY — CNF & logs verified; run full_check.py to replay LRAT proof)"
