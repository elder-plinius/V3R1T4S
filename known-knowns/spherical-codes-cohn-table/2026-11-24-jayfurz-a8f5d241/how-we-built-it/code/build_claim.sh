#!/bin/sh
# build_claim.sh: build the result files of a p3 certificate for one row, from the posted coordinates.
# Usage: build_claim.sh OUTDIR d N DEGBOUND P1 P2 TRANSFORM
#   OUTDIR      folder to fill (result/, out/ are created inside; data/ and code/ must already be there)
#   DEGBOUND    degree bound of the lattice search
#   P1          decimals of c* the search may see
#   P2          decimals of c* saved and used for the holdout (P2 >= P1 + 1000)
#   TRANSFORM   none | eq | tan2 | a,b,e,f   (variable of the search, see code/algdep.py)
# Steps (each writes its output under OUTDIR/out/):
#   1 refine the posted coordinates to P2 decimals and export config.txt, contacts.txt, cosine.txt
#   2 lattice search in strict mode (sees only the first P1 decimals of c*), writes result/polynomial.txt
#   3 independent check (mpmath only); CHECK_FLAGS=--listed is for calibration rows whose polynomial the table lists
set -e
OUT=$1; d=$2; N=$3; D=$4; P1=$5; P2=$6; TR=$7
PY=${PYTHON:-python3}
mkdir -p "$OUT/result" "$OUT/out"
$PY "$OUT/code/refine.py" "$OUT/data/coordinates_${d}_${N}.txt" --digits "$P2" --out "$OUT/out/refine_${d}_${N}" --export "$OUT/result" 2>&1 | grep -v RuntimeWarning > "$OUT/out/step1_refine.txt"
$PY "$OUT/code/algdep.py" "$OUT/out/refine_${d}_${N}.json" --deg "$D" --p1 "$P1" --transform "$TR" --strict --quiet --out "$OUT/out/search_${d}_${N}.json" 2>&1 | grep -v RuntimeWarning > "$OUT/out/step2_search.txt"
$PY -c "
import json,sys
r=json.load(open('$OUT/out/search_${d}_${N}.json'))
open('$OUT/result/polynomial.txt','w').write(r['poly']+'\n')
print('degree %d; height has %d digits; decimals fed %d; log10 of an upper bound of |p(c*)| with c* cut to %d decimals: %.1f' % (r['degree'], r['height_digits'], r['digits_fed'], r['holdout_digits'], r['log10_at_holdout']))
" >> "$OUT/out/step2_search.txt"
set +e
$PY "$OUT/code/check_p3.py" --d "$d" --N "$N" --plain "$OUT/data/plain.txt" --index "$OUT/data/index.html" --posted "$OUT/data/coordinates_${d}_${N}.txt" --config "$OUT/result/config.txt" --contacts "$OUT/result/contacts.txt" --cosine "$OUT/result/cosine.txt" --poly "$OUT/result/polynomial.txt" $CHECK_FLAGS > "$OUT/out/step3_check_p3.txt" 2>&1
echo "check_p3 exit status $?" >> "$OUT/out/step3_check_p3.txt"
tail -n 1 "$OUT/out/step1_refine.txt" | cut -c1-160
tail -n 1 "$OUT/out/step2_search.txt"
tail -n 2 "$OUT/out/step3_check_p3.txt"
