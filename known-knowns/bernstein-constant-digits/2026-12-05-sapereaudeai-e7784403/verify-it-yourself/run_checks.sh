#!/bin/sh
# Run from the package folder:
#
#     sh verify-it-yourself/run_checks.sh
#
# Standard library Python 3.8 or newer, nothing else. The last line printed is PASS or FAIL.
# See verify-it-yourself/RECEIPTS.md for the measured time on the machine this was built on,
# and allow up to 15 minutes on a slower one. Nearly all of it is section 1, the rigorous
# interval check of twelve full certificates at 900 digits of working precision; the
# exact-rational extrapolations are cheap by comparison, about a tenth of a second each.
# The cost is exact-integer bracket checks on polynomials of degree up to 800, plus about
# seventy-five exact-rational extrapolations over node sets of 70 to 250 points: the claim
# itself, the condition (c) witnesses, the design-provenance checks of sections 5 to 7, the
# margin derivation of section 8, the condition (c) step applied in section 9 to a design that
# contradicts the claim, and in section 10 every adjacent design that licenses exactly as many
# decimals as the claim and disagrees with it, each with its own +20% version.
set -u

# Pick an interpreter that actually STARTS, not merely one that is on PATH. On Windows a stock
# machine has a `python3` that is the Microsoft Store installer stub: `command -v python3`
# succeeds, the stub then prints "Python was not found" and exits 49, and a check that tested
# only for the name's presence would report this package as broken on that machine. So each
# candidate is asked to run a trivial program before it is accepted. Set PYTHON to override.
PY=""
for cand in ${PYTHON:+"$PYTHON"} python3 python py; do
    if command -v "$cand" >/dev/null 2>&1 \
       && "$cand" -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" \
          >/dev/null 2>&1; then
        PY="$cand"
        break
    fi
done
if [ -z "$PY" ]; then
    echo "run_checks.sh: no working Python 3.8+ found. Tried PYTHON, python3, python, py." >&2
    echo "run_checks.sh: set PYTHON to an interpreter and run this again." >&2
    echo "FAIL"
    exit 1
fi

DIR=$(dirname "$0")
exec "$PY" "$DIR/verify.py"
