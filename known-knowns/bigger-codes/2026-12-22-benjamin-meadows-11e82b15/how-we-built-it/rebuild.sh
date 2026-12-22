#!/bin/sh
# Rebuild the object from the 4126-word code in how-we-built-it/start-4126words.txt (the last round of
# how-we-built-it/COMMANDS.md). Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs GNU g++ (C++17, <bits/stdc++.h>, std::thread) and Python 3; the replay in logs/rebuild-run.log ran on
# Linux x86-64. It checks the sha256 of the start file and of the two included intermediate files, compiles the
# scan, the ranking program and the search, and in a temporary folder, with the original file names, runs the four
# steps of the round: the exact scan (its output is not included, it is checked by sha256), the ranking (checked by
# sha256 and byte for byte against how-we-built-it/rank-4126words.txt), the filter (checked by sha256 and byte for
# byte against how-we-built-it/candidates-4126words.low) and the search with the original command line (three
# lanes, random seeds 740043, 740044 and 740045, one thread each) to its end. It checks the search's result line and
# the sha256 of the code file it writes, then installs that file as the original run did (copy, then
# install_cell.sh, which appends the copy command to the file's first line) and compares the result with the
# object byte for byte. It prints the programs' output, the shell's `times` (second line: CPU time of the programs
# and the compiler, user and system) and the start and end times (UTC). About 0.5 GB of memory (the scan keeps a
# 256 MiB table). Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
P=$(pwd)
H=$P/how-we-built-it
OBJ=$P/object/A-27-8-13-4128words.txt
START_SHA=7230f5b969a61d378b351a6d5585acadd7ee5795f6749f182e4198a1bf5c7532
SCAN_SHA=2eea7b756dd7d8b50b68bfad72763b5f13c0fc37b0b3701b785caae9ab4d27b7
RANK_SHA=23002394d8ba09837339c4ae048a76dddb83d23d82c03a6864d4d5e2fb6fb8cc
LOW_SHA=08c69acf85739651a811cc38d812b9a829e9d534925867cfe716cfbbf5d5e652
OUT_SHA=0f19f170ebd0d6065399e27a1811fbaeb3599b018ffc36c1914857579d206dd5
sha() { python3 -I -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
fail() { echo "$1"; echo FAIL; exit 1; }
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
got=$(sha "$H/start-4126words.txt")
[ "$got" = "$START_SHA" ] || fail "start file sha256 $got differs from $START_SHA"
echo "start file sha256 $got"
got=$(sha "$H/rank-4126words.txt")
[ "$got" = "$RANK_SHA" ] || fail "included ranking file sha256 $got differs from $RANK_SHA"
got=$(sha "$H/candidates-4126words.low")
[ "$got" = "$LOW_SHA" ] || fail "included candidate file sha256 $got differs from $LOW_SHA"
# -mpopcnt only makes the programs faster on x86-64 (a hardware popcount).
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-g++} -O2 $ARCH -std=c++17 -o "$T/plowscanfast" "$H/plowscanfast.cpp" || fail "compile failed"
${CXX:-g++} -O2 $ARCH -std=c++17 -o "$T/hubrank" "$H/hubrank.cpp" || fail "compile failed"
${CXX:-g++} -O2 $ARCH -std=c++17 -pthread -I"$H" -o "$T/poolmisfhymt14" "$H/poolmisfhymt14.cpp" || fail "compile failed"
cd "$T" || fail "no temporary folder"
mkdir -p data/rh2713b/run cells
cp "$H/start-4126words.txt" data/rh2713b/run/mosaic-r13.txt
# The file names below are the ones of the original run: the programs write their command lines into their
# output files, so the same names give the same bytes.
./plowscanfast 27 8 13 data/rh2713b/run/mosaic-r13.txt data/rh2713b/run/scan-r14.low 4 3 || fail "scan failed"
got=$(sha data/rh2713b/run/scan-r14.low)
[ "$got" = "$SCAN_SHA" ] || fail "scan file sha256 $got differs from $SCAN_SHA"
echo "scan file sha256 $got"
./hubrank 27 8 13 data/rh2713b/run/mosaic-r13.txt data/rh2713b/run/scan-r14.low data/rh2713b/run/rank-r14.txt 1 8 500000 500000 6000 || fail "ranking failed"
got=$(sha data/rh2713b/run/rank-r14.txt)
[ "$got" = "$RANK_SHA" ] || fail "ranking file sha256 $got differs from $RANK_SHA"
cmp -s data/rh2713b/run/rank-r14.txt "$H/rank-4126words.txt" || fail "ranking file differs from how-we-built-it/rank-4126words.txt"
echo "ranking file sha256 $got, equals how-we-built-it/rank-4126words.txt, byte for byte"
python3 -I "$H/filterrankpool2.py" 27 8 13 data/rh2713b/run/mosaic-r13.txt data/rh2713b/run/scan-r14.low data/rh2713b/run/rank-r14.txt data/rh2713b/run/filt-r14.low 754001 2 6000 4 4000 || fail "filter failed"
got=$(sha data/rh2713b/run/filt-r14.low)
[ "$got" = "$LOW_SHA" ] || fail "candidate file sha256 $got differs from $LOW_SHA"
cmp -s data/rh2713b/run/filt-r14.low "$H/candidates-4126words.low" || fail "candidate file differs from how-we-built-it/candidates-4126words.low"
echo "candidate file sha256 $got, equals how-we-built-it/candidates-4126words.low, byte for byte"
./poolmisfhymt14 27 8 13 data/rh2713b/run/mosaic-r13.txt data/rh2713b/run/filt-r14.low data/rh2713b/run/hy-r14 740043 3 5000 4 5000 0 6 700000 20 50 1 4 > run.log 2>&1
rc=$?
cat run.log
times
echo "finished $(date -u +%Y-%m-%dT%H:%M:%SZ)"
[ $rc -eq 0 ] || fail "search exited with status $rc"
grep -q '^RESULT winner lane 0 seed 740043 best 4128 gain +2 wrote data/rh2713b/run/hy-r14.txt$' run.log || fail "the search did not end with lane 740043 at 4128 words"
got=$(sha data/rh2713b/run/hy-r14.txt)
[ "$got" = "$OUT_SHA" ] || fail "search output sha256 $got differs from $OUT_SHA"
echo "search output data/rh2713b/run/hy-r14.txt sha256 $got"
cp data/rh2713b/run/hy-r14.txt data/rh2713b/run/hit4128-r14.txt
sh "$H/install_cell.sh" data/rh2713b/run/hit4128-r14.txt cells/cw-27-8-13.txt || fail "install failed"
if cmp -s cells/cw-27-8-13.txt "$OBJ"; then
  echo "installed file cells/cw-27-8-13.txt equals the object, byte for byte"
  echo PASS
else
  fail "installed file cells/cw-27-8-13.txt differs from the object"
fi
