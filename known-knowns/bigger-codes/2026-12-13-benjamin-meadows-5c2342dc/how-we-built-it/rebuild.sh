#!/bin/sh
# Rebuild the object from the 12734-word code in how-we-built-it/start-12734words.txt (stage 6 of COMMANDS.md).
# Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C++17 compiler and Python 3 (for the sha256 check). Checks the start file's sha256, compiles the
# ruin-and-recreate program, runs it with random seed 13 for 11082 rounds (stage 6), prints the start and end
# times (UTC) and the shell's `times` (second line: CPU time of the program and the compiler, user and system),
# and compares the output file with the object byte for byte. One core. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
H=how-we-built-it
START_SHA=5c0e18014fedfee5d2c773b6bca3d9e78abeedcd1c146ad14d69a95533470476
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
got=$(sha $H/start-12734words.txt)
[ "$got" = "$START_SHA" ] || { echo "start file sha256 $got differs from $START_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got, the 12734-word code"
cp $H/start-12734words.txt "$T/in-12734.txt"
# -mpopcnt only makes the program faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-c++} -O2 $ARCH -std=c++17 -o "$T/rr" $H/rr.cpp || { echo "compile failed"; echo FAIL; exit 1; }
echo "== stage 6: random seed 13, 11082 rounds"
( cd "$T" && ./rr 26 6 11 in-12734.txt rr6-out.txt --seed 13 --rounds 11082 --iters 20000 --no-fill )
echo "after stage 6, $(date -u +%Y-%m-%dT%H:%M:%SZ); times:"
times
if cmp -s object/A-26-6-11-12741words.txt "$T/rr6-out.txt"; then
  echo "equals the object, byte for byte"
  echo PASS
else
  echo "the output file differs from the object"
  echo FAIL
  exit 1
fi
