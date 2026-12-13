#!/bin/sh
# Rebuild the object from the 12717-word code in how-we-built-it/start-12717words.txt (stages 3 and 4 of COMMANDS.md).
# Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C++17 compiler and Python 3 (for the sha256 checks). Checks the start file's sha256, compiles the
# ruin-and-recreate program, runs it with random seed 4 for 18662 rounds (stage 3), checks that output's sha256
# (the 12728-word code), runs the program again from that output with random seed 7 for 18105 rounds (stage 4),
# prints the start and end times (UTC) and the shell's `times` after each stage (second line: CPU time of the
# programs and the compiler so far, user and system), and compares the last output file with the object byte for
# byte. One core. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
H=how-we-built-it
START_SHA=6695194eb14d2547b67a5154600fb09fc17e53461dab4c6e7d3084bdded7162b
MID_SHA=43f8fbcb16ec0c2b3706aeb964613bea10d3247a3c22075e5f6e58e74f519161
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
got=$(sha $H/start-12717words.txt)
[ "$got" = "$START_SHA" ] || { echo "start file sha256 $got differs from $START_SHA"; echo FAIL; exit 1; }
cp $H/start-12717words.txt "$T/in-12717.txt"
# -mpopcnt only makes the program faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-c++} -O2 $ARCH -std=c++17 -o "$T/rr" $H/rr.cpp || { echo "compile failed"; echo FAIL; exit 1; }
echo "== stage 3: random seed 4, 18662 rounds"
( cd "$T" && ./rr 26 6 11 in-12717.txt rr3-out.txt --seed 4 --rounds 18662 --iters 20000 --no-fill )
echo "after stage 3, $(date -u +%Y-%m-%dT%H:%M:%SZ); times:"
times
got=$(sha "$T/rr3-out.txt")
if [ "$got" = "$MID_SHA" ]; then echo "stage-3 output sha256 $got, the 12728-word code"; else echo "stage-3 output sha256 $got differs from $MID_SHA"; echo FAIL; exit 1; fi
echo "== stage 4: random seed 7, 18105 rounds"
( cd "$T" && ./rr 26 6 11 rr3-out.txt rr4-out.txt --seed 7 --rounds 18105 --iters 20000 --no-fill )
echo "after stage 4, $(date -u +%Y-%m-%dT%H:%M:%SZ); times:"
times
if cmp -s object/A-26-6-11-12729words.txt "$T/rr4-out.txt"; then
  echo "equals the object, byte for byte"
  echo PASS
else
  echo "the output file differs from the object"
  echo FAIL
  exit 1
fi
