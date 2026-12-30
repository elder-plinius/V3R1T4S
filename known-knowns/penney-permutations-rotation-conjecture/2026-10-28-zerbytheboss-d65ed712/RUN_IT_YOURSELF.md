# Run It Yourself

To independently recompute and verify all 24 `S_4` Penney rotation certificates (`p1`) and all 120 `S_5` `H=16` exact rational intervals (intervals only; `p2` open):

```bash
sh verify-it-yourself/run_checks.sh
```

Expected final lines:
```text
  [PASS] All 24 S_4 Penney rotation certificates (p1) independently recomputed and verified!
  [PASS] Negative regression test: (A+1, B, R-1) mutation on 1234 at H=23 rejected.
  [PASS] All 120 S_5 exact rational intervals independently recomputed at H=16 (intervals only; p2 remains open because all 120/120 intervals contain 1/2; min conditional B/(A+B) = 0.5478).
All 144 exact DP triples verified! (S_4 p1 certified; S_5 H=16 intervals only, p2 open)
PASS
```
