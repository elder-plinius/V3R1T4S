#!/bin/sh
# Rebuild the object from the 12741-word code in how-we-built-it/start-12741words.txt (stages 7 to 10 of COMMANDS.md).
# Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C++17 compiler and Python 3 (for the sha256 checks). Checks the start file's sha256, compiles the
# ruin-and-recreate program and runs it four times in a row, each run reading the previous run's output file:
# random seed 15 for 7784 rounds (stage 7), seed 18 for 11802 rounds (stage 8), seed 21 for 7117 rounds (stage 9)
# and seed 26 for 17200 rounds (stage 10). After each stage it prints the time (UTC) and the shell's `times`
# (second line: CPU time of the programs and the compiler so far, user and system) and checks the sha256 of that
# stage's output file; at the end it compares the output file of stage 10 with the object byte for byte.
# One core. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
H=how-we-built-it
START_SHA=5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
got=$(sha $H/start-12741words.txt)
[ "$got" = "$START_SHA" ] || { echo "start file sha256 $got differs from $START_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got, the 12741-word code"
cp $H/start-12741words.txt "$T/in-12741.txt"
# -mpopcnt only makes the program faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-c++} -O2 $ARCH -std=c++17 -o "$T/rr" $H/rr.cpp || { echo "compile failed"; echo FAIL; exit 1; }
# stage number, random seed, rounds, input file, output file, sha256 of the output file, words
stage() {
  echo "== stage $1: random seed $2, $3 rounds"
  ( cd "$T" && ./rr 26 6 11 "$4" "$5" --seed $2 --rounds $3 --iters 20000 --no-fill )
  echo "after stage $1, $(date -u +%Y-%m-%dT%H:%M:%SZ); times:"
  times
  got=$(sha "$T/$5")
  [ "$got" = "$6" ] || { echo "stage $1 output sha256 $got differs from $6"; echo FAIL; exit 1; }
  echo "stage $1 output sha256 $got, the $7-word code"
}
stage 7 15 7784 in-12741.txt rr7-out.txt 2e7d53e9029be17ff733ded692debbb470607aae77ec91218af14090a72d0b39 12742
stage 8 18 11802 rr7-out.txt rr8-out.txt 7c764c2bcfbb089207fb5b4b0cd1f71bfb41dd9bd314595bfe868de791b87820 12745
stage 9 21 7117 rr8-out.txt rr9-out.txt aa9a67d7dd25e9e761580e96d44d1b38166ea8edb4479fedce85a98cf90dd569 12746
stage 10 26 17200 rr9-out.txt rr10-out.txt 1c261257b10c18104e7aa3b1d2f1bf5f83d5b68b0ac7b59ad938b4fb89dc6ab6 12750
if cmp -s object/A-26-6-11-12750words.txt "$T/rr10-out.txt"; then
  echo "equals the object, byte for byte"
  echo PASS
else
  echo "the output file differs from the object"
  echo FAIL
  exit 1
fi
