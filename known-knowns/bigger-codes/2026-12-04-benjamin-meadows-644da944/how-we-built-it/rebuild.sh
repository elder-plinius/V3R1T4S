#!/bin/sh
# Rebuild the object from published data. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs curl, Python 3 and GCC (g++ with its standard library libstdc++; the programs include <bits/stdc++.h>).
# Last line: PASS or FAIL.
set -u
H=how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
CXX=${CXX:-g++}
fetch() {  # fetch URL FILE SHA256
  curl -sS -o "$T/$2" "$1" || { echo "download failed: $1"; echo FAIL; exit 1; }
  got=$(python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/$2")
  [ "$got" = "$3" ] || { echo "$1 differs from the file used (sha256 $3, got $got)"; echo FAIL; exit 1; }
  echo "fetched $1 (sha256 matches)"
}
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
fetch https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H a25.4.6.7800H b5884b82d8e59118c03d6f5e10d3e3487b1738687f38f877cfe377e13ec37a9e
python3 $H/parse_hfile.py "$T/a25.4.6.7800H" 25 6 "$T/start.txt" > /dev/null || { echo "decoding failed"; echo FAIL; exit 1; }
echo "start words: $(grep -c '^[01]' "$T/start.txt")"
$CXX -O2 -std=c++17 -o "$T/walk" $H/walk_d4_guided_replay.cpp || { echo "compile failed (needs g++ with libstdc++)"; echo FAIL; exit 1; }
# arguments: n w start_file output_prefix iterations seed start_time sample force2pct force3pct
"$T/walk" 25 6 "$T/start.txt" "$T/walk" 1696699 17 1796129326 220 12 1 > /dev/null 2> "$T/walk.log"
grep -c '^NEWBEST' "$T/walk.log" | sed 's/^/improvements logged: /'
last=$(grep '^NEWBEST' "$T/walk.log" | tail -n 1)
echo "last improvement: $last"
ok=1
[ "$last" = "NEWBEST 7891 tid 0 iter 1696699 sw1 223361 force 119484 refills 124847" ] || { echo "the run did not end as recorded"; ok=0; }
if [ "$ok" = 1 ] && cmp -s "$T/walk.best.txt" object/A-25-4-6-7891words.txt; then
  echo "output equals the object file byte for byte (sha256 $(sha "$T/walk.best.txt"))"
  echo PASS
else
  echo "output differs from the object"
  echo FAIL
  exit 1
fi
