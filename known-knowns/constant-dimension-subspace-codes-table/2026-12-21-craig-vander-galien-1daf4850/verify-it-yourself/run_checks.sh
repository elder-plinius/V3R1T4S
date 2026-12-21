#!/bin/sh
set -eu
if ! python3 -I verify-it-yourself/verify_a2_843.py object/codewords.txt 1353
then
    echo FAIL
    exit 1
fi
if ! python3 -I verify-it-yourself/exterior.py object/codewords.txt 1353
then
    echo FAIL
    exit 1
fi
echo PASS
