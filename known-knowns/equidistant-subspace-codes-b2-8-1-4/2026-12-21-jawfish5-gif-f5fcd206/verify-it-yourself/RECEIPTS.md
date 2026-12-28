# RECEIPTS.md: real output of sh verify-it-yourself/run_checks.sh

Run from the package folder, 2026-12-21T17:10:15Z (UTC).

```
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. verify_code.py
PASS: 76 distinct 5-subspaces in F_2^10, all 2850 pairs have dim(U∩V)=1
== 3. independent_check.py
INDEPENDENT PASS [object/p1_record_76.json]: n=10, k=5, t=1, M=76, pairs=2850, non-sunflower=True, sha256=f5fcd20620cc4b4d301722cdb55d31827a6324d2ed9c21885d7c3fee55db23aa
INDEPENDENT CHECK PASS
== 4. negative control (a corrupted copy must be rejected by both checkers for a mathematical reason)
mutation: bit flip applied to codeword 2, row 1, last entry (and nothing else)
verify_code.py rejected the corrupted object (exit 1): Pair (1, 2) has dim(U∩V) = 2, expected 1
independent_check.py rejected the corrupted object (exit 1): AssertionError: pair (1,2) union rank 8 != 9
negative control: corrupted copy rejected by both checkers, each with its mathematical rejection
== 5. rebuild the search program and reproduce the object
rebuilt p1_record_76.json equals object/p1_record_76.json as a set of subspaces: True
PASS
```
