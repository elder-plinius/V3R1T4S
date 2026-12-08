#!/bin/sh
# Rebuild the object from the group file and the seeded search. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C compiler and Python 3. Compiles the search program, writes the group file again and compares it with
# the one in how-we-built-it/, reruns the recorded search and compares the code it writes with the object byte for
# byte. Last line: PASS or FAIL.
set -u
H=how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
CC=${CC:-cc}
$CC -O2 -o "$T/orbit_ils" $H/orbit_ils.c || { echo "compile failed"; echo FAIL; exit 1; }
ok=1
python3 $H/transfam_tw.py 9 4 4 768 573 "$T/specs" 1 --nu 2 --tt 1 > "$T/specs.lst" 2> "$T/specs.err"
cp "$T/specs/spec_b4-4_t2-2_w123.txt" "$T/spec.txt"
if cmp -s "$T/spec.txt" $H/spec.txt; then echo "group file equals how-we-built-it/spec.txt"; else echo "group file differs from how-we-built-it/spec.txt"; ok=0; fi
echo "== search"
ILS_ALG=3 ILS_STALL=4000 "$T/orbit_ils" $H/spec.txt 1 20000 "$T/code.txt" 574 > "$T/log1.txt" 2>&1
cat "$T/log1.txt"
times > "$T/times.txt"
set -- $(tail -n 1 "$T/times.txt" | tr 'ms' '  ')
echo "CPU seconds of all steps (user+system): $(echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}')"
if grep -v '^#' object/N-9-4-4-576words.txt | cmp -s - "$T/code.txt"; then
  echo "search output equals the object (without its first line), byte for byte"
else
  echo "search output differs from the object"; ok=0
fi
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
