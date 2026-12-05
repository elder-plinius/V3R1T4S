#!/bin/sh
# Standalone check for OEIS A089980 antidiagonal d = 79 (object/a089980_antidiag79.txt).
# Run from the package folder:
#   sh verify-it-yourself/run_checks.sh
# or with a previously downloaded copy of https://oeis.org/A089980/b089980.txt:
#   sh verify-it-yourself/run_checks.sh /path/to/b089980.txt
#   BFILE=/path/to/b089980.txt sh verify-it-yourself/run_checks.sh
set -u
HERE=$(cd "$(dirname "$0")/.." && pwd)
PY="/opt/homebrew/bin/python3"
[ -x "$PY" ] || PY="python3"
PYTHONDONTWRITEBYTECODE=1
export PYTHONDONTWRITEBYTECODE

OEIS_URL="https://oeis.org/A089980/b089980.txt"
OEIS_SHA256="a28e1a8df3a08cf6881981e6288a61b0bad260be40cbd4ca58d08d53fbef2e32"

TXT="$HERE/object/a089980_antidiag79.txt"
TSV="$HERE/object/a089980_antidiag79.tsv"
HS_RES="$HERE/object/residues_hs_mod.tsv"
FAR_RES="$HERE/object/residues_far.tsv"
IND="$HERE/object/antidiag79_indep_bigint.tsv"
CHK="$HERE/verify-it-yourself/check_a089980_ad79.py"

fail=0
for f in "$TXT" "$TSV" "$HS_RES" "$FAR_RES" "$IND" "$CHK"; do
  if [ ! -f "$f" ]; then echo "FAIL missing $f"; exit 1; fi
done

TMP=$(mktemp -d 2>/dev/null || mktemp -d -t v3check)
cleanup() {
  rm -rf "$TMP"
}
trap cleanup EXIT

if [ $# -ge 1 ] && [ -n "$1" ]; then
  BFILE="$1"
elif [ -n "${BFILE:-}" ]; then
  BFILE="$BFILE"
else
  BFILE="$TMP/b089980.txt"
  echo "== fetching $OEIS_URL =="
  "$PY" -c '
import sys, urllib.request
url, dst = sys.argv[1], sys.argv[2]
req = urllib.request.Request(url, headers={"User-Agent": "v3r1t4s-a089980-checker/1.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    data = r.read()
with open(dst, "wb") as f:
    f.write(data)
' "$OEIS_URL" "$BFILE" || {
    echo "FAIL could not fetch $OEIS_URL (pass a local copy via: sh verify-it-yourself/run_checks.sh /path/to/b089980.txt)"
    exit 1
  }
fi

if [ ! -f "$BFILE" ]; then
  echo "FAIL missing b-file at $BFILE"
  exit 1
fi

echo "== verifying SHA-256 of b089980.txt =="
"$PY" -c '
import hashlib, sys
path, exp = sys.argv[1], sys.argv[2]
got = hashlib.sha256(open(path, "rb").read()).hexdigest()
if got != exp:
    print(f"FAIL b089980.txt sha256 mismatch: got {got}, expected {exp}")
    sys.exit(1)
print(f"[OK] b089980.txt sha256 verified: {got}")
' "$BFILE" "$OEIS_SHA256" || exit 1

echo "== running check_a089980_ad79.py on object/ files =="
"$PY" "$CHK" "$BFILE" "$TXT" "$TSV" "$HS_RES" "$FAR_RES" "$IND" || fail=1

echo "== negative control: a corrupted copy must FAIL =="
sed '1s/3160 1/3160 2/' "$TXT" > "$TMP/bad.txt"
if "$PY" "$CHK" "$BFILE" "$TMP/bad.txt" "$TSV" "$HS_RES" "$FAR_RES" "$IND" >"$TMP/neg.txt" 2>&1; then
  echo "negative control NOT rejected"
  fail=1
else
  echo "negative control rejected as expected ($(tail -n 1 "$TMP/neg.txt"))"
fi

if [ "$fail" -eq 0 ]; then
  echo "ALL CHECKS PASS"
else
  echo "FAIL"
  exit 1
fi
