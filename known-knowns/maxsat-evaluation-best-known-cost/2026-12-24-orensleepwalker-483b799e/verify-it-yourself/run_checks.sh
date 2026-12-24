#!/bin/sh
# From the package folder: sh verify-it-yourself/run_checks.sh   (needs python3 and a network connection; downloads about 145 MB)
# For each of the 1 rows: sha256 of the assignment, download and sha256 of the instance, then verify.py: every variable assigned once,
# every hard clause satisfied, the stated cost, and a cost strictly below best_known_cost. Last line: PASS or FAIL.
exec python3 verify-it-yourself/check_all.py
