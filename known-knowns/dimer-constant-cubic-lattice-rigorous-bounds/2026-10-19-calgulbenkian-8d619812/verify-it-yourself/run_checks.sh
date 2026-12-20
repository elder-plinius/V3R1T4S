#!/bin/sh
# Integrity first: every object/ file must match the package SHA256SUMS.
_PKG=$(cd "$(dirname "$0")/.." && pwd)
if command -v shasum >/dev/null 2>&1; then _S="shasum -a 256"; else _S="sha256sum"; fi
( cd "$_PKG" && grep "  object/" SHA256SUMS > "${TMPDIR:-/tmp}/objsums.$$" && $_S -c "${TMPDIR:-/tmp}/objsums.$$" >/dev/null 2>&1 ) || { echo "object file sha256 MISMATCH against SHA256SUMS"; echo "FAIL"; exit 1; }
echo "all object/ files match SHA256SUMS"
# Checks for the l3 upper bound at (5,5).  python3 (3.8 or later), standard library only.
# The claim needs all 13 sectors.  The last line is ALL CHECKS PASS only when all 13 sectors were checked and every
# check passed; any failure, and any run that did not cover all 13 sectors, ends with a nonzero exit status.
# With a working C compiler (cc; libc and pthreads only): Python checks the object (sha256), the trace identity,
#   property C and SECTOR 12 (the headline sector) exactly; cwsec.c then checks all 13 sectors (sector 12 with the
#   shipped vector, sectors 0..11 with sectors/*.txt).
# Without a working C compiler: Python checks all 13 sectors itself (slow: tens of minutes).
# CW_SMALL=1 makes Python check all 13 sectors even when a compiler is found.
# CW_PROCS=n sets the number of Python worker processes (default: all CPUs).
cd "$(dirname "$0")" || exit 1
T=$(mktemp -d) || exit 1
cleanup() {
  python3 -I -c "
import os,sys
d=sys.argv[1]
for f in os.listdir(d): os.remove(os.path.join(d,f))
os.rmdir(d)" "$T"
}
fail() { echo "$1"; cleanup; echo "SOME CHECK FAILED"; exit 1; }
if command -v cc >/dev/null 2>&1 && cc -O2 -o "$T/cwsec" cwsec.c -lpthread 2>/dev/null; then
  python3 -I check_main.py; PY=$?
  # Exit status of check_main.py: 0 = it checked all 13 sectors and all passed; 3 = its checks passed but it covered
  # sector 12 only (the C program below covers all 13); anything else = a check failed.
  if [ "$PY" -ne 0 ] && [ "$PY" -ne 3 ]; then fail "the Python checks failed (exit status $PY)"; fi
  cat ../object/cert_he_55_converged_sector12.txt.part1 ../object/cert_he_55_converged_sector12.txt.part2 ../object/cert_he_55_converged_sector12.txt.part3 > "$T/cert12.txt"
  "$T/cwsec" check 5 5 12 "$T/cert12.txt" > "$T/c.out" || fail "the C check of sector 12 failed"
  grep -E '^(CHECK sector|LISTED)' "$T/c.out"
  for i in 0 1 2 3 4 5 6 7 8 9 10 11; do
    "$T/cwsec" check 5 5 $i sectors/vec_55_s$i.txt > "$T/s.out" || fail "the C check of sector $i failed"
    grep -E '^CHECK sector' "$T/s.out" >> "$T/c.out" || fail "the C check of sector $i printed no result"
  done
  python3 -I c_aggregate.py "$T/c.out" || fail "the C results do not confirm the bound over all 13 sectors"
else
  echo "NOTE no working C compiler: Python checks all 13 sectors (slow, tens of minutes)"
  CW_SMALL=1 python3 -I check_main.py; PY=$?
  if [ "$PY" -ne 0 ]; then fail "the Python checks failed or did not cover all 13 sectors (exit status $PY)"; fi
fi
cleanup
echo "ALL CHECKS PASS"
