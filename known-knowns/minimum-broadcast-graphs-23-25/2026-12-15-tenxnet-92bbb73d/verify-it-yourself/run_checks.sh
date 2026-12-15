#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
object=object/bcast_n23_e33.json
ok=1
python3 verify-it-yourself/check_schedules.py "$object" 23 33 5 || ok=0
python3 verify-it-yourself/check_exhaustive.py "$object" 23 33 5 || ok=0
if [ "$ok" = 1 ]; then
    echo PASS
    exit 0
fi
echo FAIL
exit 1
