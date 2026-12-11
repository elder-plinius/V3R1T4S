#!/bin/sh
# Rebuild the object from the group and the seeded search. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C compiler and Python 3. Compiles the search program, writes the group file again and compares it with
# how-we-built-it/spec.txt, reruns the recorded search (random seed 6, 60000 steps) and compares the code it
# writes with the object byte for byte. Last line: PASS or FAIL.
set -u
H=how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
CC=${CC:-cc}
$CC -O2 -o "$T/orbit_ils" $H/orbit_ils.c || { echo "compile failed"; echo FAIL; exit 1; }
ok=1
python3 $H/transfam.py 10 4 5 390 235 "$T/specs" 1 --nu 2 > "$T/specs.lst" 2> "$T/specs.err"
cp "$T/specs/spec_b3-3_t3_u1111111010.txt" "$T/spec.txt"
if cmp -s "$T/spec.txt" $H/spec.txt; then echo "group file equals how-we-built-it/spec.txt"; else echo "group file differs from how-we-built-it/spec.txt"; ok=0; fi
ILS_ALG=3 ILS_STALL=8000 "$T/orbit_ils" $H/spec.txt 6 60000 "$T/code.txt" 245 > "$T/search.log" 2>&1
cat "$T/search.log"
times > "$T/times.txt"
set -- $(tail -n 1 "$T/times.txt" | tr 'ms' '  ')
echo "CPU seconds of all steps (user+system): $(echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}')"
if grep -v '^#' object/N-10-4-5-244words.txt | cmp -s - "$T/code.txt"; then
  echo "search output equals the object (without its first line), byte for byte"
else
  echo "search output differs from the object"; ok=0
fi
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
