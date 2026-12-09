#!/bin/sh
# Rebuild the object from the AG(2,9) start code and the seeded search. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C compiler and Python 3. Builds the 89-word start code (how-we-built-it/w8starts.py) and checks its
# sha256, compiles the search program, replays the recorded tabu step (random seed 51) and compares the result
# with the object byte for byte. Last line: PASS or FAIL.
set -u
H=how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
CC=${CC:-cc}
echo "compiler: $($CC --version 2>&1 | head -n 1); $(python3 --version 2>&1); $(uname -sm)"
$CC -O2 -o "$T/ppsearch" $H/ppsearch.c || { echo "compile failed"; echo FAIL; exit 1; }
ok=1
python3 $H/w8starts.py ag29 75 1 "$T/start.txt" > /dev/null || { echo "start code script failed"; ok=0; }
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/start.txt")
echo "start code sha256 $S ($(wc -l < "$T/start.txt" | tr -d ' ') words)"
[ "$S" = 456c23faff803c5014f0cccf74228494600b598bf04db0d155b7b5961a403b8a ] || { echo "start code differs"; ok=0; }
( cd "$T" && ./ppsearch 75 8 --mode tabu --seed 51 --start start.txt --out best.txt --iters 12000000 --target 90 --scan 16 --tenure 10 --tenure-rand 10 --noise-permille 0 2>&1 )
times > "$T/times.txt"
set -- $(tail -n 1 "$T/times.txt" | tr 'ms' '  ')
echo "CPU seconds of all steps (user+system): $(echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}')"
if [ -f "$T/best.txt" ] && grep -v '^#' object/A-75-14-8-90words.txt | cmp -s - "$T/best.txt"; then
  echo "search output equals the object (without its first line), byte for byte"
else
  echo "search output differs from the object"; ok=0
fi
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
