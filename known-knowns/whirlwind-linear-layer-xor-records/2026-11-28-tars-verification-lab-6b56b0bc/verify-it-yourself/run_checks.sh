#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -eu
if [ ! -f object/Whirlwind_M1_158.slp ] || [ ! -f verify-it-yourself/Whirlwind_M1.txt ]; then
    echo "missing object or reference matrix" >&2
    echo FAIL
    exit 1
fi
if ! sha256sum -c verify-it-yourself/object.sha256; then
    echo FAIL
    exit 1
fi
out1=$(python3 verify-it-yourself/check_slp.py object/Whirlwind_M1_158.slp verify-it-yourself/Whirlwind_M1.txt)
echo "$out1"
if [ "$out1" != "gates=158 matches_matrix=True" ]; then
    echo FAIL
    exit 1
fi
out2=$(python3 verify-it-yourself/check2.py object/Whirlwind_M1_158.slp verify-it-yourself/Whirlwind_M1.txt)
echo "$out2"
if [ "$out2" != "xor_gates=158 mismatches=0 -> OK" ]; then
    echo FAIL
    exit 1
fi
echo PASS
