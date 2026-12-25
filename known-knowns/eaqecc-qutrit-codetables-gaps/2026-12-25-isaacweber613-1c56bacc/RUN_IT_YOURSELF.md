# Run it yourself

From this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`.

Requirements: Python 3.8+, POSIX shell, and a C compiler (`cc`, `gcc`, or `clang`; set `CC` to choose one). The checker first verifies every package file against `SHA256SUMS`. It then compiles `verify-it-yourself/hdep.c` from source into a temporary directory and requires both the build and the helper exit status to succeed. Finally it runs the exact hdep search over all subsets of at most 9 columns to prove d(C)>=10, together with the rank and duality checks: GF(9) rank of G9=19 and D9=13, Hermitian orthogonality, S=phi(D9) with GF(3) rank 26 and Gram rank 18 (c=9, k=15), and S^perp=phi(C) of dimension 38. The explicit weight-10 classical witness is in C and not in C^perp_H, so the EA distance is exactly 10. Rough time: 2 seconds.
