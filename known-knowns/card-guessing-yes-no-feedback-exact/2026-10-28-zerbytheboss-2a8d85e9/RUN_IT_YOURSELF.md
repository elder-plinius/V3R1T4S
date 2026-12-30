# Run It Yourself

Requires Python 3 and a C99 compiler (`cc`, `clang`, or `gcc`) with POSIX pthreads. No external libraries are needed; `check_values.py` compiles `verify-it-yourself/bellman_verify.c` in a temporary directory and deletes it on exit.

Run the full verification suite from the package root:

```bash
sh verify-it-yourself/run_checks.sh
```

What this executes (~10 seconds, < 1 GB RAM on an 8-core machine):
1. Validates `object/values.txt` formatting, GCD irreducibility, float consistency, Diaconis-Graham-Spiro Table 3 calibration ($n = 2..10$ within $0.0001$), Luo bounds ($n \ge 3$), and strict rational monotonicity ($n \ge 5$).
2. Verifies all 27 stored chunks under `object/` (`n11.tsv.gz.part00..07` and `n12.tsv.gz.part00..18`): chunk completeness, gzip CRC32 integrity, state coverage, exact $C(s)$ counts, terminal values ($L = 1$), exact Bellman recurrence from each stored table's own $L - 1$ rows, optimal action attainment, and root fraction match.
3. Reproducibly generates and independently verifies the exact Bellman DP tables from Luo's Appendix A recurrence across all $n = 2..16$, verifying state coverage, count conservation, terminal values, Bellman recurrence on every reachable state, and every root fraction in `object/values.txt`.

Expected final lines:
```
All stored certificates and reproducible Bellman DP tables (n = 2..16) verified.
PASS
```

Optional: materialize the full Bellman certificate TSV for any $n \in [2, 16]$ (in the same `state | C(state) | W(state) | best_action_(r,f)` schema as the stored $n = 11, 12$ tables):

```bash
python3 verify-it-yourself/check_values.py --dump-table 16 n16.tsv
```
