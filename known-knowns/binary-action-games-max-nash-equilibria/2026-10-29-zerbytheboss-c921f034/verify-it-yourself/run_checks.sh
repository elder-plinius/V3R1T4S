#!/bin/sh
python3 -B verify-it-yourself/check_equilibria.py && \
python3 -B verify-it-yourself/independent_enumerate.py && \
echo "PASS"
