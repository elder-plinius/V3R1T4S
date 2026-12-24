#!/bin/sh
# Rebuild the object from the table's 4260-word code for A(25,6,9) (A. E. Brouwer's table, label sb: the shortening
# of the table's A(26,6,9) >= 5760 code).
# Run from the package folder:
#   sh how-we-built-it/rebuild.sh [path to a25.6.9.4260H]
# The start code is not included in this package: with no argument the script downloads it from
# https://aeb.win.tue.nl/codes/cwc/d6/a25.6.9.4260H with curl. Needs a C++17 compiler with threads, curl (or the
# file as argument) and Python 3. It checks the sha256 of the downloaded file, writes it as 0/1 rows (hex_to_rows.py)
# and checks the sha256 of that file, compiles the orbit program and the ruin-and-recreate program, and runs:
#   stage 1: orb3 with the group of the 25 translations (generators in g25.txt), random seed 3003, 3 threads; its
#            thread 0 starts from the full orbits of the start code and its output file g25.t0.txt is the input of
#            stage 2;
#   stage 2: rr with random seed 5305 for 1301 rounds (fill first, then ruin and recreate), from stage 1's output;
#   stage 3: rr with random seed 7301 for 19359 rounds, from stage 2's output (a 4299-word code).
# After each stage it prints the time (UTC) and the shell's `times` (second line: CPU time of the programs and the
# compiler so far, user and system) and checks the sha256 of that stage's output file; at the end it compares the
# output file of stage 3 with the object byte for byte.
# Stage 1 uses 3 threads and about 1.5 GB of memory, stages 2 and 3 one core. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
H=how-we-built-it
URL=https://aeb.win.tue.nl/codes/cwc/d6/a25.6.9.4260H
HOSTED_SHA=549e4d560b2a0f45a8ef187345c8b1df699cc97712895ed98277ce0f41f7280f
ROWS_SHA=31b93d0efe7beef7366c090729e2b5140f0f36a2a88d02613b8930ab9f5affc6
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
if [ $# -ge 1 ]; then cp "$1" "$T/a25.6.9.4260H"; else curl -s -f -o "$T/a25.6.9.4260H" "$URL" || { echo "download of $URL failed"; echo FAIL; exit 1; }; fi
got=$(sha "$T/a25.6.9.4260H")
[ "$got" = "$HOSTED_SHA" ] || { echo "hosted file sha256 $got differs from $HOSTED_SHA"; echo FAIL; exit 1; }
echo "hosted file sha256 $got"
python3 $H/hex_to_rows.py "$T/a25.6.9.4260H" 25 "$T/start-4260.txt" || { echo FAIL; exit 1; }
got=$(sha "$T/start-4260.txt")
[ "$got" = "$ROWS_SHA" ] || { echo "start file sha256 $got differs from $ROWS_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got, the 4260-word code as 0/1 rows"
# The orbit program writes its group argument into the header line of its output files, so the generator file is
# placed at the relative path the original run used.
mkdir -p "$T/scan/gens/25.6.9"
cp $H/g25.txt "$T/scan/gens/25.6.9/g25.txt"
# -mpopcnt only makes the programs faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-c++} -O2 $ARCH -std=c++17 -pthread -o "$T/orb3" $H/orb3.cpp || { echo "compile of orb3.cpp failed"; echo FAIL; exit 1; }
${CXX:-c++} -O2 $ARCH -std=c++17 -o "$T/rr" $H/rr.cpp || { echo "compile of rr.cpp failed"; echo FAIL; exit 1; }
# check: stage number, file, sha256, words
check() {
  echo "after stage $1, $(date -u +%Y-%m-%dT%H:%M:%SZ); times:"
  times
  got=$(sha "$T/$2")
  [ "$got" = "$3" ] || { echo "stage $1 output sha256 $got differs from $3"; echo FAIL; exit 1; }
  echo "stage $1 output sha256 $got, the $4-word code"
}
echo "== stage 1: orb3, group of the 25 translations (g25.txt), random seed 3003, 3 threads"
( cd "$T" && ./orb3 25 6 9 @scan/gens/25.6.9/g25.txt start-4260.txt g25 --seed 3003 --iters 200000 --chunk 20000 --threads 3 --start both )
check 1 g25.t0.txt d2eaf6a4247f8feea41410a96dc5cdc972aee012dc62f4c9b7991ae0470978ed 4250
echo "== stage 2: rr, random seed 5305, 1301 rounds"
( cd "$T" && ./rr 25 6 9 g25.t0.txt rr-out.txt --seed 5305 --rounds 1301 --iters 50000 --fmin 0.005 --fmax 0.03 )
check 2 rr-out.txt c8c7c5a0aae1293e02f134868a78c06ba88c9f4f3bd5d1d825350e5bd6ea5220 4299
echo "== stage 3: rr, random seed 7301, 19359 rounds"
( cd "$T" && ./rr 25 6 9 rr-out.txt rr3-out.txt --seed 7301 --rounds 19359 --iters 50000 --fmin 0.005 --fmax 0.03 )
check 3 rr3-out.txt 67b2c365a12237149222db148a062b2cd5fc8b32f6f16569ba61279fd8bcd32f 4308
if cmp -s object/A-25-6-9-4308words.txt "$T/rr3-out.txt"; then
  echo "equals the object, byte for byte"
  echo PASS
else
  echo "the output file differs from the object"
  echo FAIL
  exit 1
fi
