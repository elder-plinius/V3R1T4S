#!/bin/sh
# Rebuild the object from the 3312-word A(19,4,7) code of Rafael Portugal Porto (label Por on Brouwer's table).
# Run from the package folder:
#   sh how-we-built-it/rebuild.sh [path to a19.4.7.3312H]
# The start code is not included in this package: with no argument the script downloads it from
# https://aeb.win.tue.nl/codes/cwc/d4/a19.4.7.3312H with curl. Needs a C++17 compiler, curl (or the file as
# argument) and Python 3. It checks the sha256 of the downloaded file, writes it as 0/1 rows (hex_to_rows.py) and
# checks the sha256 of that file, compiles rr.cpp, and runs the ruin-and-recreate program with random seed 202 for
# 23 rounds, the round in which the original run reached 3327 words. rr has no clock, no threads and no time limit,
# so the output depends only on the input file, the arguments and the seed.
# The original run used --rounds 1000000000 under a 600-second time limit and wrote its output file for the last
# time in round 23. rr writes its arguments into the header line of the output file, so the rebuilt file's header
# says --rounds 23 where the object's says --rounds 1000000000. The script checks that the header is the object's
# header with only that one value changed, and that every other line equals the object's, byte for byte.
# One core. Last line: PASS or FAIL.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
H=how-we-built-it
URL=https://aeb.win.tue.nl/codes/cwc/d4/a19.4.7.3312H
HOSTED_SHA=821776afa9e624e2de08d620caae448c369b32c1ea15f0c2cc29ea2ad454050a
ROWS_SHA=718b47644cf9a72c1bee71268f9b10f0f4c28b426327acc5e52954643e429c9a
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
if [ $# -ge 1 ]; then cp "$1" "$T/a19.4.7.3312H"; else curl -s -f -o "$T/a19.4.7.3312H" "$URL" || { echo "download of $URL failed"; echo FAIL; exit 1; }; fi
got=$(sha "$T/a19.4.7.3312H")
[ "$got" = "$HOSTED_SHA" ] || { echo "hosted file sha256 $got differs from $HOSTED_SHA"; echo FAIL; exit 1; }
echo "hosted file sha256 $got"
python3 $H/hex_to_rows.py "$T/a19.4.7.3312H" 19 "$T/start-3312.txt" || { echo FAIL; exit 1; }
got=$(sha "$T/start-3312.txt")
[ "$got" = "$ROWS_SHA" ] || { echo "start file sha256 $got differs from $ROWS_SHA"; echo FAIL; exit 1; }
echo "start file sha256 $got, the 3312-word code as 0/1 rows"
# -mpopcnt only makes the program faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
${CXX:-c++} -O2 $ARCH -std=c++17 -o "$T/rr" $H/rr.cpp || { echo "compile of rr.cpp failed"; echo FAIL; exit 1; }
echo "== rr, random seed 202, 23 rounds, ruins of 20% to 40% of the code"
( cd "$T" && ./rr 19 4 7 start-3312.txt rr-out.txt --seed 202 --iters 30000 --fmin 0.20 --fmax 0.40 --work 1e8 --rounds 23 --no-fill )
echo "finished $(date -u +%Y-%m-%dT%H:%M:%SZ); times:"
times
[ -s "$T/rr-out.txt" ] || { echo "rr wrote no output file"; echo FAIL; exit 1; }
head -n 1 object/A-19-4-7-3327words.txt | sed 's/--rounds 1000000000 /--rounds 23 /' > "$T/want-header.txt"
head -n 1 "$T/rr-out.txt" > "$T/got-header.txt"
tail -n +2 object/A-19-4-7-3327words.txt > "$T/want-words.txt"
tail -n +2 "$T/rr-out.txt" > "$T/got-words.txt"
echo "rebuilt file sha256 $(sha "$T/rr-out.txt")"
echo "header: $(cat "$T/got-header.txt")"
if cmp -s "$T/want-header.txt" "$T/got-header.txt" && cmp -s "$T/want-words.txt" "$T/got-words.txt"; then
  echo "equals the object byte for byte, apart from the --rounds value in the header line"
  echo PASS
else
  echo "the output file differs from the object"
  echo FAIL
  exit 1
fi
