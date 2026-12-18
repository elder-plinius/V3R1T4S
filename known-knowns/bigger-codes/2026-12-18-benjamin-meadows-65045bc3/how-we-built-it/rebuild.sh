#!/bin/sh
# Rebuild the object from the 4964-word code in how-we-built-it/start-4964words.txt (the last round of
# how-we-built-it/COMMANDS.md). Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs g++ (GNU C++17 with <bits/stdc++.h> and std::thread) and Python 3 (for the sha256 checks).
# It checks the start file's sha256, compiles the scan and the search, rebuilds the candidate file of the original run
# with the scan and checks its sha256. It also checks that this file is byte for byte the included how-we-built-it/candidates-4964words.low. It runs the search with the original command line (3 lanes, random seeds
# 14018 to 14020) to its end, checks the log line of lane 14020 and compares that lane's file with the object byte for byte.
# It prints the program's output, the shell's `times` (second line: CPU time of the programs and the compiler, user and
# system) and the start and end times (UTC). well under 1 GB of memory; 3 threads for the search. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
P=$(pwd)
H=$P/how-we-built-it
OBJ=$P/object/A-28-8-12-4965words.txt
START_SHA=116d3d1a871ab622d3f17299b85e8259f362e67232df07f817efe77b817a65bf
LOW_SHA=c023f648dfe02b2dce6e90992bbe8c9c5164fb2372ee70f0d52ddcfefd3be3d0
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
got=$(sha "$H/start-4964words.txt")
[ "$got" = "$START_SHA" ] || { echo "start file sha256 $got differs from $START_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got"
got=$(sha "$H/candidates-4964words.low")
[ "$got" = "$LOW_SHA" ] || { echo "included candidate file sha256 $got differs from $LOW_SHA"; echo FAIL; exit 1; }
# -mpopcnt only makes the programs faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-g++} -O2 $ARCH -std=c++17 -o "$T/plowscan" "$H/plowscan.cpp" || { echo "compile failed"; echo FAIL; exit 1; }
${CXX:-g++} -O2 $ARCH -std=c++17 -pthread -I"$H" -o "$T/poolmisfhymt10" "$H/poolmisfhymt10.cpp" || { echo "compile failed"; echo FAIL; exit 1; }
cd "$T" || { echo FAIL; exit 1; }
mkdir -p data/pd2812
cp "$H/start-4964words.txt" data/pd2812/pd-mosaic-r6.txt
# The file names below are the ones of the original run: the scan and the search write their command lines into
# their output files, so the same names give the same bytes.
./plowscan 28 8 12 data/pd2812/pd-mosaic-r6.txt data/pd2812/pd-r7.low 8 3 || { echo "scan failed"; echo FAIL; exit 1; }
got=$(sha data/pd2812/pd-r7.low)
[ "$got" = "$LOW_SHA" ] || { echo "candidate file sha256 $got differs from $LOW_SHA"; echo FAIL; exit 1; }
echo "candidate file sha256 $got"
if cmp -s data/pd2812/pd-r7.low "$H/candidates-4964words.low"; then echo "candidate file equals how-we-built-it/candidates-4964words.low, byte for byte"; else echo "candidate file differs from how-we-built-it/candidates-4964words.low"; echo FAIL; exit 1; fi
./poolmisfhymt10 28 8 12 data/pd2812/pd-mosaic-r6.txt data/pd2812/pd-r7.low data/pd2812/pd-r7 14018 3 30000 8 25000 0 6 700000 20 50 1 8 > run.log 2>&1
rc=$?
cat run.log
times
echo "finished $(date -u +%Y-%m-%dT%H:%M:%SZ)"
[ $rc -eq 0 ] || { echo "search exited with status $rc"; echo FAIL; exit 1; }
grep -q '^lane 14020 RESULT base 4964 best 4965 gain +1 improved 1 iterations 48000 ' run.log || { echo "lane 14020 did not end at 4965 words after 48000 iterations"; echo FAIL; exit 1; }
if cmp -s data/pd2812/pd-r7-s14020.txt "$OBJ"; then
  echo "lane 14020 output equals the object, byte for byte"
  echo PASS
else
  echo "lane 14020 output differs from the object"
  echo FAIL
  exit 1
fi
