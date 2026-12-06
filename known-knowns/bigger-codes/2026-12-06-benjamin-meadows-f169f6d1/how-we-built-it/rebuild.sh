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
P=https://aeb.win.tue.nl/codes/partitions
mkdir -p "$T/partitions/part10.4" "$T/partitions/part12.4" "$T/partitions/part12.6"
fetch $P/part10.4/a.pk partitions/part10.4/a.pk 7f03c2165a2202475b924ad2b70b0ce20e27abcf2e5add4d447cb88d0e9abf0f
fetch $P/part10.4/d.pk partitions/part10.4/d.pk 4227c31bf6797d51f0b84ba3f9bd1e5d1e12d164879e7fa21e10603e61ae1aeb
fetch $P/part12.4/ag.pk partitions/part12.4/ag.pk 8866dfb4405c83e111a81f013e184702c2820db4592e2561ddfd19c299c870a8
fetch $P/part12.4/ap.pk partitions/part12.4/ap.pk 83a70203a57ca5f65427add4db8b1eda32c4ab9eef4f4c21285ca99787246d60
fetch $P/part12.6/j.pk partitions/part12.6/j.pk ddffecfc1b17701e828e38a79917bfa49ae29ee2d1f41a1cb17f71f01f3bd399
# stage 1: the 16527-word partition product (length 22 = 10 + 12)
PARTITIONS_DIR="$T/partitions" python3 $H/construct_product22_8.py "$T/prod22_8.txt" > /dev/null || { echo "construction failed"; echo FAIL; exit 1; }
s1=$(sha "$T/prod22_8.txt"); echo "stage 1 output sha256 $s1"
[ "$s1" = 6efb5033284840748143dbe27cc7433aad22d5c5fe9fee677ba270701057cdff ] || { echo "stage 1 output differs from the recorded start file"; echo FAIL; exit 1; }
$CXX -O2 -std=c++17 -o "$T/fs" $H/fixedsize_d4otf_replay.cpp || { echo "compile failed (needs g++ with libstdc++)"; echo FAIL; exit 1; }
# arguments: n w start_file outfile target iterations threads seedbase initlosspct patience uphillpct start_time
# stage 2: fixed-size search at 16529 words from the product
"$T/fs" 22 8 "$T/prod22_8.txt" "$T/s2.txt" 16529 84294 1 55269 0 100000 3 1796154269 > /dev/null 2> "$T/s2.log"
res=$(grep '^SUCCESS' "$T/s2.log"); echo "stage 2: $res"
[ "$res" = "SUCCESS tid 0 iter 84294 size 16529" ] || { echo "stage 2 did not end as recorded"; echo FAIL; exit 1; }
s2=$(sha "$T/s2.txt"); echo "stage 2 output sha256 $s2"
[ "$s2" = 0e345e0f131cff294f2a030318a4a92cdd9cf6b0408e10410b8cef9ff0ab7aad ] || { echo "stage 2 output differs from the recorded 16529-word file"; echo FAIL; exit 1; }
# stage 3: fixed-size search at 16545 words from the stage-2 code
"$T/fs" 22 8 "$T/s2.txt" "$T/out.txt" 16545 329047 1 733865 0 100000 3 1796376222 > /dev/null 2> "$T/s3.log"
res=$(grep '^SUCCESS' "$T/s3.log"); echo "stage 3: $res"
ok=1
[ "$res" = "SUCCESS tid 0 iter 329047 size 16545" ] || { echo "stage 3 did not end as recorded"; ok=0; }
if [ "$ok" = 1 ] && cmp -s "$T/out.txt" object/A-22-4-8-16545words.txt; then
  echo "output equals the object file byte for byte (sha256 $(sha "$T/out.txt"))"
  echo PASS
else
  echo "output differs from the object"
  echo FAIL
  exit 1
fi
