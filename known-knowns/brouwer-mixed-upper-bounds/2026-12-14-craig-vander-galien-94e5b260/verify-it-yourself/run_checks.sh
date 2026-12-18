#!/bin/sh
# Run from the package root. Keep the last line unambiguous on errors.
if python3 -I -B verify-it-yourself/check.py; then
    echo PASS
else
    echo FAIL
    exit 1
fi
