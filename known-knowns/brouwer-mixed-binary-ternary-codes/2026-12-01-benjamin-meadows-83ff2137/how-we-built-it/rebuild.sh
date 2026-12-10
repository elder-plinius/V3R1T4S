#!/bin/sh
# Rebuild the object from the coset list, and the coset list from the search. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C++17 compiler and Python 3. Compiles the search program, reruns the recorded search (random seed 2,
# target 56 cosets; a few seconds), compares its coset list with how-we-built-it/cosets.txt, expands the cosets into
# words and compares them with the object. Last line: PASS or FAIL.
set -u
H=how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
CXX=${CXX:-c++}
$CXX -O2 -std=c++17 -o "$T/coset_search" $H/coset_search.cpp || { echo "compile failed"; echo FAIL; exit 1; }
"$T/coset_search" --target 56 --seconds 600 --seed 2 --out "$T/cosets.txt" > "$T/search.log" 2>&1
grep -E '^(built|ARW final)' "$T/search.log"
grep -q '^SUCCESS' "$T/search.log" && echo "search reached the target size"
ok=1
if cmp -s "$T/cosets.txt" $H/cosets.txt; then
  echo "search output equals how-we-built-it/cosets.txt, byte for byte"
else
  echo "search output differs from how-we-built-it/cosets.txt"; ok=0
fi
python3 $H/expand_cosets.py $H/cosets.txt > "$T/words.txt" || ok=0
echo "expanded words: $(wc -l < "$T/words.txt" | tr -d ' ')"
if grep -v '^#' object/N-3-11-3-40824words.txt | cmp -s - "$T/words.txt"; then
  echo "expanded cosets equal the object (without its first line), byte for byte"
else
  echo "expanded cosets differ from the object"; ok=0
fi
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
