#!/bin/sh
# Rebuild the object from the table's 8817-word code for A(25,6,11) (Warren Smith, label Smi).
# Run from the package folder:
#   sh how-we-built-it/rebuild.sh [path to a25.6.11.8817H]
# The start code is not included in this package: with no argument the script downloads it from
# https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H with curl. Needs a C++17 compiler with threads, curl (or the
# file as argument) and Python 3. It checks the sha256 of the downloaded file, writes it as 0/1 rows (hex_to_rows.py)
# and checks the sha256 of that file, compiles the orbit program and the ruin-and-recreate program, and runs:
#   stage 1: orb2 with the group <T,L,Q,B> of order 625, random seed 1001, 3 threads; its thread 0 starts from the
#            full orbits of the start code and its output file g625.t0.txt is the input of stage 2;
#   stage 2: rr with random seed 5101 for 1310 rounds (fill first, then ruin and recreate), from stage 1's output;
#   stage 3: rr with random seed 7101 for 12654 rounds, from stage 2's output (an 8847-word code).
# After each stage it prints the time (UTC) and the shell's `times` (second line: CPU time of the programs and the
# compiler so far, user and system) and checks the sha256 of that stage's output file; at the end it compares the
# output file of stage 3 with the object byte for byte.
# Stage 1 uses 3 threads for about two minutes, stages 2 and 3 one core. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
H=how-we-built-it
URL=https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H
HOSTED_SHA=e6e4845cf02d59fca520f0428a7f39f041293d0e6b522efea07058b96a43e1df
ROWS_SHA=21851391596035a848ec882653bcc95ae87f93f8597207328067bbfcc96ee28e
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
if [ $# -ge 1 ]; then cp "$1" "$T/a25.6.11.8817H"; else curl -s -f -o "$T/a25.6.11.8817H" "$URL" || { echo "download of $URL failed"; echo FAIL; exit 1; }; fi
got=$(sha "$T/a25.6.11.8817H")
[ "$got" = "$HOSTED_SHA" ] || { echo "hosted file sha256 $got differs from $HOSTED_SHA"; echo FAIL; exit 1; }
echo "hosted file sha256 $got"
python3 $H/hex_to_rows.py "$T/a25.6.11.8817H" 25 "$T/start-8817.txt" || { echo FAIL; exit 1; }
got=$(sha "$T/start-8817.txt")
[ "$got" = "$ROWS_SHA" ] || { echo "start file sha256 $got differs from $ROWS_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got, the 8817-word code as 0/1 rows"
# -mpopcnt only makes the programs faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-c++} -O2 $ARCH -std=c++17 -pthread -o "$T/orb2" $H/orb2.cpp || { echo "compile of orb2.cpp failed"; echo FAIL; exit 1; }
${CXX:-c++} -O2 $ARCH -std=c++17 -o "$T/rr" $H/rr.cpp || { echo "compile of rr.cpp failed"; echo FAIL; exit 1; }
# check: stage number, file, sha256, words
check() {
  echo "after stage $1, $(date -u +%Y-%m-%dT%H:%M:%SZ); times:"
  times
  got=$(sha "$T/$2")
  [ "$got" = "$3" ] || { echo "stage $1 output sha256 $got differs from $3"; echo FAIL; exit 1; }
  echo "stage $1 output sha256 $got, the $4-word code"
}
echo "== stage 1: orb2, group T,L,Q,B (order 625), random seed 1001, 3 threads"
( cd "$T" && ./orb2 25 6 11 T,L,Q,B start-8817.txt g625 --seed 1001 --iters 200000 --chunk 20000 --threads 3 --start both )
check 1 g625.t0.txt df44f531e3afd73e6a908bd39a03e2cc9e98314c2e3b8f71b0099ae488225f1f 8125
echo "== stage 2: rr, random seed 5101, 1310 rounds"
( cd "$T" && ./rr 25 6 11 g625.t0.txt rr-out.txt --seed 5101 --rounds 1310 --iters 50000 --fmin 0.005 --fmax 0.03 )
check 2 rr-out.txt d30b572451758c05d994f3fe980ba3b53961fc22e23f0a85c7e82020defa77f0 8847
echo "== stage 3: rr, random seed 7101, 12654 rounds"
( cd "$T" && ./rr 25 6 11 rr-out.txt rr3-out.txt --seed 7101 --rounds 12654 --iters 50000 --fmin 0.005 --fmax 0.03 )
check 3 rr3-out.txt a63cb391d77a928f7c4f16acac1d08cb2a540c4bb80319ce649b5c1aa5ff4c79 8867
if cmp -s object/A-25-6-11-8867words.txt "$T/rr3-out.txt"; then
  echo "equals the object, byte for byte"
  echo PASS
else
  echo "the output file differs from the object"
  echo FAIL
  exit 1
fi
