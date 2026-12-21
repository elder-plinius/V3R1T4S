#!/bin/sh
# Rebuild the object from the 4967-word code in how-we-built-it/start-4967words.txt (the last round of
# how-we-built-it/COMMANDS.md). Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs GNU g++ with libstdc++ (C++17, <bits/stdc++.h>, std::thread) and Python 3 (for the sha256 checks); the
# replay in logs/rebuild-run.log ran on Linux x86-64. The search draws from std::uniform_real_distribution and
# std::pow, whose results are those of libstdc++ and the C library; another standard library can draw differently.
# It checks the sha256 of the start file, the included candidate file and the included novelty list, compiles the
# scan and the search, rebuilds the candidate file of the original run with the scan, checks its sha256 and that it is
# byte for byte the included how-we-built-it/candidates-4967words.low. It runs the search with the original command
# line (one lane, random seed 970342) to its end, checks the lane's result line and compares the code file the program
# writes with the object byte for byte. It prints the programs' output, the shell's `times` (second line: CPU time of
# the programs and the compiler, user and system) and the start and end times (UTC). About 0.6 GB of memory (the scan
# keeps a 512 MiB table); one thread. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
P=$(pwd)
H=$P/how-we-built-it
OBJ=$P/object/A-28-8-12-4968words.txt
START_SHA=ef5c7fec5cc6a55c7dfc867dda506380ef42fca1676f76d2e763971b8562bd71
LOW_SHA=f8992ace75bb9229fd4668d02f7f1650cb12e182845d163fb36c9756f8309203
NOV_SHA=8e7335cc29864dbdbb453af7f2e4accf421c8145ca830a19e9e8d792bac14bfa
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
got=$(sha "$H/start-4967words.txt")
[ "$got" = "$START_SHA" ] || { echo "start file sha256 $got differs from $START_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got"
got=$(sha "$H/candidates-4967words.low")
[ "$got" = "$LOW_SHA" ] || { echo "included candidate file sha256 $got differs from $LOW_SHA"; echo FAIL; exit 1; }
got=$(sha "$H/novelty-6913words.txt")
[ "$got" = "$NOV_SHA" ] || { echo "novelty list sha256 $got differs from $NOV_SHA"; echo FAIL; exit 1; }
echo "novelty list sha256 $got"
# -mpopcnt only makes the programs faster on x86-64 (a hardware popcount); -ffp-contract=off keeps the compiler from
# fusing the floating-point multiply-adds of the anchor weights, as on the original x86-64 build.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-g++} -O2 $ARCH -ffp-contract=off -std=c++17 -o "$T/plowscanfast" "$H/plowscanfast.cpp" || { echo "compile failed"; echo FAIL; exit 1; }
${CXX:-g++} -O2 $ARCH -ffp-contract=off -std=c++17 -pthread -I"$H" -o "$T/poolmisfhymt18" "$H/poolmisfhymt18.cpp" || { echo "compile failed"; echo FAIL; exit 1; }
cd "$T" || { echo FAIL; exit 1; }
mkdir -p data/br2812/c3
cp "$H/start-4967words.txt" data/br2812/c3/r3-b2.txt
cp "$H/novelty-6913words.txt" data/br2812/c3/r4-curunion.words
# The file names below are the ones of the original run: the scan and the search write their command lines into
# their output files, so the same names give the same bytes.
./plowscanfast 28 8 12 data/br2812/c3/r3-b2.txt data/br2812/c3/r4-b2.low 8 1 || { echo "scan failed"; echo FAIL; exit 1; }
got=$(sha data/br2812/c3/r4-b2.low)
[ "$got" = "$LOW_SHA" ] || { echo "candidate file sha256 $got differs from $LOW_SHA"; echo FAIL; exit 1; }
echo "candidate file sha256 $got"
if cmp -s data/br2812/c3/r4-b2.low "$H/candidates-4967words.low"; then echo "candidate file equals how-we-built-it/candidates-4967words.low, byte for byte"; else echo "candidate file differs from how-we-built-it/candidates-4967words.low"; echo FAIL; exit 1; fi
./poolmisfhymt18 28 8 12 data/br2812/c3/r3-b2.txt data/br2812/c3/r4-b2.low data/br2812/c3/r4-b2 970342 1 60000 8 25000 0 6 700000 20 50 1 4 data/br2812/c3/r4-curunion.words 5 2 > run.log 2>&1
rc=$?
cat run.log
times
echo "finished $(date -u +%Y-%m-%dT%H:%M:%SZ)"
[ $rc -eq 0 ] || { echo "search exited with status $rc"; echo FAIL; exit 1; }
grep -q '^lane 970342 RESULT base 4967 best 4968 gain +1 improved 1 iterations 60000 ' run.log || { echo "lane 970342 did not end at 4968 words after 60000 iterations"; echo FAIL; exit 1; }
if cmp -s data/br2812/c3/r4-b2.txt "$OBJ"; then
  echo "output data/br2812/c3/r4-b2.txt equals the object, byte for byte"
  echo PASS
else
  echo "output data/br2812/c3/r4-b2.txt differs from the object"
  echo FAIL
  exit 1
fi
