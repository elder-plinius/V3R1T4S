#!/bin/sh
set -eu
if ! python3 -B verify-it-yourself/lift.py object/code.json 12 21261465 f8b3e0dbfb76f7856ff63a3fdef36c9159a98ce212efdf589b476f27eef68b84
then
    echo FAIL
    exit 1
fi
echo PASS
