#!/bin/sh
# Rebuild the object from the table's 13887-word code for A(26,6,11) (Warren Smith, label Smi).
# Run from the package folder:
#   sh how-we-built-it/rebuild.sh [path to a26.6.11.13887H]
# The start code is not included in this package: with no argument the script downloads it from
# https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H with curl. Needs a C++17 compiler with threads, curl (or the
# file as argument) and Python 3. It checks the sha256 of the downloaded file, writes it as 0/1 rows (hex_to_rows.py)
# and checks the sha256 of that file, compiles the orbit program and the ruin-and-recreate program, and runs:
#   stage 1: orb with the group <T,L,Q,B> of order 625, random seed 11, one thread, one chunk of 200000
#            perturbations, starting from the full orbits of the start code;
#   stage 2: rr with random seed 202 for 16067 rounds (fill first, then ruin and recreate) from stage 1's output.
# After each stage it prints the time (UTC) and the shell's `times` (second line: CPU time of the programs and the
# compiler so far, user and system) and checks the sha256 of that stage's output file; at the end it compares the
# output file of stage 2 with the object byte for byte.
# One core. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
H=how-we-built-it
URL=https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H
HOSTED_SHA=a4e03c8a2dc02bf86363d0ecd443c9dbbb40fd891bf543984b44c876f5691422
ROWS_SHA=e0b7105c225c7bf8bfd219d47b660b68c6c05278e1970d5dac6a1386e0b89d33
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
if [ $# -ge 1 ]; then cp "$1" "$T/a26.6.11.13887H"; else curl -s -f -o "$T/a26.6.11.13887H" "$URL" || { echo "download of $URL failed"; echo FAIL; exit 1; }; fi
got=$(sha "$T/a26.6.11.13887H")
[ "$got" = "$HOSTED_SHA" ] || { echo "hosted file sha256 $got differs from $HOSTED_SHA"; echo FAIL; exit 1; }
echo "hosted file sha256 $got"
python3 $H/hex_to_rows.py "$T/a26.6.11.13887H" 26 "$T/start-13887.txt" || { echo FAIL; exit 1; }
got=$(sha "$T/start-13887.txt")
[ "$got" = "$ROWS_SHA" ] || { echo "start file sha256 $got differs from $ROWS_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got, the 13887-word code as 0/1 rows"
# -mpopcnt only makes the programs faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-c++} -O2 $ARCH -std=c++17 -pthread -o "$T/orb" $H/orb.cpp || { echo "compile of orb.cpp failed"; echo FAIL; exit 1; }
${CXX:-c++} -O2 $ARCH -std=c++17 -o "$T/rr" $H/rr.cpp || { echo "compile of rr.cpp failed"; echo FAIL; exit 1; }
# check: stage number, file, sha256, words
check() {
  echo "after stage $1, $(date -u +%Y-%m-%dT%H:%M:%SZ); times:"
  times
  got=$(sha "$T/$2")
  [ "$got" = "$3" ] || { echo "stage $1 output sha256 $got differs from $3"; echo FAIL; exit 1; }
  echo "stage $1 output sha256 $got, the $4-word code"
}
echo "== stage 1: orb, group T,L,Q,B (order 625), random seed 11, one thread, one chunk"
( cd "$T" && ./orb T,L,Q,B start-13887.txt orb-out.txt --seed 11 --iters 200000 --chunk 200000 --threads 1 )
check 1 orb-out.txt 21023fd0370341792ec38b70e4b0245bb7ebc9ade1160eafb7e1af77f6d15938 13135
echo "== stage 2: rr, random seed 202, 16067 rounds"
( cd "$T" && ./rr 26 6 11 orb-out.txt rr-out.txt --seed 202 --rounds 16067 --iters 50000 --fmin 0.005 --fmax 0.03 )
check 2 rr-out.txt 85a0b8e3e58624b2f67326524b0a873bd252dfe93c48fa65fe7a067cbabde1a4 13926
if cmp -s object/A-26-6-11-13926words.txt "$T/rr-out.txt"; then
  echo "equals the object, byte for byte"
  echo PASS
else
  echo "the output file differs from the object"
  echo FAIL
  exit 1
fi
