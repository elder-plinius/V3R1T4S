#!/bin/sh
set -eu
HERE="$(cd "$(dirname "$0")" && pwd)"
PKG="$(cd "$HERE/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
CNF_SHA="0584813f7baeb9c367517219dfb0f114e71ed68a519b5c44b79402e2d3b9083c"
check_sha() {
  EXPECTED="$1"; FILE="$2"; ACTUAL=$(shasum -a 256 "$FILE" | cut -d' ' -f1)
  [ "$ACTUAL" = "$EXPECTED" ] || { echo "sha256 mismatch for $FILE"; echo "FAIL"; exit 1; }
}
check_sha 96bb5e59d4d4c89a4774b0b56011261230a6f1505604f346f09009a95fc370ac "$PKG/object/n8_k89.cnf.gz"
check_sha bde6e1eede96772c07c8ce29fd18088863815bd043aa59a06f11f5838cf8a162 "$PKG/object/n8_k89.sol"
check_sha 0f974e0f2da207790cde20ace49ec807aa435ec59e6a3227caedae9df12a1766 "$PKG/object/n8_k89_cadical.log"
check_sha cf0a7752e7b4709bfcbd41aff2d27626620660224d5d4bda17e3a0b235b9d07f "$PKG/object/n8_k89_drat_trim.log"
python3 "$HERE/gen_cnf.py" 8 89 "$TMP/regen.cnf" || { echo "encoder error"; echo "FAIL"; exit 1; }
check_sha "$CNF_SHA" "$TMP/regen.cnf"
gunzip -c "$PKG/object/n8_k89.cnf.gz" > "$TMP/shipped.cnf" || { echo "shipped CNF gz corrupt"; echo "FAIL"; exit 1; }
check_sha "$CNF_SHA" "$TMP/shipped.cnf"
grep -q "s UNSATISFIABLE" "$PKG/object/n8_k89.sol" || { echo "witness lacks s UNSATISFIABLE"; echo "FAIL"; exit 1; }
grep -q "s VERIFIED" "$PKG/object/n8_k89_drat_trim.log" || { echo "drat-trim log lacks s VERIFIED"; echo "FAIL"; exit 1; }
echo "PASS: all four object files hash-verified; CNF regenerated deterministically (sha256 $CNF_SHA)"
