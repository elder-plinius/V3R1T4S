#!/bin/sh
# Rebuild the object (cert_md_h3_54.txt) from cubic_md_h3.c in a fresh working directory, then check the result.
#
# Usage, from the package folder:
#     sh how-we-built-it/rebuild.sh WORKDIR    WORKDIR must be empty or not exist yet; keep it outside the package
#     sh how-we-built-it/rebuild.sh            works in a new temporary directory and prints its name
#
# Needs a C compiler named cc (libc and libm only) and python3 3.8 or later; about 1 GB of memory.  The program
# takes no arguments and runs on one thread for about two minutes (it also recomputes seven smaller cross-sections);
# the check of the rebuilt file takes about 20 seconds.
#
# The program writes its certificates into a folder results/ under the working directory.  It does not create that
# folder, and when it cannot open an output file it skips the write and still ends with status 0.  So this script
# creates results/ first and afterwards requires the output file to exist, to hold 52488 data rows and to give the
# claimed ratio 1891821269973664/281869529 in the package checker.  The last line is REBUILD OK (exit status 0) or
# REBUILD FAILED (exit status 1).
set -u
SRC=$(cd "$(dirname "$0")" && pwd) || exit 1
VER=$(cd "$SRC/../verify-it-yourself" && pwd) || exit 1
fail() { echo "$1"; echo "REBUILD FAILED"; exit 1; }
if [ $# -ge 1 ]; then
  W=$1
  mkdir -p "$W" || fail "cannot create the working directory"
  if [ -n "$(ls -A "$W")" ]; then fail "the working directory is not empty; use a fresh one"; fi
else
  W=$(mktemp -d) || fail "cannot create a temporary working directory"
  echo "working directory: $W"
fi
cd "$W" || fail "cannot enter the working directory"
echo "== build: cc -O2 -o cubic_md_h3 cubic_md_h3.c -lm"
cc -O2 -o cubic_md_h3 "$SRC/cubic_md_h3.c" -lm || fail "the build command failed"
echo "== mkdir -p results"
mkdir -p results || fail "cannot create results/"
echo "== run: ./cubic_md_h3   (about two minutes)"
./cubic_md_h3 || fail "the program ended with an error status"
OUT=results/cert_md_h3_54.txt
echo "== check the output $OUT"
if [ ! -s "$OUT" ]; then fail "the program did not write $OUT"; fi
ROWS=$(grep -c -v '^#' "$OUT")
echo "data rows: $ROWS (expected 52488)"
if [ "$ROWS" != 52488 ]; then fail "wrong number of data rows"; fi
H3_TMP="$PWD/check_tmp" python3 -I "$VER/check_h3.py" 5 4 "$OUT" 1891821269973664 281869529 0.7859681 || fail "the rebuilt file did not pass the exact check"
python3 -I "$VER/assemble.py" object_whole.txt > /dev/null || fail "cannot reassemble the shipped object for the comparison"
if cmp -s "$OUT" object_whole.txt; then
  echo "the rebuilt file is byte-identical to the shipped object (its two parts joined)"
else
  echo "the rebuilt file DIFFERS in bytes from the shipped object; it passed the exact check, so it is a different valid certificate of the same ratio"
fi
echo "REBUILD OK"
