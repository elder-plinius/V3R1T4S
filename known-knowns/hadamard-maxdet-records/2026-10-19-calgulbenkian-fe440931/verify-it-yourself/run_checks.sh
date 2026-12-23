#!/bin/sh
_PKG=$(cd "$(dirname "$0")/.." && pwd)
if command -v shasum >/dev/null 2>&1; then _S="shasum -a 256"; else _S="sha256sum"; fi
( cd "$_PKG" && grep "  object/" SHA256SUMS > "${TMPDIR:-/tmp}/objsums.$$" && $_S -c "${TMPDIR:-/tmp}/objsums.$$" >/dev/null 2>&1 ) || { echo "object file sha256 MISMATCH against SHA256SUMS"; echo "FAIL"; exit 1; }
( cd "$_PKG" && grep '  the-record-we-beat/records.json$' SHA256SUMS > "${TMPDIR:-/tmp}/refsums.$$" && $_S -c "${TMPDIR:-/tmp}/refsums.$$" >/dev/null 2>&1 ); _R=$?; rm -f "${TMPDIR:-/tmp}/refsums.$$"
[ "$_R" -eq 0 ] || { echo "reference file the-record-we-beat/records.json sha256 MISMATCH against SHA256SUMS"; echo "FAIL"; exit 1; }
# Standalone check for object/M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt. Run from this folder: sh verify-it-yourself/run_checks.sh
set -u
HERE=$(cd "$(dirname "$0")/.." && pwd)
OBJ="$HERE/object/M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt"
CHK="$HERE/verify-it-yourself/check_det.py"
REC="$HERE/the-record-we-beat/records.json"
EXPECT=2162897555231082049798834993796033279114137960386362436200469570917630303164899
# Baselines the reference file must list, as NAME=VALUE: exactly one record whose source contains NAME and whose value is VALUE.
# The run fails if one is missing or its value is changed, if the list is empty, or if D is not above it.
REQ1="Orrick MaxDet archive=1.877483842E78"
REQ2="PR #155=2119202655125403624550373680790052808829003860176536932438843923020304438454497"
fail=0
if command -v sha256sum >/dev/null 2>&1; then SHA="sha256sum"; else SHA="shasum -a 256"; fi
exp_sha=$(tail -n 1 "$HERE/INDEX.csv" | awk -F, '{print $NF}')
got_sha=$($SHA "$OBJ" | cut -d' ' -f1)
if [ "$got_sha" = "$exp_sha" ]; then echo "sha256 matches INDEX.csv ($got_sha)"; else echo "sha256 MISMATCH (got $got_sha, expected $exp_sha)"; fail=1; fi
TMP=$(mktemp -d 2>/dev/null || mktemp -d -t v3check)
echo "== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records, required baselines"
python3 -I "$CHK" "$OBJ" "$EXPECT" "$REC" --require "$REQ1" --require "$REQ2" | tee "$TMP/out.json"
python3 -I -c "import json,sys; r=json.loads(open(sys.argv[1]).read().strip().splitlines()[-1]); ok=r['square'] and r['entries_plus_minus_one'] and r['three_methods_agree_on_abs_det'] and r['abs_det_divisible_by_2^(n-1)'] and r['D_equals_claimed'] and r['abs_det_le_Barba_bound']; rows=r['comparison_with_records']; above=len(rows)>0 and all(c['D_greater'] for c in rows); req=r['reference_records_well_formed'] is True and r['required_baselines_listed_and_exceeded'] is True; ok=bool(ok and above and req); print('checker verdict:', 'PASS' if ok else 'FAIL', '(D=%s, reference list not empty and D larger than every listed record=%s, required baselines listed and exceeded=%s)'%(r['D_normalised'], above, req)); sys.exit(0 if ok else 1)" "$TMP/out.json" || fail=1
echo "== negative control: one entry negated must NOT give the claimed determinant"
python3 -I "$CHK" "$OBJ" "$EXPECT" "$REC" --neg > "$TMP/neg.json"
if python3 -I -c "import json,sys; r=json.loads(open(sys.argv[1]).read().strip().splitlines()[-1]); sys.exit(0 if r.get('D_equals_claimed') is False else 1)" "$TMP/neg.json"; then echo "negative control rejected as expected (determinant differs)"; else echo "negative control NOT rejected"; fail=1; fi
rm -f "$TMP/out.json" "$TMP/neg.json"; rmdir "$TMP" 2>/dev/null
if [ "$fail" -eq 0 ]; then echo "ALL CHECKS PASS"; else echo "FAIL"; exit 1; fi
