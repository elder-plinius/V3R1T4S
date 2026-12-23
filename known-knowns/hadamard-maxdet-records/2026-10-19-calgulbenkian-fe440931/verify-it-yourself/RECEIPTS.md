# Receipts (real output)

Runs of 2026-12-23, after the review fix, with python3 3.9.6 (standard library only) on an Apple M3 Ultra. Each block is one run: the command, its real output (standard output and standard error together), the time taken and the exit status. The commands were run from the package folder, or from the folder of the named copy of the package.

`check_det.py` reports its findings in one JSON line and ends with exit status 0, as it did before the fix; `run_checks.sh` reads that line and gives the verdict and the exit status.

## 1. The shipped package through the run script

From a clean copy of this package. The reference file is the shipped one, and the run requires both baselines, the order-109 Orrick value 1.877483842E78 and the value of merged pull request 155.

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fe44093142381fa403c5bc471d6639775c6a3d4f5150f3ee70519e646ed1425e)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records, required baselines
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "reference_records_well_formed": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy of indiana.edu/~maxdet, page 3), order 109, listed as 'not proved'", "value": "1.877483842E78", "D_greater": true}, {"source": "merged V3R1T4S package (PR #155, known-knowns 0108345c)", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "D_greater": true}], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "1.877483842E78", "listed_once_with_this_value": true, "D_greater": true}, {"name": "PR #155", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "listed_once_with_this_value": true, "D_greater": true}], "required_baselines_listed_and_exceeded": true, "D_as_m_times_k^e": "297 * 27^53"}
checker verdict: PASS (D=2162897555231082049798834993796033279114137960386362436200469570917630303164899, reference list not empty and D larger than every listed record=True, required baselines listed and exceeded=True)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
ALL CHECKS PASS
elapsed: 4.3 s
exit status: 0
```

## 2. The reference file changed, in copies of the package

Each run used a copy of the package in which only `the-record-we-beat/records.json` was changed as named. The shipped files are unchanged. There are three runs for each change:

- (a) the copy as it is. The script stops at the comparison of the reference file with `SHA256SUMS`, so this run shows the manifest check only.
- (b) the copy with one more change: its `SHA256SUMS` line for the reference file is set to the hash of the changed file. The manifest check then passes and the checker is reached. A required baseline is not found, so the script ends `FAIL` with exit status 1.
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
sha256 matches INDEX.csv (fe44093142381fa403c5bc471d6639775c6a3d4f5150f3ee70519e646ed1425e)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records, required baselines
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "reference_records_well_formed": true, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "1.877483842E78", "listed_once_with_this_value": false, "D_greater": true}, {"name": "PR #155", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "297 * 27^53"}
checker verdict: FAIL (D=2162897555231082049798834993796033279114137960386362436200469570917630303164899, reference list not empty and D larger than every listed record=False, required baselines listed and exceeded=False)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
FAIL
elapsed: 4.2 s
exit status: 1
```

(c) The package as reviewed, same changed file:

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fe44093142381fa403c5bc471d6639775c6a3d4f5150f3ee70519e646ed1425e)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "comparison_with_records": [], "D_as_m_times_k^e": "297 * 27^53"}
checker verdict: PASS (D=2162897555231082049798834993796033279114137960386362436200469570917630303164899, larger than all listed records=True)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
ALL CHECKS PASS
elapsed: 4.2 s
exit status: 0
```

### 2.2 The Orrick value changed

The Orrick value `"1.877483842E78"` is replaced by `"1"`. Nothing else in the file is changed.

(a) The copy as it is:

```
$ sh verify-it-yourself/run_checks.sh
reference file the-record-we-beat/records.json sha256 MISMATCH against SHA256SUMS
FAIL
elapsed: 0.1 s
exit status: 1
```

(b) The manifest line of the copy set to the changed file:

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fe44093142381fa403c5bc471d6639775c6a3d4f5150f3ee70519e646ed1425e)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records, required baselines
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "reference_records_well_formed": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy of indiana.edu/~maxdet, page 3), order 109, listed as 'not proved'", "value": "1", "D_greater": true}, {"source": "merged V3R1T4S package (PR #155, known-knowns 0108345c)", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "D_greater": true}], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "1.877483842E78", "listed_once_with_this_value": false, "D_greater": true}, {"name": "PR #155", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "listed_once_with_this_value": true, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "297 * 27^53"}
checker verdict: FAIL (D=2162897555231082049798834993796033279114137960386362436200469570917630303164899, reference list not empty and D larger than every listed record=True, required baselines listed and exceeded=False)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
FAIL
elapsed: 4.2 s
exit status: 1
```

(c) The package as reviewed, same changed file:

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fe44093142381fa403c5bc471d6639775c6a3d4f5150f3ee70519e646ed1425e)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy of indiana.edu/~maxdet, page 3), order 109, listed as 'not proved'", "value": "1", "D_greater": true}, {"source": "merged V3R1T4S package (PR #155, known-knowns 0108345c)", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "D_greater": true}], "D_as_m_times_k^e": "297 * 27^53"}
checker verdict: PASS (D=2162897555231082049798834993796033279114137960386362436200469570917630303164899, larger than all listed records=True)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
ALL CHECKS PASS
elapsed: 4.1 s
exit status: 0
```

### 2.3 The Orrick row removed

The Orrick row is removed. The row of merged pull request 155 stays.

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
sha256 matches INDEX.csv (fe44093142381fa403c5bc471d6639775c6a3d4f5150f3ee70519e646ed1425e)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records, required baselines
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "reference_records_well_formed": true, "comparison_with_records": [{"source": "merged V3R1T4S package (PR #155, known-knowns 0108345c)", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "D_greater": true}], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "1.877483842E78", "listed_once_with_this_value": false, "D_greater": true}, {"name": "PR #155", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "listed_once_with_this_value": true, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "297 * 27^53"}
checker verdict: FAIL (D=2162897555231082049798834993796033279114137960386362436200469570917630303164899, reference list not empty and D larger than every listed record=True, required baselines listed and exceeded=False)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
FAIL
elapsed: 4.1 s
exit status: 1
```

(c) The package as reviewed, same changed file:

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fe44093142381fa403c5bc471d6639775c6a3d4f5150f3ee70519e646ed1425e)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "comparison_with_records": [{"source": "merged V3R1T4S package (PR #155, known-knowns 0108345c)", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "D_greater": true}], "D_as_m_times_k^e": "297 * 27^53"}
checker verdict: PASS (D=2162897555231082049798834993796033279114137960386362436200469570917630303164899, larger than all listed records=True)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
ALL CHECKS PASS
elapsed: 4.5 s
exit status: 0
```

### 2.4 The row of merged pull request 155 removed

The row of merged pull request 155 is removed. The Orrick row stays.

(a) The copy as it is:

```
$ sh verify-it-yourself/run_checks.sh
reference file the-record-we-beat/records.json sha256 MISMATCH against SHA256SUMS
FAIL
elapsed: 0.1 s
exit status: 1
```

(b) The manifest line of the copy set to the changed file:

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fe44093142381fa403c5bc471d6639775c6a3d4f5150f3ee70519e646ed1425e)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records, required baselines
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "reference_records_well_formed": true, "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy of indiana.edu/~maxdet, page 3), order 109, listed as 'not proved'", "value": "1.877483842E78", "D_greater": true}], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "1.877483842E78", "listed_once_with_this_value": true, "D_greater": true}, {"name": "PR #155", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "297 * 27^53"}
checker verdict: FAIL (D=2162897555231082049798834993796033279114137960386362436200469570917630303164899, reference list not empty and D larger than every listed record=True, required baselines listed and exceeded=False)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
FAIL
elapsed: 4.3 s
exit status: 1
```

(c) The package as reviewed, same changed file:

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fe44093142381fa403c5bc471d6639775c6a3d4f5150f3ee70519e646ed1425e)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "comparison_with_records": [{"source": "Orrick MaxDet archive (Archive-It copy of indiana.edu/~maxdet, page 3), order 109, listed as 'not proved'", "value": "1.877483842E78", "D_greater": true}], "D_as_m_times_k^e": "297 * 27^53"}
checker verdict: PASS (D=2162897555231082049798834993796033279114137960386362436200469570917630303164899, larger than all listed records=True)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
ALL CHECKS PASS
elapsed: 4.1 s
exit status: 0
```

## 3. Reference files of the wrong form, directly in the checker

These runs call the checker directly, so the manifest plays no part in them. Each file is in a folder beside the package; that folder is not part of the package. Every run reports `"reference_records_well_formed": false` and `"required_baselines_listed_and_exceeded": false`, and none ends in a traceback. `run_checks.sh` needs both to be true.

### 3.1 Not JSON

The file holds `{"records": [` and nothing else.

```
$ python3 -I verify-it-yourself/check_det.py object/M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt 2162897555231082049798834993796033279114137960386362436200469570917630303164899 ../reference/not_json.json --require 'Orrick MaxDet archive=1.877483842E78' --require 'PR #155=2119202655125403624550373680790052808829003860176536932438843923020304438454497'
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "reference_records_well_formed": false, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "1.877483842E78", "listed_once_with_this_value": false, "D_greater": true}, {"name": "PR #155", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "297 * 27^53"}
elapsed: 2.1 s
exit status: 0
```

### 3.2 The records are not a list

The file holds `{"records": {"source": "x", "value": "1"}}`.

```
$ python3 -I verify-it-yourself/check_det.py object/M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt 2162897555231082049798834993796033279114137960386362436200469570917630303164899 ../reference/records_not_a_list.json --require 'Orrick MaxDet archive=1.877483842E78' --require 'PR #155=2119202655125403624550373680790052808829003860176536932438843923020304438454497'
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "reference_records_well_formed": false, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "1.877483842E78", "listed_once_with_this_value": false, "D_greater": true}, {"name": "PR #155", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "297 * 27^53"}
elapsed: 2.1 s
exit status: 0
```

### 3.3 A value written as a number

A copy of the shipped file with the Orrick value written as the JSON number `1.877483842E78`, not as a string.

```
$ python3 -I verify-it-yourself/check_det.py object/M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt 2162897555231082049798834993796033279114137960386362436200469570917630303164899 ../reference/value_a_number.json --require 'Orrick MaxDet archive=1.877483842E78' --require 'PR #155=2119202655125403624550373680790052808829003860176536932438843923020304438454497'
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "reference_records_well_formed": false, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "1.877483842E78", "listed_once_with_this_value": false, "D_greater": true}, {"name": "PR #155", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "297 * 27^53"}
elapsed: 2.0 s
exit status: 0
```

### 3.4 A value that is not a number

A copy of the shipped file with the Orrick value replaced by `"NaN"`.

```
$ python3 -I verify-it-yourself/check_det.py object/M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt 2162897555231082049798834993796033279114137960386362436200469570917630303164899 ../reference/value_nan.json --require 'Orrick MaxDet archive=1.877483842E78' --require 'PR #155=2119202655125403624550373680790052808829003860176536932438843923020304438454497'
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "reference_records_well_formed": false, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "1.877483842E78", "listed_once_with_this_value": false, "D_greater": true}, {"name": "PR #155", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "297 * 27^53"}
elapsed: 2.0 s
exit status: 0
```

### 3.5 The run script on a package copy whose reference file is not JSON

A copy of the package with the file of 3.1 as its reference file, and with the `SHA256SUMS` line of the copy set to the hash of that file so that the checker is reached. The script ends `FAIL` with exit status 1.

```
$ sh verify-it-yourself/run_checks.sh
sha256 matches INDEX.csv (fe44093142381fa403c5bc471d6639775c6a3d4f5150f3ee70519e646ed1425e)
== check_det.py: three exact determinant computations, +-1 entries, divisibility, Barba bound, comparison with records, required baselines
{"file": "M109_2162897555231082049798834993796033279114137960386362436200469570917630303164899.txt", "n": 109, "square": true, "entries_plus_minus_one": true, "three_methods_agree_on_abs_det": true, "abs_det_divisible_by_2^(n-1)": true, "D_normalised": "2162897555231082049798834993796033279114137960386362436200469570917630303164899", "D_equals_claimed": true, "n_mod_4": 1, "abs_det_le_Barba_bound": true, "ratio_to_Barba_bound": "0.746728", "reference_records_well_formed": false, "comparison_with_records": [], "required_baselines": [{"name": "Orrick MaxDet archive", "value": "1.877483842E78", "listed_once_with_this_value": false, "D_greater": true}, {"name": "PR #155", "value": "2119202655125403624550373680790052808829003860176536932438843923020304438454497", "listed_once_with_this_value": false, "D_greater": true}], "required_baselines_listed_and_exceeded": false, "D_as_m_times_k^e": "297 * 27^53"}
checker verdict: FAIL (D=2162897555231082049798834993796033279114137960386362436200469570917630303164899, reference list not empty and D larger than every listed record=False, required baselines listed and exceeded=False)
== negative control: one entry negated must NOT give the claimed determinant
negative control rejected as expected (determinant differs)
FAIL
elapsed: 4.4 s
exit status: 1
```
