#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -eu
if [ ! -f object/binpolymult_n18_433.slp ]; then echo "missing object" >&2; echo FAIL; exit 1; fi
if ! sha256sum -c verify-it-yourself/object.sha256; then echo FAIL; exit 1; fi
out1=$(python3 verify-it-yourself/check_polymult.py object/binpolymult_n18_433.slp 18) || true
echo "$out1"
if [ "$out1" != "n=18 AND=162 XOR=271 gates=433 OK" ]; then echo FAIL; exit 1; fi
out2=$(python3 verify-it-yourself/check_matrix.py object/binpolymult_n18_433.slp 18 | tr '\n' ' ') || true
echo "$out2"
if [ "$out2" != "and=162 xor=271 gates=433 bad_outputs=0 RESULT OK " ]; then echo FAIL; exit 1; fi
echo PASS
