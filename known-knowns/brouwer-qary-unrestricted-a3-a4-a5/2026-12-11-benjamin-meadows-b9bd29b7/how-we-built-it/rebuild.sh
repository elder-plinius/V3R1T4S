#!/bin/sh
# Rebuild the object: rerun steps 1 to 4. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs g++ (the programs include <bits/stdc++.h> of the GNU C++ library) and Python 3 (standard library only).
# Works in a temporary folder that is removed at the end. Compiles the three programs, writes the three generator
# files again and compares them with the ones in how-we-built-it/, reruns the search of step 4, compares the file it
# writes with the object byte for byte, and writes the code again from how-we-built-it/coset_reps.txt without any
# search. Last line: PASS or FAIL.
set -u
P=$(pwd)
H="$P/how-we-built-it"
O="$P/object/A3-12-5-756words.txt"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
cd "$T" || { echo FAIL; exit 1; }
CXX=${CXX:-g++}
sha() { python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
for p in linhill randextend cayleyfixed2; do
  $CXX -O2 -o $p "$H"/$p.cpp || { echo "compile failed: $p"; echo FAIL; exit 1; }
done
ok=1
same() { if cmp -s "$1" "$H/$1"; then echo "$1 equals how-we-built-it/$1"; else echo "$1 differs from how-we-built-it/$1"; ok=0; fi; }
echo "== step 1: the linear [8,3,5] code C"
./linhill 8 3 5 404 300000 gen_C_8_3_5.txt powpen 20
same gen_C_8_3_5.txt
echo "== step 2: the linear [12,3,5] code D, C with four zero places put after it"
python3 "$H"/padzeros.py gen_C_8_3_5.txt gen_D_12_3_5.txt 4
same gen_D_12_3_5.txt
echo "== step 3: the linear [12,6,5] code S, D extended by three seeded coset representatives"
./randextend gen_D_12_3_5.txt 5 504 3 gen_S_12_6_5.txt
same gen_S_12_6_5.txt
echo "== step 4: tabu search for 28 pairwise compatible cosets of D, started from the 27 cosets of D in S"
./cayleyfixed2 gen_D_12_3_5.txt 5 1501 1000000 A3-12-5-756words.txt 28 gen_S_12_6_5.txt 100000 3 seed - 1
times > times.txt
set -- $(tail -n 1 times.txt | tr 'ms' '  ')
echo "CPU seconds of compiling and steps 1 to 4 (user+system): $(echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}')"
echo "step 4 code: $(grep -vc '^#' A3-12-5-756words.txt) words, sha256 of the file $(sha A3-12-5-756words.txt)"
if cmp -s A3-12-5-756words.txt "$O"; then
  echo "step 4 output equals object/A3-12-5-756words.txt, byte for byte"
else
  echo "step 4 output differs from object/A3-12-5-756words.txt"; ok=0
fi
echo "== the same code from its coset representatives, without search"
python3 "$H"/reps.py "$H"/gen_D_12_3_5.txt "$O" reps.txt
if cmp -s reps.txt "$H"/coset_reps.txt; then echo "coset representatives equal how-we-built-it/coset_reps.txt"; else echo "coset representatives differ from how-we-built-it/coset_reps.txt"; ok=0; fi
python3 "$H"/expand.py "$H"/gen_D_12_3_5.txt "$H"/coset_reps.txt expanded.txt
if grep -v '^#' "$O" | cmp -s - expanded.txt; then echo "code from coset representatives equals the object's 756 words (the file without its two lines starting with #)"; else echo "code from coset representatives differs from the object"; ok=0; fi
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
