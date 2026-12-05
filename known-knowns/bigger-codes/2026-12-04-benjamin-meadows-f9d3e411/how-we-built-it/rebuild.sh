#!/bin/sh
# Rebuild the object from published data. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs curl, Python 3 and GCC (g++ with its standard library libstdc++; the programs include <bits/stdc++.h> and std::shuffle differs between standard libraries).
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
P=https://aeb.win.tue.nl/codes/partitions
mkdir -p "$T/partitions/part10.3" "$T/partitions/part10.5" "$T/partitions/part12.4" "$T/partitions/part12.6"
fetch $P/part10.3/a.pk partitions/part10.3/a.pk 3cd5c57010157ee5a4a09082586f1fa7ea03a2471e9ba8a1a316531a9dd2d166
fetch $P/part10.5/a.pk partitions/part10.5/a.pk c3a387c619dcebba85ee6b65b8a9625c93268bbd08cde4f278d58ab0d6a0a405
fetch $P/part12.4/by.pk partitions/part12.4/by.pk a370052d089efc2748fd3821e85cf19d7ce224fe2619184b67cdd45814e396e1
fetch $P/part12.6/e.pk partitions/part12.6/e.pk 20b5cdc516cd380f4487e2b40dd54c50a72a11da4700e88951bac86b7c3ef4ae
# stage 1: the 8338-word partition product (the file the stage-2 search read)
PARTITIONS_DIR="$T/partitions" python3 $H/construct_product.py "$T/prod22_7.txt" > /dev/null || { echo "construction failed"; echo FAIL; exit 1; }
s1=$(sha "$T/prod22_7.txt"); echo "stage 1 output sha256 $s1"
[ "$s1" = 02b8acf9106bce1929e11bed3f0884fe5d359dc4cc833b4cea81437ba44891a0 ] || { echo "stage 1 output differs from the recorded start file"; echo FAIL; exit 1; }
$CXX -O2 -std=c++17 -o "$T/ils" $H/ils_d4_replay.cpp || { echo "compile failed (needs g++ with libstdc++)"; echo FAIL; exit 1; }
$CXX -O2 -std=c++17 -o "$T/fs" $H/fixedsize_d4b_replay.cpp || { echo "compile failed (needs g++ with libstdc++)"; echo FAIL; exit 1; }
# stage 2: iterated local search, 5773 iterations; arguments: n w start_file output_prefix iterations start_time perturb
"$T/ils" 22 7 "$T/prod22_7.txt" "$T/ils" 5773 1795845506 8 > /dev/null 2> "$T/ils.log"
last=$(grep '^newbest' "$T/ils.log" | tail -n 1); echo "stage 2 last improvement: $last"
[ "$last" = "newbest 8347 thread 0 iter 5773" ] || { echo "stage 2 did not end as recorded"; echo FAIL; exit 1; }
s2=$(sha "$T/ils.best.txt"); echo "stage 2 output sha256 $s2"
[ "$s2" = bd8e4cccd358ddbc3892f8f407aa5531d5d80c399a059801d208140d659bc3c0 ] || { echo "stage 2 output differs from the recorded 8347-word file"; echo FAIL; exit 1; }
# stage 3: fixed-size search at 8348 words; arguments: n w start_file outfile target iterations threads seedbase
#          initlosspct patience uphillpct start_time
"$T/fs" 22 7 "$T/ils.best.txt" "$T/out.txt" 8348 100000000 1 52712 0 100000 3 1796151698 > /dev/null 2> "$T/fs.log"
res=$(grep '^SUCCESS' "$T/fs.log"); echo "stage 3: $res"
ok=1
[ "$res" = "SUCCESS tid 0 iter 9402 size 8348" ] || { echo "stage 3 did not end as recorded"; ok=0; }
if [ "$ok" = 1 ] && cmp -s "$T/out.txt" object/A-22-4-7-8348words.txt; then
  echo "output equals the object file byte for byte (sha256 $(sha "$T/out.txt"))"
  echo PASS
else
  echo "output differs from the object"
  echo FAIL
  exit 1
fi
