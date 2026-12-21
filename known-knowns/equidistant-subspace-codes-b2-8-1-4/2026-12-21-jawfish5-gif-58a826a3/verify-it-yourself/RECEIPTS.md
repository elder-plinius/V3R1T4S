# RECEIPTS.md: real output of sh verify-it-yourself/run_checks.sh

Run from the package folder, 2026-12-21T17:09:53Z (UTC).

```
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. verify_code.py
PASS: 57 distinct 4-subspaces in F_2^8, all 1596 pairs have dim(U∩V)=1
PASS: 40 distinct 4-subspaces in F_2^8, all 780 pairs have dim(U∩V)=1
PASS: 32 distinct 4-subspaces in F_2^8, all 496 pairs have dim(U∩V)=1
== 3. independent_check.py
INDEPENDENT PASS [object/best_record_57.json]: n=8, k=4, t=1, M=57, pairs=1596, non-sunflower=True, sha256=58a826a34d5232ecd154fecc41afc519c755fd69751a09474e4395b1281f9332
INDEPENDENT PASS [how-we-built-it/controls/best_code_40.json]: n=8, k=4, t=1, M=40, pairs=780, non-sunflower=True, sha256=4312450cad7764c76fc1a31718dd32b6937cf9ef7a2133d8217cee4b21630b69
INDEPENDENT PASS [how-we-built-it/controls/kurz_lifted_32.json]: n=8, k=4, t=1, M=32, pairs=496, non-sunflower=True, sha256=b7d60b5e4f6cf8308ee40384610e98ed4532dac1c2a5da46f6c95cfc911b5b46
INDEPENDENT CHECK PASS
== 4. maximality of the 57-member code
enumerated 4-subspaces of F_2^8: 200787
4-subspaces outside the code compatible with all 57 members: 0
MAXIMALITY PASS
== 5. negative control (a corrupted copy must be rejected by both checkers for a mathematical reason)
mutation: bit flip applied to codeword 2, row 1, last entry (and nothing else)
verify_code.py rejected the corrupted object (exit 1): Pair (1, 4) has dim(U∩V) = 2, expected 1
independent_check.py rejected the corrupted object (exit 1): AssertionError: pair (1,4) union rank 6 != 7
negative control: corrupted copy rejected by both checkers, each with its mathematical rejection
== 6. rebuild the search program and reproduce the object
rebuilt best_record_57.json equals object/best_record_57.json as a set of subspaces: True
PASS
```
