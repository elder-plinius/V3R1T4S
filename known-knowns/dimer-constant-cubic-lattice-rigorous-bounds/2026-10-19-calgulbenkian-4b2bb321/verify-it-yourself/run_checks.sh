#!/bin/sh
# Integrity first: every object/ file must match the package SHA256SUMS.
_PKG=$(cd "$(dirname "$0")/.." && pwd)
if command -v shasum >/dev/null 2>&1; then _S="shasum -a 256"; else _S="sha256sum"; fi
( cd "$_PKG" && grep "  object/" SHA256SUMS > "${TMPDIR:-/tmp}/objsums.$$" && $_S -c "${TMPDIR:-/tmp}/objsums.$$" >/dev/null 2>&1 ) || { echo "object file sha256 MISMATCH against SHA256SUMS"; echo "FAIL"; exit 1; }
echo "all object/ files match SHA256SUMS"
# Reproduction of He's Table 2 (12 entries).  Python 3.8+ standard library for 11 entries; the (5,5) entry at p = 2
# uses cwsec.c (needs a C compiler; libc and pthreads only) for all 13 sectors.
# The last line is ALL CHECKS PASS, with exit status 0, only when all 12 entries were checked and are correct.
# A failed check ends SOME CHECK FAILED with exit status 1.  A run that covers fewer than 12 entries and finds no
# error (CW_QUICK=1 skips the slowest entry, (5,4); without a working C compiler the (5,5) entry cannot be checked)
# ends INCOMPLETE with exit status 3.  The exit status of this script is the exit status of the checker.
cd "$(dirname "$0")" || exit 1
T=$(mktemp -d) || exit 1
R=1
if command -v cc >/dev/null 2>&1 && cc -O2 -o "$T/cwsec" cwsec.c -lpthread 2>/dev/null; then
  if "$T/cwsec" iter 5 5 2 > "$T/iter55.txt"; then
    "$T/cwsec" iter 4 4 4 | grep 'sector=8 p=4' | head -1
    python3 -I check_table2.py "$T/iter55.txt"; R=$?
  else
    echo "the C program failed on the (5,5) entry"; echo "SOME CHECK FAILED"; R=1
  fi
else
  echo "NOTE no working C compiler: the (5,5) entry cannot be checked, so at most 11 of the 12 entries are covered"
  python3 -I check_table2.py; R=$?
fi
python3 -I -c "
import os,sys
d=sys.argv[1]
for f in os.listdir(d): os.remove(os.path.join(d,f))
os.rmdir(d)" "$T"
exit $R
