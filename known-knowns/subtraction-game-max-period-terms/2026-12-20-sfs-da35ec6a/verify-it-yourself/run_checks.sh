#!/bin/sh
set -u
if python3 -I -B verify-it-yourself/verify.py; then
    echo PASS
else
    echo FAIL
    exit 1
fi
