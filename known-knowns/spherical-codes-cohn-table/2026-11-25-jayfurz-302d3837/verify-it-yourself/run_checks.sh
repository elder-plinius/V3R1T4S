#!/bin/sh
# Run from the package folder:  sh verify-it-yourself/run_checks.sh
# Needs python3 with mpmath (PYTHON=... selects another interpreter).
# 1 the parts of the configuration are joined; 2 check_p3.py (mpmath only) checks the object in object/:
#   unit vectors, the 66 contact pairs and no others at the largest inner product (no rattler), the cosine
#   against the table value 0.806397613648, the rank of the contact system (numerically), the polynomial (primitive,
#   no proper factor over Q, |p(c*)|/|p'(c*)| <= 10^-(P2-20)) and E >= 1000. T1 (the table row) and T2c (the posted
#   coordinates) need the table's own files, which are not in the package, and are not checked here.
# Last line: PASS or FAIL.
PY=${PYTHON:-python3}
T=$(mktemp -d)
cat object/config_points_000_031.txt object/config_points_032_032.txt > "$T/config.txt"
$PY verify-it-yourself/check_p3.py --d 3 --N 33 --table-value 0.806397613648 --config "$T/config.txt" \
  --contacts object/contacts.txt --cosine object/cosine.txt --poly object/polynomial.txt > "$T/out.txt" 2>&1
r=$?
cat "$T/out.txt"
last=$(tail -n 1 "$T/out.txt")
rm -rf "$T"
if [ $r = 0 ] && [ "$last" = "CHECK_P3: PASS" ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
