#!/bin/sh
# Rebuild the object from the 3879-word code in how-we-built-it/start-3879words.txt (VerifyHash, MIT licence).
# Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C++17 compiler and Python 3 (for the sha256 checks). Checks the start file's sha256, compiles the
# ruin-and-recreate program, runs stage 1 (random seed 1, 18086 rounds) and compares its output with the included
# 3887-word code how-we-built-it/stage1-3887words.txt byte for byte, then runs stage 2 (random seed 5, 180 rounds) on
# that output and compares the result with the object byte for byte. Prints the start and end times (UTC) of each
# stage and the shell's `times` (second line: CPU time of the program and the compiler, user and system).
# One core. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
H=how-we-built-it
START_SHA=360fc647558158741e4ca6e43cb8765f2dac989ce60d997ab4119672b0dc943a
STAGE1_SHA=c787ac5f83190ceba1266b1473803aeb30d28acd1637bcc71ea2e3ebd706c1f8
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
got=$(sha $H/start-3879words.txt)
[ "$got" = "$START_SHA" ] || { echo "start file sha256 $got differs from $START_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got, the 3879-word code"
cp $H/start-3879words.txt "$T/in-3879.txt"
# -mpopcnt only makes the program faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-c++} -O2 $ARCH -std=c++17 -o "$T/rr" $H/rr.cpp || { echo "compile failed"; echo FAIL; exit 1; }
echo "== stage 1: random seed 1, 18086 rounds"
( cd "$T" && ./rr 28 8 11 in-3879.txt rr1-out.txt --seed 1 --rounds 18086 --iters 20000 --no-fill )
echo "after stage 1, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
got=$(sha "$T/rr1-out.txt")
if [ "$got" = "$STAGE1_SHA" ] && cmp -s $H/stage1-3887words.txt "$T/rr1-out.txt"; then
  echo "stage 1 output sha256 $got, equals how-we-built-it/stage1-3887words.txt byte for byte"
else
  echo "stage 1 output sha256 $got differs from $STAGE1_SHA or from how-we-built-it/stage1-3887words.txt"
  echo FAIL
  exit 1
fi
echo "== stage 2: random seed 5, 180 rounds"
( cd "$T" && ./rr 28 8 11 rr1-out.txt rr2-out.txt --seed 5 --rounds 180 --iters 20000 --no-fill )
echo "after stage 2, $(date -u +%Y-%m-%dT%H:%M:%SZ); times:"
times
if cmp -s object/A-28-8-11-3888words.txt "$T/rr2-out.txt"; then
  echo "equals the object, byte for byte"
  echo PASS
else
  echo "the output file differs from the object"
  echo FAIL
  exit 1
fi
