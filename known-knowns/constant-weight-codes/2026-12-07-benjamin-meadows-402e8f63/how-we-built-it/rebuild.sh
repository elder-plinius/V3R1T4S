#!/bin/sh
# Rebuild the object from the AG(2,9) start code and the seeded search. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C compiler and Python 3. Builds the 89-word start code (how-we-built-it/ag29_start.py) and checks its
# sha256, compiles the search program, replays the two recorded steps (exchange, then tabu with random seed 4) and
# compares the result with the object byte for byte. Last line: PASS or FAIL.
set -u
H=how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
CC=${CC:-cc}
$CC -O2 -DNW=2 -o "$T/cwcsearch" $H/cwcsearch.c || { echo "compile failed"; echo FAIL; exit 1; }
ok=1
python3 $H/ag29_start.py 76 4 "$T/start.txt"
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/start.txt")
echo "start code sha256 $S ($(wc -l < "$T/start.txt" | tr -d ' ') words)"
[ "$S" = c5c043372c88af09675dd4b827d2a8a5d720552aec25ce40a40b5c2a89556e50 ] || { echo "start code differs"; ok=0; }
( cd "$T" && ./cwcsearch 76 14 8 --mode exchange --seed 4 --start start.txt --out s2.txt 2>&1 )
( cd "$T" && ./cwcsearch 76 14 8 --mode tabu --seed 4 --start s2.txt --iters 50000000 --scan 16 --target 90 --log-every 1000000 --out best.txt 2>&1 )
times > "$T/times.txt"
set -- $(tail -n 1 "$T/times.txt" | tr 'ms' '  ')
echo "CPU seconds of all steps (user+system): $(echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}')"
if grep -v '^#' object/A-76-14-8-90words.txt | cmp -s - "$T/best.txt"; then
  echo "search output equals the object (without its first line), byte for byte"
else
  echo "search output differs from the object"; ok=0
fi
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
