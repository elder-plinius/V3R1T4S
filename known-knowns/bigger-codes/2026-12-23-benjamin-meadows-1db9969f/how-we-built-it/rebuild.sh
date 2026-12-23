#!/bin/sh
# Rebuild the object from the table's 13887-word code for A(26,6,11) (Warren Smith, label Smi).
# Run from the package folder:
#   sh how-we-built-it/rebuild.sh [path to a26.6.11.13887H]
# The start code is not included in this package: with no argument the script downloads it from
# https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H with curl. Needs a C++17 compiler, curl (or the file as
# argument) and Python 3. It checks the sha256 of the downloaded file, writes it as 0/1 rows (hex_to_rows.py) and
# checks the sha256 of that file, compiles the ruin-and-recreate program and runs it twice in a row, the second run
# reading the first run's output file: random seed 106 for 991 rounds (stage 1) and random seed 201 for 227 rounds
# (stage 2). After each stage it prints the time (UTC) and the shell's `times` (second line: CPU time of the
# programs and the compiler so far, user and system) and checks the sha256 of that stage's output file; at the end
# it compares the output file of stage 2 with the object byte for byte.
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
# -mpopcnt only makes the program faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-c++} -O2 $ARCH -std=c++17 -o "$T/rr" $H/rr.cpp || { echo "compile failed"; echo FAIL; exit 1; }
# stage number, random seed, rounds, input file, output file, sha256 of the output file, words
stage() {
  echo "== stage $1: random seed $2, $3 rounds"
  ( cd "$T" && ./rr 26 6 11 "$4" "$5" --seed $2 --rounds $3 --iters 20000 --no-fill --ruin pattern )
  echo "after stage $1, $(date -u +%Y-%m-%dT%H:%M:%SZ); times:"
  times
  got=$(sha "$T/$5")
  [ "$got" = "$6" ] || { echo "stage $1 output sha256 $got differs from $6"; echo FAIL; exit 1; }
  echo "stage $1 output sha256 $got, the $7-word code"
}
stage 1 106 991 start-13887.txt rr1-out.txt d8d9e48dfcb49a5c2e4d9b1db89eb08d574a90108189e8584cab6e797dcee452 13918
stage 2 201 227 rr1-out.txt rr2-out.txt 1db9969fb4941d37c42cc150c824f3dfbff1830a79cd88ec5b6f7b3ebf12d4ee 13920
if cmp -s object/A-26-6-11-13920words.txt "$T/rr2-out.txt"; then
  echo "equals the object, byte for byte"
  echo PASS
else
  echo "the output file differs from the object"
  echo FAIL
  exit 1
fi
