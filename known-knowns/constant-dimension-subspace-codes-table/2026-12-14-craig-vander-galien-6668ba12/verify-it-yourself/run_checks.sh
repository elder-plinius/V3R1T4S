#!/bin/sh
set -eu
if ! python3 -B verify-it-yourself/lift.py object/code.json 19 44915822950957 6668ba12bb393b94ef835ec0e584fa97a653378f3b599b7eb298a59082ca4fcd
then
    echo FAIL
    exit 1
fi
echo PASS
