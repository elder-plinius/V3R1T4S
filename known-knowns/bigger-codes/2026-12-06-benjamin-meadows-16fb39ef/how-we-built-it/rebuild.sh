#!/bin/sh
# Rebuild the object from published data. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs curl, Python 3.10 or later and GCC (g++ with its standard library libstdc++; the programs include
# <bits/stdc++.h>, and stage 5 uses std::shuffle and std::unordered_map, whose behaviour differs between C++ standard
# libraries). Last line: PASS or FAIL.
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
check() {  # check STAGE FILE SHA256
  got=$(sha "$2"); echo "stage $1 output sha256 $got"
  [ "$got" = "$3" ] || { echo "stage $1 output differs from the recorded file (sha256 $3)"; echo FAIL; exit 1; }
}
fetch https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H a25.4.6.7800H b5884b82d8e59118c03d6f5e10d3e3487b1738687f38f877cfe377e13ec37a9e
for p in walk_d4_guided mis_otf fixedsize_d4otf_save; do
  $CXX -O2 -std=c++17 -o "$T/$p" $H/${p}_replay.cpp || { echo "compile failed (needs g++ with libstdc++)"; echo FAIL; exit 1; }
done
# stage 1: the 7891-word A(25,4,6) code, replayed from the hosted 7800-word code
python3 $H/parse_hfile.py "$T/a25.4.6.7800H" 25 6 "$T/start.txt" > /dev/null || { echo "decoding failed"; echo FAIL; exit 1; }
# arguments: n w start_file output_prefix iterations seed start_time sample force2pct force3pct
"$T/walk_d4_guided" 25 6 "$T/start.txt" "$T/walk" 1696699 17 1796129326 220 12 1 > /dev/null 2> "$T/walk.log"
last=$(grep '^NEWBEST' "$T/walk.log" | tail -n 1); echo "stage 1 last improvement: $last"
[ "$last" = "NEWBEST 7891 tid 0 iter 1696699 sw1 223361 force 119484 refills 124847" ] || { echo "stage 1 did not end as recorded"; echo FAIL; exit 1; }
check 1 "$T/walk.best.txt" 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d
# stage 2: shorten at coordinate 18 (keep the words with a 1 there, delete the coordinate)
python3 $H/shorten_code.py "$T/walk.best.txt" 25 "$T/s24.txt" 18 1 | sed "s|$T/||"
check 2 "$T/s24.txt" 6595c04f9aea628b52f0086b2da17ef5cba7986dce52a79470c574f2b2ce15e6
# stage 3: exchanges that remove one word and add two (at most 100 rounds)
python3 $H/degree1_augment.py "$T/s24.txt" "$T/s24aug.txt" 24 5 100 | tail -n 2 | sed "s|$T/||"
check 3 "$T/s24aug.txt" cb3084ecd0d3777c3dd180db90f691f05ddeb0d7ac60b25601f272d0d1904345
# stage 4: independent-set walk; arguments: n w d start_file outfile iterations threads rng sample tabu patience
#          perturb maxiter start_time
"$T/mis_otf" 24 5 4 "$T/s24aug.txt" "$T/m1915.txt" 438390 1 88 32 100 100000 6 0 1796416484 > /dev/null 2> "$T/mis.log"
last=$(grep '^tid 0 iter' "$T/mis.log"); echo "stage 4: $last"
[ "$last" = "tid 0 iter 438390 best 1915 final 1915 tight 44 free 0 swaps 297385 imp 10 perts 4 bad 0" ] || { echo "stage 4 did not end as recorded"; echo FAIL; exit 1; }
check 4 "$T/m1915.txt" 66efad3f2de838cc271d62a069d98e3ac2401f7bdb60c9b6425b5c720404aa9e
# stage 5: fixed-size search at 1935 words, thread 0 of the original run; arguments: n w start_file outfile target
#          iterations threads seedbase initlosspct patience uphillpct start_time
CLUSTERFILL=1 "$T/fixedsize_d4otf_save" 24 5 "$T/m1915.txt" "$T/f1935.txt" 1935 300088 1 611 0 20000 5 1796417993 > /dev/null 2> "$T/fs.log"
last=$(grep '^bestconf' "$T/fs.log" | tail -n 1); echo "stage 5 last improvement: $last"
[ "$last" = "bestconf 7 tid 0 iter 300088 swaps 300087" ] || { echo "stage 5 did not end as recorded"; echo FAIL; exit 1; }
check 5 "$T/f1935.txt.best" fce9fa3936853a5cff418ed1e0d2a5ad3f4763fcd90815d78fe43979fb407b6c
# stage 6: delete a minimum vertex cover of the conflicting pairs
python3 $H/extract_valid_from_conf.py "$T/f1935.txt.best" 24 4 5 "$T/out.txt"
if cmp -s "$T/out.txt" object/A-24-4-5-1928words.txt; then
  echo "output equals the object file byte for byte (sha256 $(sha "$T/out.txt"))"
  echo PASS
else
  echo "output differs from the object"
  echo FAIL
  exit 1
fi
