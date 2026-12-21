# Receipts (real output)

Runs of 2026-12-21, after the review fix, with python3 3.9.6 (standard library only) on an Apple M3 Ultra. Each block is one run: the command, its real output (standard output and standard error together), the time taken and the exit status. The commands were run from the package folder, or from the folder of the named copy of the package.

`check_gram.py` reports its findings as true or false values in one JSON line and ends with exit status 0, as it did before the fix; `run_checks.sh` reads that line and gives the verdict and the exit status.

## 1. The shipped object through the run script

From a clean copy of this package.

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (cd7ea151cb23cea573fc617f983c2ce21a340dda94ec30baf82c4180c170e347)
== check_gram.py: Gram conditions, positive definiteness, exact determinant, rational congruence, realised rows
{"file": "G49_p2.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": true, "Q_num_is_n_by_n_integers": true, "Q_Qt_equals_G_exactly": true, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
checker verdict: PASS 
== negative control: G with one off-diagonal pair changed must NOT pass
negative control rejected as expected
== negative control: Q_den = 0 with an all-zero Q_num (the undefined factor 0/0) must NOT pass the rational witness check
zero factor rejected as expected
ALL CHECKS PASS
elapsed: 0.6 s
exit status: 0
```

## 2. The zero pair, directly in the checker

These runs call the checker directly, so the file hash plays no part in them.

### 2a. In memory, on the shipped object

`--zero-factor` replaces `Q_den` by 0 and `Q_num` by the 49 x 49 zero matrix after the file is read. This is the control that `run_checks.sh` runs.

```
$ python3 -I verify-it-yourself/check_gram.py object/G49_p2.json 635974777627126753067532288 the-record-we-beat/records.json --zero-factor
{"file": "G49_p2.json", "n": 49, "zero_factor_control": "Q_den replaced by 0 and Q_num by the n x n zero matrix", "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": false, "Q_num_is_n_by_n_integers": true, "Q_Qt_equals_G_exactly": false, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
elapsed: 0.1 s
exit status: 0
```

### 2b. On a changed copy of the object file

The file is a copy of `object/G49_p2.json` with `Q_den` set to 0 and `Q_num` set to the 49 x 49 zero matrix. It was written to a folder beside the package for this test. That folder is not part of the package, and the shipped object is unchanged.

```
$ python3 -I verify-it-yourself/check_gram.py ../malformed/zero_den_zero_num.json 635974777627126753067532288 the-record-we-beat/records.json
{"file": "zero_den_zero_num.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": false, "Q_num_is_n_by_n_integers": true, "Q_Qt_equals_G_exactly": false, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
elapsed: 0.2 s
exit status: 0
```

### 2c. The same file with the checker as it was before the fix

For comparison, the same command with the reviewed `check_gram.py`. It reported `"Q_Qt_equals_G_exactly": true` for the undefined factor. This is the gap the review found.

```
$ python3 -I verify-it-yourself/check_gram.py ../malformed/zero_den_zero_num.json 635974777627126753067532288 the-record-we-beat/records.json
{"file": "zero_den_zero_num.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_Qt_equals_G_exactly": true, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
elapsed: 0.1 s
exit status: 0
```

## 3. Other malformed factors, directly in the checker

Each file is a copy of `object/G49_p2.json` with only the named change, in the same folder beside the package. Every run reports `"Q_Qt_equals_G_exactly": false`, and none ends in a traceback.

### 3a. Zero denominator with the numerator of the object

`Q_den` set to 0; `Q_num` unchanged.

```
$ python3 -I verify-it-yourself/check_gram.py ../malformed/zero_den_genuine_num.json 635974777627126753067532288 the-record-we-beat/records.json
{"file": "zero_den_genuine_num.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": false, "Q_num_is_n_by_n_integers": true, "Q_Qt_equals_G_exactly": false, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
elapsed: 0.1 s
exit status: 0
```

### 3b. Denominator as a string

`Q_den` set to the string `"6"`.

```
$ python3 -I verify-it-yourself/check_gram.py ../malformed/den_string.json 635974777627126753067532288 the-record-we-beat/records.json
{"file": "den_string.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": false, "Q_num_is_n_by_n_integers": true, "Q_Qt_equals_G_exactly": false, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
elapsed: 0.1 s
exit status: 0
```

### 3c. Denominator as a float

`Q_den` set to `6.0`.

```
$ python3 -I verify-it-yourself/check_gram.py ../malformed/den_float.json 635974777627126753067532288 the-record-we-beat/records.json
{"file": "den_float.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": false, "Q_num_is_n_by_n_integers": true, "Q_Qt_equals_G_exactly": false, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
elapsed: 0.1 s
exit status: 0
```

### 3d. Denominator as JSON true

`Q_den` set to `true`.

```
$ python3 -I verify-it-yourself/check_gram.py ../malformed/den_true.json 635974777627126753067532288 the-record-we-beat/records.json
{"file": "den_true.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": false, "Q_num_is_n_by_n_integers": true, "Q_Qt_equals_G_exactly": false, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
elapsed: 0.1 s
exit status: 0
```

### 3e. Numerator with one short row

The last entry of the last row of `Q_num` removed (that row has 48 entries).

```
$ python3 -I verify-it-yourself/check_gram.py ../malformed/num_short_row.json 635974777627126753067532288 the-record-we-beat/records.json
{"file": "num_short_row.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": true, "Q_num_is_n_by_n_integers": false, "Q_Qt_equals_G_exactly": false, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
elapsed: 0.1 s
exit status: 0
```

### 3f. Numerator with one row missing

The last row of `Q_num` removed (48 rows).

```
$ python3 -I verify-it-yourself/check_gram.py ../malformed/num_missing_row.json 635974777627126753067532288 the-record-we-beat/records.json
{"file": "num_missing_row.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": true, "Q_num_is_n_by_n_integers": false, "Q_Qt_equals_G_exactly": false, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
elapsed: 0.1 s
exit status: 0
```

### 3g. Numerator with one float entry

The first entry of the first row of `Q_num` written as `6.0` instead of `6`.

```
$ python3 -I verify-it-yourself/check_gram.py ../malformed/num_float_entry.json 635974777627126753067532288 the-record-we-beat/records.json
{"file": "num_float_entry.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": true, "Q_num_is_n_by_n_integers": false, "Q_Qt_equals_G_exactly": false, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
elapsed: 0.1 s
exit status: 0
```

## 4. The off-diagonal control still fails

`--neg` adds 4 to `G[0][1]` and `G[1][0]`, as before the fix. `Q_Qt_equals_G_exactly` and `M0_Mt0_equals_leading_block_of_G` are false.

```
$ python3 -I verify-it-yourself/check_gram.py object/G49_p2.json 635974777627126753067532288 the-record-we-beat/records.json --neg
{"file": "G49_p2.json", "n": 49, "negative_control": "G[0][1] and G[1][0] increased by 4", "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": false, "sqrt_det_over_2^(n-1)": "None", "equals_stated_value": false, "record_norm_det": "635974777627126753067532288", "greater_than_record": false, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": false}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.977326", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": true, "Q_num_is_n_by_n_integers": true, "Q_Qt_equals_G_exactly": false, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": false, "M0_rows_at_least_n_minus_2": true}
elapsed: 0.1 s
exit status: 0
```

## 5. The run script on a package copy whose object holds the zero pair

Both runs used a copy of the package in which `object/G49_p2.json` was replaced by the file of 2b. The shipped files are unchanged.

### 5a. The hash lists of the copy left as they are

The script stops at its first step, the comparison with `SHA256SUMS`. This run shows the hash guard only; the checker is not reached.

```
$ sh verify-it-yourself/run_checks.sh
object file sha256 MISMATCH against SHA256SUMS
FAIL
elapsed: 0.0 s
exit status: 1
```

### 5b. The hash lists of the copy set to the hash of the changed file

In the copy only, the sha256 of the object in `SHA256SUMS` and in `INDEX.csv` was replaced by the sha256 of the changed file. Both hash comparisons then pass and the checker is reached. The checker refuses the factor, so the script ends `FAIL` with exit status 1.

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (129da8621e5567b2ac8922edbed15b109f4cd5b3080f7e907ae0374aec9f7789)
== check_gram.py: Gram conditions, positive definiteness, exact determinant, rational congruence, realised rows
{"file": "G49_p2.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": false, "Q_num_is_n_by_n_integers": true, "Q_Qt_equals_G_exactly": false, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
checker verdict: FAIL (failed: ['Q_den_is_nonzero_integer', 'Q_Qt_equals_G_exactly'])
== negative control: G with one off-diagonal pair changed must NOT pass
negative control rejected as expected
== negative control: Q_den = 0 with an all-zero Q_num (the undefined factor 0/0) must NOT pass the rational witness check
zero factor rejected as expected
FAIL
elapsed: 0.6 s
exit status: 1
```

## 6. The run script fails if the zero pair is not rejected

This run used a copy of the package in which one line of `check_gram.py` was changed so that a malformed factor is no longer refused: the line `qq = res["Q_den_is_nonzero_integer"] and res["Q_num_is_n_by_n_integers"]` was replaced by `qq = True`. The shipped object still passes the checker, but the zero-pair control is not rejected, so the script ends `FAIL` with exit status 1.

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (cd7ea151cb23cea573fc617f983c2ce21a340dda94ec30baf82c4180c170e347)
== check_gram.py: Gram conditions, positive definiteness, exact determinant, rational congruence, realised rows
{"file": "G49_p2.json", "n": 49, "symmetric": true, "diagonal_is_n": true, "offdiag_congruent_to_n_mod_2": true, "triple_congruences_mod_4": true, "positive_definite": true, "det_by_elimination_equals_bareiss": true, "det_is_perfect_square": true, "sqrt_det_over_2^(n-1)": "768469522966111493289934848", "equals_stated_value": true, "record_norm_det": "635974777627126753067532288", "greater_than_record": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy), order 49, normalised determinant 96 * 12^23", "value": "635974777627126753067532288", "greater": true}], "det_le_Barba_bound_squared": true, "sqrt_det_over_Barba_bound": "0.981501", "n_is_perfect_square": true, "Q_den_is_nonzero_integer": true, "Q_num_is_n_by_n_integers": true, "Q_Qt_equals_G_exactly": true, "M0_rows": 48, "M0_entries_plus_minus_one": true, "M0_Mt0_equals_leading_block_of_G": true, "M0_rows_at_least_n_minus_2": true}
checker verdict: PASS 
== negative control: G with one off-diagonal pair changed must NOT pass
negative control rejected as expected
== negative control: Q_den = 0 with an all-zero Q_num (the undefined factor 0/0) must NOT pass the rational witness check
zero factor NOT rejected
FAIL
elapsed: 0.6 s
exit status: 1
```
