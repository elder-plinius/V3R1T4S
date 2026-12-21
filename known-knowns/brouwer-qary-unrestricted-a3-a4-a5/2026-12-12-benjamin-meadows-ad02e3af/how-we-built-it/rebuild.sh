#!/bin/sh
# Rebuild the object: rerun steps 1 to 4. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C compiler and Python 3 with numpy. Works in a temporary folder that is removed at the end. Compiles the
# search program, writes the three generator files again and compares them with the ones in how-we-built-it/, reruns
# every step, compares the step 4 log with how-we-built-it/logs/step4-earlier-replay.log line for line and the final
# code with the object byte for byte, and writes the code again from how-we-built-it/coset_reps.txt without any search.
# Last line: PASS or FAIL.
set -u
P=$(pwd)
H="$P/how-we-built-it"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
cd "$T" || { echo FAIL; exit 1; }
CC=${CC:-cc}
unset KF_TT0 KF_TTR KF_TTF
sha() { python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
$CC -O2 -o caykf "$H"/caykf.c || { echo "compile failed"; echo FAIL; exit 1; }
ok=1
echo "== step 1: the linear [14,8,5] code A"
python3 "$H"/lingen.py 14 8 5 2 30000 "genA.txt"
if cmp -s "genA.txt" "$H"/gen_A_14_8_5.txt; then echo "generator equals how-we-built-it/gen_A_14_8_5.txt"; else echo "generator differs from how-we-built-it/gen_A_14_8_5.txt"; ok=0; fi
echo "== step 2: the linear [16,8,5] code 00A (two zero places in front of A)"
python3 "$H"/padzero.py "genA.txt" 2 "genA16.txt"
if cmp -s "genA16.txt" "$H"/gen_A16_16_8_5.txt; then echo "generator equals how-we-built-it/gen_A16_16_8_5.txt"; else echo "generator differs from how-we-built-it/gen_A16_16_8_5.txt"; ok=0; fi
echo "== step 3: the 3280 subcodes of dimension 7 of 00A; number 8 is H8"
python3 "$H"/hyp.py "genA16.txt" hyp h
if cmp -s "hyp/h_8.txt" "$H"/gen_H8_16_7_5.txt; then echo "generator number 8 equals how-we-built-it/gen_H8_16_7_5.txt"; else echo "generator number 8 differs from how-we-built-it/gen_H8_16_7_5.txt"; ok=0; fi
echo "== step 4: tabu search over the cosets of H8, started from H8 alone"
./caykf "hyp/h_8.txt" 5 1 50000 11 "step4raw.txt" - > "log4.txt"
if cmp -s "log4.txt" "$H"/logs/step4-earlier-replay.log; then echo "step 4 log equals how-we-built-it/logs/step4-earlier-replay.log, line for line"; else echo "step 4 log differs from how-we-built-it/logs/step4-earlier-replay.log"; ok=0; fi
head -n 2 "log4.txt"; echo "..."; tail -n 3 "log4.txt"
LC_ALL=C sort "step4raw.txt" > "step4.txt"
echo "step 4 code: $(wc -l < "step4.txt" | tr -d ' ') words, sha256 $(sha "step4.txt")"
times > "times.txt"
set -- $(tail -n 1 "times.txt" | tr 'ms' '  ')
echo "CPU seconds of all steps (user+system): $(echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}')"
if grep -v '^#' "$P"/object/A3-16-5-24057words.txt | cmp -s - "step4.txt"; then
  echo "step 4 output equals the object (without its first line), byte for byte"
else
  echo "step 4 output differs from the object"; ok=0
fi
echo "== the same code from its coset representatives, without search"
python3 "$H"/reps.py "$H"/gen_H8_16_7_5.txt "step4.txt" "reps.txt"
if cmp -s "reps.txt" "$H"/coset_reps.txt; then echo "coset representatives equal how-we-built-it/coset_reps.txt"; else echo "coset representatives differ"; ok=0; fi
python3 "$H"/expand.py "$H"/gen_H8_16_7_5.txt "$H"/coset_reps.txt "expanded.txt"
if grep -v '^#' "$P"/object/A3-16-5-24057words.txt | cmp -s - "expanded.txt"; then echo "code from coset representatives equals the object (without its first line)"; else echo "code from coset representatives differs from the object"; ok=0; fi
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
