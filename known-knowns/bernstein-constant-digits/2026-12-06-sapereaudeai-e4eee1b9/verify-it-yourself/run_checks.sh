#!/bin/sh
# Run from the package folder:
#
#     sh verify-it-yourself/run_checks.sh
#
# Standard library Python 3.8 or newer, nothing else. The last line printed is PASS or FAIL.
# See verify-it-yourself/RECEIPTS.md for the measured time on the machine this was built on.
#
# Where the time goes, measured rather than estimated. Nearly all of it is section 1, the
# rigorous interval check of full certificates at 900 digits of working precision, which costs
# about n^2 per row. Section 1 therefore checks every shipped row with n <= 128 plus the largest
# shipped row, which is thirteen of the nineteen shipped certificates. Measured whole-run cost on
# the build machine: 403 to 458 s over three runs, the spread being machine load - the two clean
# runs produced byte-identical output. Checking all nineteen would cost about 3.66x section 1's
# time (sum of n^2 is 199,678 over thirteen rows against 731,426 over nineteen), so roughly
# 1,400 s, against the kit's 900 s allowance per run, which it spends twice. So the six most
# expensive middle rows (n = 260, 268, 280, 312, 322, 336) are shipped for independent checking
# and are not interval-checked here. verify.py says so in its own output rather than leaving a
# reader to notice.
#
# The exact-rational work - the six determinations, the three condition (c) witnesses, the
# margin derivation, and the six contradicting designs each with its own +20% version - is
# cheap by comparison, about half a second per node block and about 40 s in total.
#
# 900 digits is measured, not chosen for comfort: at 800 the lower bound of the largest sample
# row cannot be certified, and verify.py would correctly report it as not certified.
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
exec "$PY" -B "$DIR/verify.py"
