#!/bin/sh
# Rebuild the object from the 3400-word code in how-we-built-it/start-3400words.txt (step 14 of how-we-built-it/chain.tsv).
# Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C++17 compiler and Python 3 (for one sha256). Checks the start file's sha256, compiles the search, runs it
# once (target 3401 words, random seed 5081, tabu settings 5 15 1000000, CPU limit 7200 s), prints the program's
# output, the shell's `times` (second line: CPU time of the program and the compiler, user and system) and the start
# and end times (UTC), checks the recorded step count and compares the output with the object (without its first
# line) byte for byte. One core. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
H=how-we-built-it
START_SHA=ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53
STEPS=42004113
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
got=$(python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' $H/start-3400words.txt)
[ "$got" = "$START_SHA" ] || { echo "start file sha256 $got differs from $START_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got"
# -mpopcnt only makes the program faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-c++} -O2 $ARCH -std=c++17 -o "$T/cwbst" $H/cwbst.cpp || { echo "compile failed"; echo FAIL; exit 1; }
# arguments: n w d size seed cpu_seconds outfile seedfile tabu_min tabu_max restart_after
"$T/cwbst" 27 12 8 3401 5081 7200 "$T/out-3401.txt" $H/start-3400words.txt 5 15 1000000 > "$T/run.log" 2>&1
cat "$T/run.log"
times
echo "finished $(date -u +%Y-%m-%dT%H:%M:%SZ)"
res=$(grep '^RESULT' "$T/run.log" | tail -n 1)
case "$res" in
  "RESULT FOUND pen 0 steps $STEPS "*) ;;
  *) echo "the run did not end as recorded (FOUND after $STEPS steps)"; echo FAIL; exit 1 ;;
esac
if grep -v '^#' object/A-27-8-12-3401words.txt | cmp -s - "$T/out-3401.txt"; then
  echo "search output equals the object (without its first line), byte for byte"
  echo PASS
else
  echo "search output differs from the object"
  echo FAIL
  exit 1
fi
