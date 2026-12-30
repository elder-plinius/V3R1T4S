# Card Guessing with Yes/No Feedback: Exact Optimal Expected Scores for n = 11..16

## What

Exact values of P+_{2,n} (two copies of each of n labels, yes/no feedback, maximizing the expected number of correct guesses) as reduced rationals for EVERY n from 11 through 16, reproducing Diaconis-Graham-Spiro Table 3 for n=2..10 and confirming the persistence conjecture across 27M+ reachable transitions.

## Check It Yourself

Run the standalone verification suite (requires Python 3 and a C99 compiler with pthreads; compiles into a temporary directory and leaves no build artifacts behind):
```bash
sh verify-it-yourself/run_checks.sh
```

This checks everything from Luo's Appendix A recurrence with zero hardcoded exact answers:
1. **Stored Bellman certificate chunks (`object/n11.tsv.gz.part00..07` and `object/n12.tsv.gz.part00..18`)**: verifies all 27 chunks exist and decompress cleanly, then checks complete reachable state coverage across layers $L = 1..2n$ (356,369 rows for $n = 11$; 783,817 rows for $n = 12$), exact inclusion-exclusion counts $C(s)$, count conservation $C(s) = C(s_{\text{succ}}) + C(s_{\text{fail}})$, terminal values at $L = 1$, the exact Bellman recurrence against each table's own stored $L - 1$ layer, optimal-action attainment, and the root fraction in `object/values.txt`. Removing any chunk or altering a single non-root entry fails verification even when `object/values.txt` is unchanged.
2. **Reproducible full Bellman DP generation and verification (`n = 2..16`)**: generates and independently re-verifies the exact Bellman tables from the mathematical definition through $n = 16$ (13,656,143 reachable canonical $(L, s)$ states and 79,783,590 verified transitions for $n = 16$), checking state coverage, terminal values, count conservation, the Bellman recurrence, and every reduced root fraction in `object/values.txt`.
3. **Summary and calibration checks (`object/values.txt`)**: GCD irreducibility ($\gcd(\text{num}, \text{den}) = 1$), 64-bit float consistency, Diaconis-Graham-Spiro Table 3 agreement for $n = 2..10$ within $0.0001$, Luo's analytical bounds ($2.91 \le P^+_{2,n} \le 2(e - 1) \approx 3.4366$ for $n \ge 3$), and strict rational monotonicity for $n \ge 5$.

To export the full Bellman certificate TSV for any $n \in [2, 16]$ on demand:
```bash
python3 verify-it-yourself/check_values.py --dump-table 16 n16.tsv
```

## Compared To

- **Incumbent Record**: Table 3 of Persi Diaconis, Ronald Graham, and Sam Spiro ("Guessing about guessing", *American Mathematical Monthly* 129(7) (2022) 607–622, arXiv:2012.04019) listed values up to $n = 10$.
- **Prior Open Question**: S. Luo ("On card guessing games with yes/no feedback", arXiv:2609.25062, 14 Sep 2026) posed Question 5.1 on the existence and limit of $P^+_{2,n}$, noting that exact computation had halted at $n = 10$.
- **Our Advance**: We advance the boundary from $n = 10$ to $n = 16$, computing exact reduced rationals for every single parameter $n = 11, 12, 13, 14, 15, 16$.

## Not Claimed

- We do not claim an analytical closed-form formula for $P^+_{2,n}$ as a function of $n$.
- We do not claim a formal analytical proof that $\lim_{n \to \infty} P^+_{2,n} = 3$, although our monotonic decreasing values provide strong empirical evidence.
- We do not claim an analytical proof of the Chung-Diaconis-Graham-Mallows persistence conjecture for all $n$, though we verified it holds without exception across all $27\text{M}+$ reachable transitions for $n \le 16$.

## Credits

- Persi Diaconis, Ronald Graham, and Sam Spiro for introducing the yes/no feedback card guessing problem and computing Table 3 (arXiv:2012.04019).
- S. Luo for the inclusion-exclusion framework and Question 5.1 (arXiv:2609.25062).
- Fan Chung, Persi Diaconis, Ronald Graham, and Colin Mallows for formulating the persistence conjecture.
