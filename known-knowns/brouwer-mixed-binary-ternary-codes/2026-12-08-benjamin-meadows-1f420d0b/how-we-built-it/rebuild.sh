#!/bin/sh
# Rebuild the object from the group files and the 4 steps of the seeded search. Run from the package folder:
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
python3 $H/mk_pslq.py 3 10 5 736 40 2 "$T/specs" 0 3 1 > "$T/specs.lst"
cp "$T/specs/spec_pgl9_o12_1-3-6_bs_32.txt" "$T/spec-step1.txt"
python3 $H/subgroups.py "$T/spec-step1.txt" 3 > "$T/spec-step2.txt"
python3 $H/subgroups.py "$T/spec-step2.txt" 1 > "$T/spec-step3.txt"
if cmp -s "$T/spec-step1.txt" $H/spec-step1.txt; then echo "group file equals how-we-built-it/spec-step1.txt"; else echo "group file differs from how-we-built-it/spec-step1.txt"; ok=0; fi
if cmp -s "$T/spec-step2.txt" $H/spec-step2.txt; then echo "group file equals how-we-built-it/spec-step2.txt"; else echo "group file differs from how-we-built-it/spec-step2.txt"; ok=0; fi
if cmp -s "$T/spec-step3.txt" $H/spec-step3.txt; then echo "group file equals how-we-built-it/spec-step3.txt"; else echo "group file differs from how-we-built-it/spec-step3.txt"; ok=0; fi
echo "== step 1"
ILS_ALG=3 ILS_STALL=4000 "$T/orbit_ils" $H/spec-step1.txt 1 8000 "$T/step1.txt" 737 > "$T/log1.txt" 2>&1
cat "$T/log1.txt"
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/step1.txt")
echo "step 1 code: $(wc -l < "$T/step1.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = 0beedddad12d9a403dcae9103eacc89ba0514030753eb2d9cc9394132c612e6d ] || { echo "step 1 code differs from the recorded one"; ok=0; }
echo "== step 2"
ILS_INIT="$T/step1.txt" ILS_ALG=3 ILS_STALL=4000 "$T/orbit_ils" $H/spec-step2.txt 1 40000 "$T/step2.txt" 1519 > "$T/log2.txt" 2>&1
cat "$T/log2.txt"
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/step2.txt")
echo "step 2 code: $(wc -l < "$T/step2.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = 77f8ab3b44d58495e10ce44146c67bb2e712ab050e422682bbce4767126bac8d ] || { echo "step 2 code differs from the recorded one"; ok=0; }
echo "== step 3"
ILS_INIT="$T/step2.txt" ILS_ALG=3 ILS_STALL=4000 "$T/orbit_ils" $H/spec-step3.txt 1 40000 "$T/step3.txt" 1519 > "$T/log3.txt" 2>&1
cat "$T/log3.txt"
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/step3.txt")
echo "step 3 code: $(wc -l < "$T/step3.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = c8a6977269b68eed35d49c8ab2f4894b521b9352709535f4ca4f0513c1e66dea ] || { echo "step 3 code differs from the recorded one"; ok=0; }
echo "== step 4"
ILS_INIT="$T/step3.txt" ILS_ALG=3 ILS_STALL=4000 "$T/orbit_ils" $H/spec-step3.txt 1 40000 "$T/code.txt" 1519 > "$T/log4.txt" 2>&1
cat "$T/log4.txt"
times > "$T/times.txt"
set -- $(tail -n 1 "$T/times.txt" | tr 'ms' '  ')
echo "CPU seconds of all steps (user+system): $(echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}')"
if grep -v '^#' object/N-3-10-5-767words.txt | cmp -s - "$T/code.txt"; then
  echo "search output equals the object (without its first line), byte for byte"
else
  echo "search output differs from the object"; ok=0
fi
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
