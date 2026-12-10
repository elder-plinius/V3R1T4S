#!/bin/sh
# Rebuild the object: rerun steps 1 to 5. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C compiler and Python 3 with numpy. Works in a temporary folder that is removed at the end. Compiles the two
# search programs, writes the three generator files again and compares them with the ones in how-we-built-it/, reruns
# every step, checks the sha256 of the start code, compares the final code with the object byte for byte, and writes the
# code again from how-we-built-it/coset_reps.txt without any search. Last line: PASS or FAIL.
set -u
P=$(pwd)
H="$P/how-we-built-it"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
cd "$T" || { echo FAIL; exit 1; }
CC=${CC:-cc}
unset KF_TT0 KF_TTR KF_TTF
sha() { python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
$CC -O2 -o caytabu "$H"/caytabu.c || { echo "compile failed"; echo FAIL; exit 1; }
$CC -O2 -o caykf "$H"/caykf.c || { echo "compile failed"; echo FAIL; exit 1; }
ok=1
echo "== step 1: the linear [14,8,5] code A"
python3 "$H"/lingen.py 14 8 5 2 30000 "genA.txt"
if cmp -s "genA.txt" "$H"/gen_A_14_8_5.txt; then echo "generator equals how-we-built-it/gen_A_14_8_5.txt"; else echo "generator differs from how-we-built-it/gen_A_14_8_5.txt"; ok=0; fi
echo "== step 2: the linear [16,7,5] code D7"
python3 "$H"/mkD.py "genA.txt" 0 - 3 "genD7.txt"
if cmp -s "genD7.txt" "$H"/gen_D_16_7_5.txt; then echo "generator equals how-we-built-it/gen_D_16_7_5.txt"; else echo "generator differs from how-we-built-it/gen_D_16_7_5.txt"; ok=0; fi
echo "== step 3: start code, a union of cosets of D7"
./caytabu "genD7.txt" 5 1 200000 30 "step3raw.txt"
LC_ALL=C sort "step3raw.txt" > "step3.txt"
S=$(sha "step3.txt")
echo "step 3 code: $(wc -l < "step3.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = 5e970474847b71371660949c836dc3ce47011543a28b6579262c7507a580df54 ] || { echo "step 3 code differs from the recorded one"; ok=0; }
echo "== step 4: the linear [16,6,5] code D6z"
python3 "$H"/mkD.py "genA.txt" 0 4 3 "genD6z.txt"
if cmp -s "genD6z.txt" "$H"/gen_D_16_6_5_z7.txt; then echo "generator equals how-we-built-it/gen_D_16_6_5_z7.txt"; else echo "generator differs from how-we-built-it/gen_D_16_6_5_z7.txt"; ok=0; fi
echo "== step 5: tabu search over the cosets of D6z, from the step 3 code"
./caykf "genD6z.txt" 5 1 1000000 60 "step5raw.txt" "step3.txt" > "log5.txt"
if cmp -s "log5.txt" "$H"/logs/original-step5.log; then echo "step 5 log equals how-we-built-it/logs/original-step5.log, line for line"; else echo "step 5 log differs from how-we-built-it/logs/original-step5.log"; ok=0; fi
head -n 4 "log5.txt"; echo "..."; tail -n 1 "log5.txt"
LC_ALL=C sort "step5raw.txt" > "step5.txt"
echo "step 5 code: $(wc -l < "step5.txt" | tr -d ' ') words, sha256 $(sha "step5.txt")"
times > "times.txt"
set -- $(tail -n 1 "times.txt" | tr 'ms' '  ')
echo "CPU seconds of all steps (user+system): $(echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}')"
if grep -v '^#' "$P"/object/A3-16-5-23328words.txt | cmp -s - "step5.txt"; then
  echo "step 5 output equals the object (without its first line), byte for byte"
else
  echo "step 5 output differs from the object"; ok=0
fi
echo "== the same code from its coset representatives, without search"
python3 "$H"/reps.py "$H"/gen_D_16_6_5_z7.txt "step5.txt" "reps.txt"
if cmp -s "reps.txt" "$H"/coset_reps.txt; then echo "coset representatives equal how-we-built-it/coset_reps.txt"; else echo "coset representatives differ"; ok=0; fi
python3 "$H"/expand.py "$H"/gen_D_16_6_5_z7.txt "$H"/coset_reps.txt "expanded.txt"
if grep -v '^#' "$P"/object/A3-16-5-23328words.txt | cmp -s - "expanded.txt"; then echo "code from coset representatives equals the object (without its first line)"; else echo "code from coset representatives differs from the object"; ok=0; fi
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
