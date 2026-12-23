# Run it yourself

From this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`.

It checks, from the object alone, the GF(9) rank of G9=19 and D9=13, Hermitian orthogonality, S=phi(D9) with GF(3) rank 26 and Gram rank 18 (c=9, k=15), S^perp=phi(C) of dimension 38, and an exact hdep run over all subsets of at most 9 columns proving d(C)>=10. The explicit weight-10 classical witness is in C and not in C^perp_H, so the EA distance is exactly 10. Rough time: 2 seconds.
