#!/bin/sh
# calibrate.sh: run the same two tools (refine.py, then algdep.py --strict --transform eq) on three rows whose
# polynomial the table lists, and compare the result with the polynomial in data/plain.txt, character by character.
# Rows and parameters (degree bound, P1 = decimals the search sees, P2 = decimals refined):
#   (3,19): 78, 1500, 3000     (3,25): 92, 2200, 3700     (3,26): 104, 2600, 4100
# Usage: calibrate.sh CLAIMDIR      Output: CLAIMDIR/out/calib_<d>_<N>.json and one line per row.
# Exit status 0 iff all three are identical to the table.
C=$1
PY=${PYTHON:-python3}
mkdir -p "$C/out"
bad=0
for row in "3 19 78 1500 3000" "3 25 92 2200 3700" "3 26 104 2600 4100"; do
  set -- $row
  d=$1; N=$2; D=$3; P1=$4; P2=$5
  $PY "$C/code/refine.py" "$C/data/coordinates_${d}_${N}.txt" --digits "$P2" --out "$C/out/calib_refine_${d}_${N}" 2>&1 | grep -v RuntimeWarning > /dev/null
  $PY "$C/code/algdep.py" "$C/out/calib_refine_${d}_${N}.json" --deg "$D" --p1 "$P1" --transform eq --strict --quiet --out "$C/out/calib_${d}_${N}.json" 2>&1 | grep -v RuntimeWarning > /dev/null
  $PY -c "
import json,sys
r=json.load(open('$C/out/calib_${d}_${N}.json'))
tab=[l.strip().split(',',3)[3] for l in open('$C/data/plain.txt') if l.startswith('${d},${N},')][0]
same=(r.get('poly')==tab)
print('calibration (${d},${N}): degree bound ${D}, search saw ${P1} decimals; returned degree %s; identical to the polynomial in data/plain.txt: %s' % (r.get('degree'), same))
sys.exit(0 if same else 1)
" || bad=1
done
exit $bad
