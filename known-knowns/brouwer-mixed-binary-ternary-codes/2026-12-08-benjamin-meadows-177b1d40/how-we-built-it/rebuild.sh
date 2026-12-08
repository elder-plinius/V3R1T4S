#!/bin/sh
# Rebuild the object from the group files and the 2 steps of the seeded search. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C compiler and Python 3. Compiles the search program, writes the group files again and compares them with
# the ones in how-we-built-it/, reruns the recorded search and compares the code it writes with the object byte for
# byte. Last line: PASS or FAIL.
set -u
H=how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
CC=${CC:-cc}
$CC -O2 -o "$T/orbit_ils" $H/orbit_ils.c || { echo "compile failed"; echo FAIL; exit 1; }
ok=1
python3 $H/transfam_tw.py 3 11 7 288 108 "$T/specs" 1 > "$T/specs.lst" 2> "$T/specs.err"
cp "$T/specs/spec_b2_t10_w0123.txt" "$T/spec-step1.txt"
printf 'alph 2^3,3^11\nd 7\nmaxsize 288\nH 0\nend\n' > "$T/spec-step2.txt"
if cmp -s "$T/spec-step1.txt" $H/spec-step1.txt; then echo "group file equals how-we-built-it/spec-step1.txt"; else echo "group file differs from how-we-built-it/spec-step1.txt"; ok=0; fi
if cmp -s "$T/spec-step2.txt" $H/spec-step2.txt; then echo "group file equals how-we-built-it/spec-step2.txt"; else echo "group file differs from how-we-built-it/spec-step2.txt"; ok=0; fi
echo "== step 1"
ILS_ALG=3 ILS_STALL=8000 "$T/orbit_ils" $H/spec-step1.txt 32 40000 "$T/step1.txt" 109 > "$T/log1.txt" 2>&1
cat "$T/log1.txt"
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/step1.txt")
echo "step 1 code: $(wc -l < "$T/step1.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = 364a085f04eff4d0c44cc4e09ce482a958f18b336430a74c7010166f7edd837a ] || { echo "step 1 code differs from the recorded one"; ok=0; }
echo "== step 2"
ILS_INIT="$T/step1.txt" ILS_ALG=3 ILS_STALL=4000 "$T/orbit_ils" $H/spec-step2.txt 1 40000 "$T/code.txt" 109 > "$T/log2.txt" 2>&1
cat "$T/log2.txt"
times > "$T/times.txt"
set -- $(tail -n 1 "$T/times.txt" | tr 'ms' '  ')
echo "CPU seconds of all steps (user+system): $(echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}')"
if grep -v '^#' object/N-3-11-7-109words.txt | cmp -s - "$T/code.txt"; then
  echo "search output equals the object (without its first line), byte for byte"
else
  echo "search output differs from the object"; ok=0
fi
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
