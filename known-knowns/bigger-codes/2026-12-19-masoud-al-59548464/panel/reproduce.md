# Independent reproduction

context: This was an independent fresh session; I checked the explicit object directly and did not rely on the submitter's search logs.

Method: Ran the package's standalone deterministic checker against `object/code.txt` from the claim-package root. It parses every hexadecimal line, verifies bit length and weight, rejects duplicates, checks the claimed count, and computes Hamming distance for every unordered pair.

Command: `sh verify-it-yourself/run_checks.sh`

Exact output:

```text
Verified 15132 distinct binary words of length 26 and weight 12
Unordered pairs checked: 114481146
Minimum Hamming distance: 6 (required: 6)
Closest pair: lines 1 and 2 (16DCF, 16EF3)
PASS
```

Issue: None observed. The witness has the claimed size and parameters; all 114,481,146 pairs satisfy the minimum distance.

pass: true
