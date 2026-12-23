# Receipts (real output)

Runs of 2026-12-21, after the review fixes, with python3 3.9.6 on macOS (Darwin, arm64), on a 28-core Apple M3 Ultra. Runs 1, 2a, 2b, 2c and 3 were going at the same time. Runs 1 to 3 are the real output of `sh verify-it-yourself/run_checks.sh`, then the time taken and the exit status of the script. In the runs after the first, the lines that run 1 also printed are left out (and the `elapsed` line); nothing else is cut.

## 1. Full run of the shipped package

Both agreement metrics, for the stored and for the recomputed values, and the matched terms of the OEIS A195102 table extract are as expected.

```
== reassemble the object from its 6 numbered parts and check sha256 (whole file first)
whole file sha256 2fd7595e5467256b137eb202bfcfe1ddbae3bc843bb6df1a8b601ea40ecd1ca6 ; PARTS.sha256 says 2fd7595e5467256b137eb202bfcfe1ddbae3bc843bb6df1a8b601ea40ecd1ca6 ; INDEX.csv says 2fd7595e5467256b137eb202bfcfe1ddbae3bc843bb6df1a8b601ea40ecd1ca6 ; parts checked: 6, bad: 0
== z4_check.py: residuals at 1300 digits, two resolutions; both agreement metrics and the OEIS table terms tested against expected counts (about 30 s)
== resolution N1: 1070 Chebyshev coefficients for phi, 1070 for psi
alpha = 1/phi(1) = -1.6903029714052448533437801503241613482282780597095619666824232634497392
fixed-point residuals phi(u)*phi(1) - phi(v) at 31 points: largest in absolute value 1.309e-1092
delta from the eigen-equation at u = 10/31: 7.284686217073343364308930567995553069478046619799790659072121
eigen-equation residuals (L psi)(u) - delta psi(u) at the same 31 points: largest in absolute value -7.682e-1088
  psi(0) = 1.00000000000000000000 ; largest |psi(u)| at the test points 1.000
== resolution N2: 1100 Chebyshev coefficients for phi, 1100 for psi
alpha = 1/phi(1) = -1.6903029714052448533437801503241613482282780597095619666824232634497392
fixed-point residuals phi(u)*phi(1) - phi(v) at 31 points: largest in absolute value -1.264e-1100
delta from the eigen-equation at u = 10/31: 7.284686217073343364308930567995553069478046619799790659072121
eigen-equation residuals (L psi)(u) - delta psi(u) at the same 31 points: largest in absolute value -8.762e-1100
  psi(0) = 1.00000000000000000000 ; largest |psi(u)| at the test points 1.000
== the two resolutions (1070 and 1100 coefficients; the larger is 2.80 % bigger): agreement under two named metrics
metric shared_prefix_decimals: the number of leading decimal places (after the decimal point) that are digit for digit the same in the two values
metric gap_decimals: floor(-log10 |value_N1 - value_N2|)
fact rounded_equal_places: the two values are equal when rounded to k decimal places for every k up to this number, and differ when rounded to one place more
alpha_4, values stored in the object: shared_prefix_decimals 1085 (first differing decimal: 1086); gap_decimals 1085 (|N1 - N2| ~ 1e-1086); rounded_equal_places 1085
alpha_4, values recomputed from the coefficients: shared_prefix_decimals 1085 (first differing decimal: 1086); gap_decimals 1085 (|N1 - N2| ~ 1e-1086); rounded_equal_places 1085
delta_4, values stored in the object: shared_prefix_decimals 1082 (first differing decimal: 1083); gap_decimals 1084 (|N1 - N2| ~ 1e-1085); rounded_equal_places 1084
delta_4, values recomputed from the coefficients: shared_prefix_decimals 1082 (first differing decimal: 1083); gap_decimals 1084 (|N1 - N2| ~ 1e-1085); rounded_equal_places 1084
printed alpha_4_N1 (1100 decimals) vs computed |alpha|: agree to 1e-1100; printed delta_4_N1 vs computed delta: agree to 1e-1088
printed alpha_4_N2 (1100 decimals) vs computed |alpha|: agree to 1e-1101; printed delta_4_N2 vs computed delta: agree to 1e-1100
worst fixed-point residual over both resolutions ~ 1e-1092; worst eigen-equation residual ~ 1e-1088
counts stated in the object (agreeing_decimals_alpha_4, agreeing_decimals_delta_4): 1085, 1082; recomputed values: gap_decimals 1085, 1084; shared_prefix_decimals 1085, 1082
expected counts (alpha_4: shared_prefix_decimals 1085, gap_decimals 1085, rounded_equal_places 1085; delta_4: 1082, 1084, 1084), tested on the stored and on the recomputed values: all 12 counts as expected
smallest count under either metric: 1082 (the p2 threshold is 1000 decimals)
Thurlby thesis table 4.6, alpha_4: 330 decimals transcribed; leading characters equal to this computation: 332 of 332
Thurlby thesis table 4.6, delta_4: 324 decimals transcribed; leading characters equal to this computation: 326 of 326
OEIS A195102 data field as saved on 2026-10-19: 49 digits, leading digits equal to |alpha_4| of this computation: 49
OEIS A195102 table extract as fetched on 2026-12-21: 1200 terms read; a(1) is the integer part of |alpha_4|
  stored alpha_4_N1 (1101 digits compared, counting the integer part): leading table terms equal: 1086 (first mismatch at term 1087: 1 here, 2 in the table)
  |alpha| recomputed from the N1 coefficients (1200 digits compared, counting the integer part): leading table terms equal: 1086 (first mismatch at term 1087: 1 here, 2 in the table)
  stored alpha_4_N2 (1101 digits compared, counting the integer part): leading table terms equal: 1101 (every stored digit)
  |alpha| recomputed from the N2 coefficients (1200 digits compared, counting the integer part): leading table terms equal: 1100 (first mismatch at term 1101: 8 here, 9 in the table)
expected matched terms (stored N1 1086, N2 1101; recomputed N1 1086, N2 1100): as expected
alpha_4 = -1.690302971405244853343780150324161348228278059709561966682423...
delta_4 = +7.284686217073343364308930567995553069478046619799790659072121...
elapsed 30.4 s
RESULT PASS
== negative control: one Chebyshev coefficient of the first resolution changed by 1e-900; the check must FAIL
negative control rejected as expected: worst fixed-point residual over both resolutions ~ 1e-900; worst eigen-equation residual ~ 1e-898
ALL CHECKS PASS
real 61.17
user 60.90
sys 0.10
exit status: 0
```

## 2. A wrong expected count cannot pass

These three runs used copies of the package with one expected count changed in `verify-it-yourself/z4_check.py`. The shipped files are unchanged.

### 2a. Expected shared_prefix_decimals of delta_4 changed from 1082 to 1084

```
== reassemble the object from its 6 numbered parts and check sha256 (whole file first)
== z4_check.py: residuals at 1300 digits, two resolutions; both agreement metrics and the OEIS table terms tested against expected counts (about 30 s)
== resolution N1: 1070 Chebyshev coefficients for phi, 1070 for psi
== resolution N2: 1100 Chebyshev coefficients for phi, 1100 for psi
== the two resolutions (1070 and 1100 coefficients; the larger is 2.80 % bigger): agreement under two named metrics
expected counts (alpha_4: shared_prefix_decimals 1085, gap_decimals 1085, rounded_equal_places 1085; delta_4: 1084, 1084, 1084), tested on the stored and on the recomputed values: MISMATCH: delta_4 stored shared_prefix_decimals: measured 1082, expected 1084; delta_4 recomputed shared_prefix_decimals: measured 1082, expected 1084
RESULT FAIL
== negative control: one Chebyshev coefficient of the first resolution changed by 1e-900; the check must FAIL
negative control rejected as expected: worst fixed-point residual over both resolutions ~ 1e-900; worst eigen-equation residual ~ 1e-898
FAIL
real 60.83
user 60.59
sys 0.10
exit status: 1
```

### 2b. Expected gap_decimals of delta_4 changed from 1084 to 1082

```
== reassemble the object from its 6 numbered parts and check sha256 (whole file first)
== z4_check.py: residuals at 1300 digits, two resolutions; both agreement metrics and the OEIS table terms tested against expected counts (about 30 s)
== resolution N1: 1070 Chebyshev coefficients for phi, 1070 for psi
== resolution N2: 1100 Chebyshev coefficients for phi, 1100 for psi
== the two resolutions (1070 and 1100 coefficients; the larger is 2.80 % bigger): agreement under two named metrics
expected counts (alpha_4: shared_prefix_decimals 1085, gap_decimals 1085, rounded_equal_places 1085; delta_4: 1082, 1082, 1084), tested on the stored and on the recomputed values: MISMATCH: delta_4 stored gap_decimals: measured 1084, expected 1082; delta_4 recomputed gap_decimals: measured 1084, expected 1082
RESULT FAIL
== negative control: one Chebyshev coefficient of the first resolution changed by 1e-900; the check must FAIL
negative control rejected as expected: worst fixed-point residual over both resolutions ~ 1e-900; worst eigen-equation residual ~ 1e-898
FAIL
real 60.89
user 60.68
sys 0.10
exit status: 1
```

### 2c. Expected matched table terms of the stored N2 value changed from 1101 to 1100

```
== reassemble the object from its 6 numbered parts and check sha256 (whole file first)
== z4_check.py: residuals at 1300 digits, two resolutions; both agreement metrics and the OEIS table terms tested against expected counts (about 30 s)
== resolution N1: 1070 Chebyshev coefficients for phi, 1070 for psi
== resolution N2: 1100 Chebyshev coefficients for phi, 1100 for psi
== the two resolutions (1070 and 1100 coefficients; the larger is 2.80 % bigger): agreement under two named metrics
expected matched terms (stored N1 1086, N2 1100; recomputed N1 1086, N2 1100): MISMATCH
RESULT FAIL
== negative control: one Chebyshev coefficient of the first resolution changed by 1e-900; the check must FAIL
negative control rejected as expected: worst fixed-point residual over both resolutions ~ 1e-900; worst eigen-equation residual ~ 1e-898
FAIL
real 60.85
user 60.63
sys 0.10
exit status: 1
```

## 3. A changed digit in the table extract cannot pass

This run used a copy of the package with one line of `the-record-we-beat/oeis_A195102_table_first_1200_terms.txt` changed from `500 3` to `500 4`. The checker reports the lower count of matched terms (499) and fails. The shipped file is unchanged.

```
== reassemble the object from its 6 numbered parts and check sha256 (whole file first)
== z4_check.py: residuals at 1300 digits, two resolutions; both agreement metrics and the OEIS table terms tested against expected counts (about 30 s)
== resolution N1: 1070 Chebyshev coefficients for phi, 1070 for psi
== resolution N2: 1100 Chebyshev coefficients for phi, 1100 for psi
== the two resolutions (1070 and 1100 coefficients; the larger is 2.80 % bigger): agreement under two named metrics
  stored alpha_4_N1 (1101 digits compared, counting the integer part): leading table terms equal: 499 (first mismatch at term 500: 3 here, 4 in the table)
  |alpha| recomputed from the N1 coefficients (1200 digits compared, counting the integer part): leading table terms equal: 499 (first mismatch at term 500: 3 here, 4 in the table)
  stored alpha_4_N2 (1101 digits compared, counting the integer part): leading table terms equal: 499 (first mismatch at term 500: 3 here, 4 in the table)
  |alpha| recomputed from the N2 coefficients (1200 digits compared, counting the integer part): leading table terms equal: 499 (first mismatch at term 500: 3 here, 4 in the table)
expected matched terms (stored N1 1086, N2 1101; recomputed N1 1086, N2 1100): MISMATCH
RESULT FAIL
== negative control: one Chebyshev coefficient of the first resolution changed by 1e-900; the check must FAIL
negative control rejected as expected: worst fixed-point residual over both resolutions ~ 1e-900; worst eigen-equation residual ~ 1e-898
FAIL
real 61.01
user 60.77
sys 0.10
exit status: 1
```

## 4. The negative control, run directly

Run 1 shows the wrapper's negative control in one line. This is the full checker on the same changed object (the whole object with `c_coeffs_N1[5]` raised by 1e-900), called as `python3 -I verify-it-yourself/z4_check.py` with the changed object as its one argument, then its exit status. The stored values are unchanged in that object, so only the recomputed values move. Lines that run 1 also printed are left out.

```
== resolution N1: 1070 Chebyshev coefficients for phi, 1070 for psi
fixed-point residuals phi(u)*phi(1) - phi(v) at 31 points: largest in absolute value 5.436e-900
eigen-equation residuals (L psi)(u) - delta psi(u) at the same 31 points: largest in absolute value -3.898e-898
== resolution N2: 1100 Chebyshev coefficients for phi, 1100 for psi
== the two resolutions (1070 and 1100 coefficients; the larger is 2.80 % bigger): agreement under two named metrics
alpha_4, values recomputed from the coefficients: shared_prefix_decimals 898 (first differing decimal: 899); gap_decimals 899 (|N1 - N2| ~ 1e-900); rounded_equal_places 899
delta_4, values recomputed from the coefficients: shared_prefix_decimals 897 (first differing decimal: 898); gap_decimals 898 (|N1 - N2| ~ 1e-899); rounded_equal_places 896
printed alpha_4_N1 (1100 decimals) vs computed |alpha|: agree to 1e-900; printed delta_4_N1 vs computed delta: agree to 1e-899
worst fixed-point residual over both resolutions ~ 1e-900; worst eigen-equation residual ~ 1e-898
counts stated in the object (agreeing_decimals_alpha_4, agreeing_decimals_delta_4): 1085, 1082; recomputed values: gap_decimals 899, 898; shared_prefix_decimals 898, 897
expected counts (alpha_4: shared_prefix_decimals 1085, gap_decimals 1085, rounded_equal_places 1085; delta_4: 1082, 1084, 1084), tested on the stored and on the recomputed values: MISMATCH: alpha_4 recomputed shared_prefix_decimals: measured 898, expected 1085; alpha_4 recomputed gap_decimals: measured 899, expected 1085; alpha_4 recomputed rounded_equal_places: measured 899, expected 1085; delta_4 recomputed shared_prefix_decimals: measured 897, expected 1082; delta_4 recomputed gap_decimals: measured 898, expected 1084; delta_4 recomputed rounded_equal_places: measured 896, expected 1084
smallest count under either metric: 897 (the p2 threshold is 1000 decimals)
RESULT FAIL
exit status: 1
```
