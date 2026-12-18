#!/bin/sh
# Rebuild the object from its two start codes, replaying all four steps of how-we-built-it/COMMANDS.md: the 7954-word
# code the table hosts for this cell (downloaded from the table's site, or read from a local copy given as the first
# argument; written there as hexadecimal numbers, decoded here to sorted 0/1 rows and pinned by sha256) and our
# 7891-word code of pull request #1348 (how-we-built-it/start-own-7891words.txt). Run from the package folder:
#   sh how-we-built-it/rebuild.sh            (downloads https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7954H with curl)
#   sh how-we-built-it/rebuild.sh FILE       (FILE: a local copy of that file, or any file of the same 7954 words as
#                                             hexadecimal numbers, one per line, such as the object of pull request #1394)
# Needs a C++17 compiler and Python 3. One core; one run took about 20 seconds. It checks the sha256 of both start
# files, compiles chainarw.cpp, lays out the folder the original commands ran in (work/src, work/run, work/cells and
# inputs/starts beside work), runs the four commands with the original arguments from work/, checks every
# intermediate file against the original run's file and compares the final output with the object byte for byte.
# Prints each program's output, the shell's `times` and the start and end times (UTC). Last line: PASS or FAIL.
# Note: chainarw.cpp caches its adjacency table in /work/data/adj_25_6.bin when a folder /work/data exists (a path of
# the machine the search ran on); the cache only stores what the program would otherwise compute.
set -u
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
PKG=$(pwd)
H=$PKG/how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
bodysha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(b"".join(l for l in open(sys.argv[1],"rb") if not l.startswith(b"#"))).hexdigest())' "$1"; }
fail() { echo "$1"; echo FAIL; exit 1; }
check() { # file expected-sha256 label
  got=$(sha "$1"); [ "$got" = "$2" ] || fail "$3: sha256 $got differs from the original run's $2"
  echo "$3: sha256 $got (equals the original run's file)"
}
checkbody() { # file expected-sha256-of-the-words label
  got=$(bodysha "$1"); [ "$got" = "$2" ] || fail "$3: words differ from the original run's (sha256 $got, expected $2)"
  echo "$3: sha256 of the words $got (equals the original run's)"
}
mkdir -p "$T/inputs/starts" "$T/work/src" "$T/work/run/grid25" "$T/work/run/test" "$T/work/cells"
TABLE_URL=https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7954H
if [ $# -ge 1 ]; then
  cp "$1" "$T/table-hex.txt" || fail "cannot read $1"
  echo "table code read from the local file given"
else
  curl -sS -o "$T/table-hex.txt" "$TABLE_URL" || fail "download of $TABLE_URL failed"
  echo "table code downloaded from $TABLE_URL (sha256 $(sha "$T/table-hex.txt"))"
fi
# Each line other than "$BASE=16" is one word as a hexadecimal number; its binary expansion, padded on the left to 25
# digits, is the word. The decoded words are written in sorted order, one per line.
python3 -c '
import sys
rows = [l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith(("$", "#"))]
words = sorted(format(int(h, 16), "025b") for h in rows)
open(sys.argv[2], "w").write("".join(x + "\n" for x in words))
' "$T/table-hex.txt" "$T/inputs/starts/table-cw-25-4-6-7954.txt" || fail "decoding the table code failed"
cp "$H/start-own-7891words.txt" "$T/inputs/starts/own-cw-25-4-6-7891.txt"
check "$T/inputs/starts/table-cw-25-4-6-7954.txt" 3a07b4c81e3e41a58d729533b6bdf4942b7b693186a7bad7407e7dad33572f4f "start code, table (a25.4.6.7954H decoded)"
check "$T/inputs/starts/own-cw-25-4-6-7891.txt" 644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d "start code, ours (pull request #1348)"
cp "$H/chainarw.cpp" "$H/cwlib.hpp" "$H/merge2.py" "$T/work/src/"
cd "$T/work" || fail "cannot enter the work folder"
${CXX:-c++} -O2 -std=c++17 -o src/chainarw src/chainarw.cpp || fail "compile of chainarw failed"
times
step() { echo "== step $1 ($(date -u +%H:%M:%SZ))"; }

step "1: chained independent-set search from our 7891-word code, random seed 52, 12 rounds of 100000 iterations, drop 100 words every round, accept a loss of up to 3"
src/chainarw 25 6 ../inputs/starts/own-cw-25-4-6-7891.txt run/grid25/b_100_3 12 100000 52 100 1 3 || fail "step 1 failed"
times
# The original files' first lines name the folders of the machine the search ran on, so steps 1 and 3 compare the
# words, without the comment line.
checkbody run/grid25/b_100_3.best dcd8bf3d1741d3e97d67bfa40d19ba36a87c0277fc4c0bbfa42366ae9a16eec0 "step 1 output (best code, 7949 words)"

step "2: exact merge of the table's 7954-word code with the 7949-word code of step 1"
python3 src/merge2.py 25 6 ../inputs/starts/table-cw-25-4-6-7954.txt run/grid25/b_100_3.best run/m7955.tmp || fail "step 2 failed"
check run/m7955.tmp f05104c62d83a64f5681c5a239f864277f6d3c9579aecc4f6574c2bacb4ab94f "step 2 output (7955 words)"

step "3: chained independent-set search from the table's 7954-word code, random seed 33, 10 rounds of 100000 iterations, drop 100 words every round"
src/chainarw 25 6 ../inputs/starts/table-cw-25-4-6-7954.txt run/test/ch25tabd 10 100000 33 100 1 || fail "step 3 failed"
times
checkbody run/test/ch25tabd.final 8c764615c2b5480d7e0130d77f85b5ab5b2b20e5ad421da6674ba1d4646f3683 "step 3 output (final code, 7954 words)"

step "4: exact merge of the 7955-word code of step 2 with the 7954-word code of step 3"
python3 src/merge2.py 25 6 run/m7955.tmp run/test/ch25tabd.final cells/cw-25-4-6.txt || fail "step 4 failed"
times
echo "finished $(date -u +%Y-%m-%dT%H:%M:%SZ)"
if cmp -s cells/cw-25-4-6.txt "$PKG/object/A-25-4-6-7956words.txt"; then
  echo "step 4 output equals the object, byte for byte (sha256 $(sha cells/cw-25-4-6.txt))"
  echo PASS
else
  fail "step 4 output differs from the object"
fi
