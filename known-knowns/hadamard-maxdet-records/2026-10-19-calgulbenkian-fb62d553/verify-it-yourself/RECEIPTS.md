# Receipts (real output)

Runs of 2026-12-23, after the review fix, with python3 3.9.6 (standard library only) on an Apple M3 Ultra. Each block is one run: the command, its real output (standard output and standard error together), the time taken and the exit status. The commands were run from the package folder, or from the folder of the named copy of the package.

`check_det.py` reports its findings in one JSON line and ends with exit status 0, as it did before the fix; `run_checks.sh` reads that line and gives the verdict and the exit status.

## 1. The shipped package through the run script

From a clean copy of this package. The reference file is the shipped one, and the run requires the order-117 Orrick value 7.231499425E85.

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fb62d553933dd6bdc7f5539d03b59092c1e624f47a382e4363b30499eb051bf5)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records, required baselines
{"file": "M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt", "n": 117, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "73887205478246242985652874268409752933911041846892660492861670872395821475850942725425", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.734188", "reference_records_well_formed": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy of indiana.edu/~maxdet, page 3), order 117, listed as 'not proved'", "value": "7.231499425E85", "D_greater": true}], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "7.231499425E85", "listed_once_with_this_value": true, "D_greater": true}], "required_baselines_listed_and_exceeded": true, "D_as_m_times_k^e": "325 * 29^57"}
checker verdict: PASS (D=73887205478246242985652874268409752933911041846892660492861670872395821475850942725425, reference list not empty and D larger than every listed record=True, required baselines listed and exceeded=True)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
ALL CHECKS PASS
elapsed: 5.0 s
exit status: 0
```

## 2. The reference file changed, in copies of the package

Each run used a copy of the package in which only `the-record-we-beat/records.json` was changed as named. The shipped files are unchanged. There are three runs for each change:

- (a) the copy as it is. The script stops at the comparison of the reference file with `SHA256SUMS`, so this run shows the manifest check only.
- (b) the copy with one more change: its `SHA256SUMS` line for the reference file is set to the hash of the changed file. The manifest check then passes and the checker is reached. The required baseline is not found, so the script ends `FAIL` with exit status 1.
- (c) for comparison, the package as it was reviewed, with the same changed file. It ended `ALL CHECKS PASS`. This is the gap the review found.

### 2.1 Empty list

The file holds `{"records":[]}` and nothing else.

(a) The copy as it is:

```
$ sh verify-it-yourself/run_checks.sh
reference file the-record-we-beat/records.json sha256 MISMATCH against SHA256SUMS
FAIL
elapsed: 0.0 s
exit status: 1
```

(b) The manifest line of the copy set to the changed file:

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fb62d553933dd6bdc7f5539d03b59092c1e624f47a382e4363b30499eb051bf5)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records, required baselines
{"file": "M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt", "n": 117, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "73887205478246242985652874268409752933911041846892660492861670872395821475850942725425", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.734188", "reference_records_well_formed": true, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "7.231499425E85", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "325 * 29^57"}
checker verdict: FAIL (D=73887205478246242985652874268409752933911041846892660492861670872395821475850942725425, reference list not empty and D larger than every listed record=False, required baselines listed and exceeded=False)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
FAIL
elapsed: 5.1 s
exit status: 1
```

(c) The package as reviewed, same changed file:

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fb62d553933dd6bdc7f5539d03b59092c1e624f47a382e4363b30499eb051bf5)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records
{"file": "M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt", "n": 117, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "73887205478246242985652874268409752933911041846892660492861670872395821475850942725425", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.734188", "comparison_with_records": [], "D_as_m_times_k^e": "325 * 29^57"}
checker verdict: PASS (D=73887205478246242985652874268409752933911041846892660492861670872395821475850942725425, larger than all listed records=True)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
ALL CHECKS PASS
elapsed: 5.7 s
exit status: 0
```

### 2.2 The Orrick value changed

The Orrick value `"7.231499425E85"` is replaced by `"1"`. Nothing else in the file is changed.

(a) The copy as it is:

```
$ sh verify-it-yourself/run_checks.sh
reference file the-record-we-beat/records.json sha256 MISMATCH against SHA256SUMS
FAIL
elapsed: 0.0 s
exit status: 1
```

(b) The manifest line of the copy set to the changed file:

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fb62d553933dd6bdc7f5539d03b59092c1e624f47a382e4363b30499eb051bf5)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records, required baselines
{"file": "M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt", "n": 117, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "73887205478246242985652874268409752933911041846892660492861670872395821475850942725425", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.734188", "reference_records_well_formed": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy of indiana.edu/~maxdet, page 3), order 117, listed as 'not proved'", "value": "1", "D_greater": true}], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "7.231499425E85", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "325 * 29^57"}
checker verdict: FAIL (D=73887205478246242985652874268409752933911041846892660492861670872395821475850942725425, reference list not empty and D larger than every listed record=True, required baselines listed and exceeded=False)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
FAIL
elapsed: 5.1 s
exit status: 1
```

(c) The package as reviewed, same changed file:

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fb62d553933dd6bdc7f5539d03b59092c1e624f47a382e4363b30499eb051bf5)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records
{"file": "M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt", "n": 117, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "73887205478246242985652874268409752933911041846892660492861670872395821475850942725425", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.734188", "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy of indiana.edu/~maxdet, page 3), order 117, listed as 'not proved'", "value": "1", "D_greater": true}], "D_as_m_times_k^e": "325 * 29^57"}
checker verdict: PASS (D=73887205478246242985652874268409752933911041846892660492861670872395821475850942725425, larger than all listed records=True)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
ALL CHECKS PASS
elapsed: 5.4 s
exit status: 0
```

## 3. Reference files of the wrong form, directly in the checker

These runs call the checker directly, so the manifest plays no part in them. Each file is in a folder beside the package; that folder is not part of the package. Every run reports `"reference_records_well_formed": false` and `"required_baselines_listed_and_exceeded": false`, and none ends in a traceback. `run_checks.sh` needs both to be true.

### 3.1 Not JSON

The file holds `{"records": [` and nothing else.

```
$ python3 -I verify-it-yourself/check_det.py object/M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt 73887205478246242985652874268409752933911041846892660492861670872395821475850942725425 ../reference/not_json.json --require 'Orrick MaxDet archive=7.231499425E85'
{"file": "M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt", "n": 117, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "73887205478246242985652874268409752933911041846892660492861670872395821475850942725425", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.734188", "reference_records_well_formed": false, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "7.231499425E85", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "325 * 29^57"}
elapsed: 2.5 s
exit status: 0
```

### 3.2 The records are not a list

The file holds `{"records": {"source": "x", "value": "1"}}`.

```
$ python3 -I verify-it-yourself/check_det.py object/M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt 73887205478246242985652874268409752933911041846892660492861670872395821475850942725425 ../reference/records_not_a_list.json --require 'Orrick MaxDet archive=7.231499425E85'
{"file": "M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt", "n": 117, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "73887205478246242985652874268409752933911041846892660492861670872395821475850942725425", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.734188", "reference_records_well_formed": false, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "7.231499425E85", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "325 * 29^57"}
elapsed: 2.6 s
exit status: 0
```

### 3.3 A value written as a number

A copy of the shipped file with the Orrick value written as the JSON number `7.231499425E85`, not as a string.

```
$ python3 -I verify-it-yourself/check_det.py object/M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt 73887205478246242985652874268409752933911041846892660492861670872395821475850942725425 ../reference/value_a_number.json --require 'Orrick MaxDet archive=7.231499425E85'
{"file": "M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt", "n": 117, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "73887205478246242985652874268409752933911041846892660492861670872395821475850942725425", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.734188", "reference_records_well_formed": false, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "7.231499425E85", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "325 * 29^57"}
elapsed: 2.5 s
exit status: 0
```

### 3.4 A value that is not a number

A copy of the shipped file with the Orrick value replaced by `"NaN"`.

```
$ python3 -I verify-it-yourself/check_det.py object/M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt 73887205478246242985652874268409752933911041846892660492861670872395821475850942725425 ../reference/value_nan.json --require 'Orrick MaxDet archive=7.231499425E85'
{"file": "M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt", "n": 117, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "73887205478246242985652874268409752933911041846892660492861670872395821475850942725425", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.734188", "reference_records_well_formed": false, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "7.231499425E85", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "325 * 29^57"}
elapsed: 2.6 s
exit status: 0
```

### 3.5 The run script on a package copy whose reference file is not JSON

A copy of the package with the file of 3.1 as its reference file, and with the `SHA256SUMS` line of the copy set to the hash of that file so that the checker is reached. The script ends `FAIL` with exit status 1.

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fb62d553933dd6bdc7f5539d03b59092c1e624f47a382e4363b30499eb051bf5)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records, required baselines
{"file": "M117_73887205478246242985652874268409752933911041846892660492861670872395821475850942725425.txt", "n": 117, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "73887205478246242985652874268409752933911041846892660492861670872395821475850942725425", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.734188", "reference_records_well_formed": false, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "7.231499425E85", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "325 * 29^57"}
checker verdict: FAIL (D=73887205478246242985652874268409752933911041846892660492861670872395821475850942725425, reference list not empty and D larger than every listed record=False, required baselines listed and exceeded=False)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
FAIL
elapsed: 6.5 s
exit status: 1
```
