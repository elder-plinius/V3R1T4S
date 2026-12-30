# Receipts — `penney-permutations-rotation-conjecture`

Verification run executed cleanly on macOS (Darwin arm64):
```text
$ sh verify-it-yourself/run_checks.sh
=== Verifying penney-permutations-rotation-conjecture package ===
  [PASS] All 24 S_4 Penney rotation certificates (p1) independently recomputed and verified!
  [PASS] Negative regression test: (A+1, B, R-1) mutation on 1234 at H=23 rejected.
  [PASS] All 120 S_5 exact rational intervals independently recomputed at H=16 (intervals only; p2 remains open because all 120/120 intervals contain 1/2; min conditional B/(A+B) = 0.5478).
All 144 exact DP triples verified! (S_4 p1 certified; S_5 H=16 intervals only, p2 open)
PASS
```

## Independent Exact DP Recomputation
- Standalone verifier `verify-it-yourself/check_penney.py` compiles `verify-it-yourself/dp_recount.c` (with pure-Python fallback) and independently recomputes all 144 exact integer triples `(A(H), B(H), R(H))` directly from `(sigma, tau, H)`.
- Negative mutation check confirms incrementing `A` by 1 and decrementing `R` by 1 on `1234 -> 4123` at `H=23` fails verification with exit code 1.
- All 120 `S_5` entries at `H=16` are reported as exact rational intervals only (`p2` remains open because every `H=16` interval contains `1/2`).
