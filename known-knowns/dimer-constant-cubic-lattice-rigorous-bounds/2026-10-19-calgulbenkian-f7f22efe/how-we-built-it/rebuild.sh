#!/bin/sh
# Rebuild the object (cert_4d_332.txt) from hypercubic_d4.c in a fresh working directory, then check the result.
#
# Usage, from the package folder:
#     sh how-we-built-it/rebuild.sh WORKDIR    WORKDIR must be empty or not exist yet; keep it outside the package
#     sh how-we-built-it/rebuild.sh            works in a new temporary directory and prints its name
#
# Needs a C compiler named cc (libc, libm and pthreads only) and python3 3.8 or later.  The program takes no
# arguments, starts 14 threads and runs for about one second; the check of the rebuilt file takes about 15 seconds.
#
# The program writes its certificates into a folder results/ under the working directory.  It does not create that
# folder, and when it cannot open an output file it skips the write and still ends with status 0.  So this script
# creates results/ first and afterwards requires the output file to exist, to hold 1404 data rows and to pass the
# exact check.  The last line is REBUILD OK (exit status 0) or REBUILD FAILED (exit status 1).
set -u
SRC=$(cd "$(dirname "$0")" && pwd) || exit 1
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
echo "== build: cc -O2 -o hypercubic_d4 hypercubic_d4.c -lpthread -lm"
cc -O2 -o hypercubic_d4 "$SRC/hypercubic_d4.c" -lpthread -lm || fail "the build command failed"
echo "== mkdir -p results"
mkdir -p results || fail "cannot create results/"
echo "== run: ./hypercubic_d4"
./hypercubic_d4 || fail "the program ended with an error status"
OUT=results/cert_4d_332.txt
echo "== check the output $OUT"
if [ ! -s "$OUT" ]; then fail "the program did not write $OUT"; fi
python3 -I "$SRC/check_rebuilt.py" "$OUT" || fail "the rebuilt file did not pass the check"
echo "REBUILD OK"
