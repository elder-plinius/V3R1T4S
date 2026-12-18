#!/bin/sh
# Rebuild the object from the 3424-word code in how-we-built-it/start-3424words.txt (the last step of
# how-we-built-it/COMMANDS.md). Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs g++ (GNU C++17 with <bits/stdc++.h> and std::thread) and Python 3 (for the sha256 checks).
# It checks the start file's sha256, compiles the scan and the search, rebuilds the candidate file of the original run
# with the scan and checks its sha256, runs the search with the original command line (3 lanes, random seeds 12800,
# 12801, 12802), waits until lane 12801 writes its 3425-word file (iteration 101618 of that lane), copies that file,
# stops the program and compares the copy with the object byte for byte. It prints the program's output, the shell's
# `times` (second line: CPU time of the programs and the compiler, user and system) and the start and end times (UTC).
# About 1 GB of memory; 3 threads for the search. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
P=$(pwd)
H=$P/how-we-built-it
OBJ=$P/object/A-27-8-12-3425words.txt
START_SHA=6fd6d1f399f49b37eec16485c28ff623623f17ab976c009fdd9abd568708fadf
LOW_SHA=7d89e76c8c538fa46f0eb9f6189b205710061bf1751de242e6703da17c37eda4
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
T=$(mktemp -d)
PID=
trap '[ -n "$PID" ] && kill "$PID" 2>/dev/null; rm -rf "$T"' EXIT
got=$(sha "$H/start-3424words.txt")
[ "$got" = "$START_SHA" ] || { echo "start file sha256 $got differs from $START_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got"
# -mpopcnt only makes the programs faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-g++} -O2 $ARCH -std=c++17 -o "$T/plowscan" "$H/plowscan.cpp" || { echo "compile failed"; echo FAIL; exit 1; }
${CXX:-g++} -O2 $ARCH -std=c++17 -pthread -I"$H" -o "$T/poolmisfhymt10" "$H/poolmisfhymt10.cpp" || { echo "compile failed"; echo FAIL; exit 1; }
cd "$T" || { echo FAIL; exit 1; }
mkdir -p data/s7
cp "$H/start-3424words.txt" data/s7/union27-a3pop.txt
# The file names below are the ones of the original run: the scan and the search write their command lines into
# their output files, so the same names give the same bytes.
./plowscan 27 8 12 data/s7/union27-a3pop.txt data/s7/union27-a3pop.low 4 2 || { echo "scan failed"; echo FAIL; exit 1; }
got=$(sha data/s7/union27-a3pop.low)
[ "$got" = "$LOW_SHA" ] || { echo "candidate file sha256 $got differs from $LOW_SHA"; echo FAIL; exit 1; }
echo "candidate file sha256 $got"
cp data/s7/union27-a3pop.low data/s7/ch27s3-r1.low
./poolmisfhymt10 27 8 12 data/s7/union27-a3pop.txt data/s7/ch27s3-r1.low data/s7/ch27s3-r1 12800 3 250000 4 25000 0 6 700000 20 50 1 4 > run.log 2>&1 &
PID=$!
OUT=data/s7/ch27s3-r1-s12801.txt
# The program writes a lane's file (by rename, so never half written) when the lane first exceeds the start size,
# again at every later new best size, and once more when the lane ends; the copy is taken after the first write.
while kill -0 "$PID" 2>/dev/null; do
  if [ -f "$OUT" ]; then cp "$OUT" got-3425.txt; break; fi
  sleep 1
done
kill "$PID" 2>/dev/null
wait "$PID" 2>/dev/null
PID=
cat run.log
times
echo "finished $(date -u +%Y-%m-%dT%H:%M:%SZ)"
[ -f got-3425.txt ] || { echo "lane 12801 wrote no file before the program ended"; echo FAIL; exit 1; }
grep -q '^lane 12801 BEST iteration 101618 size 3425 ' run.log || { echo "lane 12801 did not reach 3425 words at iteration 101618"; echo FAIL; exit 1; }
if cmp -s got-3425.txt "$OBJ"; then
  echo "lane 12801 output equals the object, byte for byte"
  echo PASS
else
  echo "lane 12801 output differs from the object"
  echo FAIL
  exit 1
fi
