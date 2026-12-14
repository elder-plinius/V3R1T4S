#!/bin/sh
set -eu
if ! python3 -B verify-it-yourself/lift.py object/code.json 17 701770683705 2050c2ad90c5a74295edb09282b05dc71adc0a997261a0744e02ad1506527ee0
then
    echo FAIL
    exit 1
fi
echo PASS
