#!/bin/sh
# Rebuild the object from the 3139-word code in how-we-built-it/start-3139words.txt (the last round of
# how-we-built-it/COMMANDS.md). Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs g++ (GNU C++17 with <bits/stdc++.h> and std::thread) and Python 3 (for the sha256 checks).
# It checks the start file's sha256, compiles the scan and the search, rebuilds the candidate file of the original run
# with the scan and checks its sha256. It runs the search with the original command line (3 lanes, random seeds
# 9006 to 9008) to its end, checks the log line of lane 9008 and compares that lane's file with the object byte for byte.
# It prints the program's output, the shell's `times` (second line: CPU time of the programs and the compiler, user and
# system) and the start and end times (UTC). about 1 GB of memory; 3 threads for the search. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
P=$(pwd)
H=$P/how-we-built-it
OBJ=$P/object/A-26-8-12-3140words.txt
START_SHA=3c5917fab2d11d6a73ec2586c9ad6ec70dae34c132c3b8e10f84ba73b82dedc6
LOW_SHA=56de44e1e6aa70089465c36c7346a5095678add8ea054dac2bd167f999e68a58
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
got=$(sha "$H/start-3139words.txt")
[ "$got" = "$START_SHA" ] || { echo "start file sha256 $got differs from $START_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got"
# -mpopcnt only makes the programs faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-g++} -O2 $ARCH -std=c++17 -o "$T/plowscan" "$H/plowscan.cpp" || { echo "compile failed"; echo FAIL; exit 1; }
${CXX:-g++} -O2 $ARCH -std=c++17 -pthread -I"$H" -o "$T/poolmisfhymt10" "$H/poolmisfhymt10.cpp" || { echo "compile failed"; echo FAIL; exit 1; }
cd "$T" || { echo FAIL; exit 1; }
mkdir -p data/c8pop
cp "$H/start-3139words.txt" data/c8pop/r4-mosaic.txt
# The file names below are the ones of the original run: the scan and the search write their command lines into
# their output files, so the same names give the same bytes.
./plowscan 26 8 12 data/c8pop/r4-mosaic.txt data/c8pop/r4.low 8 3 || { echo "scan failed"; echo FAIL; exit 1; }
got=$(sha data/c8pop/r4.low)
[ "$got" = "$LOW_SHA" ] || { echo "candidate file sha256 $got differs from $LOW_SHA"; echo FAIL; exit 1; }
echo "candidate file sha256 $got"
./poolmisfhymt10 26 8 12 data/c8pop/r4-mosaic.txt data/c8pop/r4.low data/c8pop/r4-a 9006 3 10000 8 10000 0 6 700000 20 50 1 8 > run.log 2>&1
rc=$?
cat run.log
times
echo "finished $(date -u +%Y-%m-%dT%H:%M:%SZ)"
[ $rc -eq 0 ] || { echo "search exited with status $rc"; echo FAIL; exit 1; }
grep -q '^lane 9008 RESULT base 3139 best 3140 gain +1 improved 1 iterations 16000 ' run.log || { echo "lane 9008 did not end at 3140 words after 16000 iterations"; echo FAIL; exit 1; }
if cmp -s data/c8pop/r4-a-s9008.txt "$OBJ"; then
  echo "lane 9008 output equals the object, byte for byte"
  echo PASS
else
  echo "lane 9008 output differs from the object"
  echo FAIL
  exit 1
fi
