#!/bin/sh
# run_checks.sh: checks of the certificate for row (3,36). Run from the claim folder:  sh code/run_checks.sh
# Needs python3 with mpmath (steps 2, 3), with numpy and python-flint (steps 4, 6, 7) and with python-flint (step 5).
# PYTHON=... selects the interpreter. The lattice search itself and the control runs are separate, longer commands (REPRODUCE.md).
#  1 the object files have the sha256 values listed in result/SHA256SUMS
#  2 code/check_p3.py (mpmath only) prints CHECK_P3: PASS
#  3 code/check_p3.py on a copy of the polynomial with one digit changed prints CHECK_P3: FAIL
#  4 code/refine.py, started again from the posted coordinates, reproduces result/config.txt, contacts.txt and
#    cosine.txt byte for byte, and its ball determinant excludes 0 (rank_ok True)
#  5 code/flint_check.py prints FLINT_CHECK: PASS
#  6 code/calibrate.sh: the same tools return the table's own polynomials for (3,19), (3,25), (3,26)
#  7 code/krawczyk_sym.py on result/ prints a last line that starts with KRAWCZYK_SYM: PASS
# Every step prints "ok <n>" or "FAIL <n>"; the last line is RUN_CHECKS: PASS only if no step failed.
PY=${PYTHON:-python3}
W=out/run_checks; mkdir -p $W
fail=0
say() { if [ "$1" = 0 ]; then echo "ok $2: $3"; else echo "FAIL $2: $3"; fail=1; fi; }

sha256sum -c result/SHA256SUMS > $W/step1.txt 2>&1; say $? 1 "sha256 of result/ files"

$PY code/check_p3.py --d 3 --N 36 --plain data/plain.txt --index data/index.html --posted data/coordinates_3_36.txt \
  --config result/config.txt --contacts result/contacts.txt --cosine result/cosine.txt --poly result/polynomial.txt > $W/step2.txt 2>&1
r=$?; [ "$(tail -n 1 $W/step2.txt)" = "CHECK_P3: PASS" ] || r=1; say $r 2 "independent check: $(tail -n 1 $W/step2.txt)"

$PY -c "
s=open('result/polynomial.txt').read()
i=s.index('*x^100')
d=s[i-1]
open('$W/polynomial_one_digit_changed.txt','w').write(s[:i-1]+('7' if d!='7' else '3')+s[i-1+1:])
"
$PY code/check_p3.py --d 3 --N 36 --plain data/plain.txt --index data/index.html --posted data/coordinates_3_36.txt \
  --config result/config.txt --contacts result/contacts.txt --cosine result/cosine.txt --poly $W/polynomial_one_digit_changed.txt > $W/step3.txt 2>&1
r=$?; if [ $r != 0 ] && [ "$(tail -n 1 $W/step3.txt)" = "CHECK_P3: FAIL" ]; then r=0; else r=1; fi; say $r 3 "one digit changed: $(tail -n 1 $W/step3.txt)"

$PY code/refine.py data/coordinates_3_36.txt --digits 17000 --out $W/refine_3_36 --export $W/export 2>&1 | grep -v RuntimeWarning > $W/step4.txt
r=0; for f in config.txt contacts.txt cosine.txt; do cmp -s $W/export/$f result/$f || r=1; done
grep -q "rank_ok True" $W/step4.txt || r=1; say $r 4 "refinement from the posted coordinates reproduces result/config.txt, contacts.txt and cosine.txt byte for byte, rank_ok True"

$PY code/flint_check.py result/polynomial.txt result/cosine.txt 2>&1 | grep -v RuntimeWarning > $W/step5.txt
[ "$(tail -n 1 $W/step5.txt)" = "FLINT_CHECK: PASS" ]; say $? 5 "$(tail -n 1 $W/step5.txt)"

PYTHON=$PY sh code/calibrate.sh . > $W/step6.txt 2>&1; say $? 6 "calibration on (3,19), (3,25), (3,26): $(grep -c 'identical to the polynomial in data/plain.txt: True' $W/step6.txt) of 3 identical to the table"

$PY code/krawczyk_sym.py 3 36 result 2>&1 | grep -v RuntimeWarning > $W/step7.txt
case "$(tail -n 1 $W/step7.txt)" in "KRAWCZYK_SYM: PASS"*) r=0;; *) r=1;; esac; say $r 7 "existence test: $(tail -n 1 $W/step7.txt | cut -c1-18)"

if [ $fail = 0 ]; then echo "RUN_CHECKS: PASS"; else echo "RUN_CHECKS: FAIL"; fi
exit $fail
