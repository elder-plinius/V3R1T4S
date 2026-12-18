#!/bin/sh
set -eu
if ! python3 -B verify-it-yourself/check.py; then
    echo FAIL
    exit 1
fi
echo PASS
