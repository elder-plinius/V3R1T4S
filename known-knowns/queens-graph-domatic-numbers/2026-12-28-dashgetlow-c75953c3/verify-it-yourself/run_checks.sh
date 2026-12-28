#!/bin/sh
set -u
if python3 -B verify-it-yourself/geometry.py object/board.txt; then
    echo PASS
else
    echo FAIL
    exit 1
fi
