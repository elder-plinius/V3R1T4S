#!/bin/sh
# Rebuild the object from the published 2688-word code. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs curl, a C++17 compiler and Python 3. Downloads one file and checks its sha256, expands it to 0/1 rows,
# compiles the extension program, runs it, and compares its output file with the object byte for byte.
# One core. Last line: PASS or FAIL.
set -u
H=how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
START_URL=https://aeb.win.tue.nl/codes/cwc/d8/i28.11
START_SHA=0cb72c84e49197be7e837c8ed884d0887c27090432d20cce14e910c20d4ec5a9
ROWS_SHA=a7c7c28c919f3a56b5f850e6e51844c76bc96eca65d73b506b1ffc39b8a89540
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
curl -sS -o "$T/i28.11" "$START_URL" || { echo "download failed"; echo FAIL; exit 1; }
got=$(sha "$T/i28.11")
echo "start file sha256 $got"
[ "$got" = "$START_SHA" ] || { echo "start file differs from the one used ($START_SHA)"; echo FAIL; exit 1; }
python3 $H/orbit_rows.py "$T/i28.11" 28 > "$T/start.txt" || { echo "expansion failed"; echo FAIL; exit 1; }
got=$(sha "$T/start.txt")
echo "start words: $(wc -l < "$T/start.txt" | tr -d ' '), sha256 $got"
[ "$got" = "$ROWS_SHA" ] || { echo "expanded start code differs ($ROWS_SHA)"; echo FAIL; exit 1; }
CXX=${CXX:-c++}
# -mpopcnt only makes the program faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
$CXX -O2 $ARCH -std=c++17 -o "$T/maxcheck" $H/maxcheck.cpp || { echo "compile failed"; echo FAIL; exit 1; }
( cd "$T" && ./maxcheck 28 8 11 start.txt out.txt --seed 1 ) 2>&1
times > "$T/times.txt"
set -- $(tail -n 1 "$T/times.txt" | tr 'ms' '  ')
echo "CPU seconds of all steps (user+system): $(echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}')"
if cmp -s object/A-28-8-11-3838words.txt "$T/out.txt"; then
  echo "output file equals the object, byte for byte"
  echo PASS
else
  echo "output differs from the object"
  echo FAIL
  exit 1
fi
