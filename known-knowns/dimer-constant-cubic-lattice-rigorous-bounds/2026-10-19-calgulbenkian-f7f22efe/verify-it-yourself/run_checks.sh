#!/bin/sh
# Integrity first: every object/ file must match the package SHA256SUMS.
_PKG=$(cd "$(dirname "$0")/.." && pwd)
if command -v shasum >/dev/null 2>&1; then _S="shasum -a 256"; else _S="sha256sum"; fi
( cd "$_PKG" && grep "  object/" SHA256SUMS > "${TMPDIR:-/tmp}/objsums.$$" && $_S -c "${TMPDIR:-/tmp}/objsums.$$" >/dev/null 2>&1 ) || { echo "object file sha256 MISMATCH against SHA256SUMS"; echo "FAIL"; exit 1; }
echo "all object/ files match SHA256SUMS"
# Z^4 dimer bound at (3,3,2).  Python 3.8+ standard library only.  About 6 minutes.
# The last line is ALL CHECKS PASS, with exit status 0, only when every step ran and held, the comparison of all ten
# sectors included.  A failed check ends SOME CHECK FAILED with exit status 1.  CW_QUICK=1 skips the all-sector
# iteration (about 25 seconds remain); such a run cannot confirm the bound and ends INCOMPLETE with exit status 3.
# The exit status of this script is the exit status of the checker.
cd "$(dirname "$0")" || exit 1
python3 -I check_z4.py
exit $?
