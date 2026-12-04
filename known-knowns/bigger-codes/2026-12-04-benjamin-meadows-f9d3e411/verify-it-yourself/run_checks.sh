#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
# Last line: PASS or FAIL.
ok=1
echo "== exact check of the code against the table cell"
python3 verify-it-yourself/check_cw.py object/A-22-4-7-8348words.txt 22 4 7 8348 8338 10032 f9d3e41194c5bbce69935f8ddc41df0716d336e2d89335a2e8e9cf379db92024 || ok=0
echo "== planted bugs (each must be rejected)"
python3 verify-it-yourself/planted_bugs.py object/A-22-4-7-8348words.txt 22 4 7 8348 8338 10032 || ok=0
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
