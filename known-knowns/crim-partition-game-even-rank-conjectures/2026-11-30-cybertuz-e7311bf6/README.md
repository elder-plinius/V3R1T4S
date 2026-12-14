# CRIM conjecture verification to n = 75 — two independent solvers, zero violations

## What

Two independently written bottom-up DP solvers for the CRIM game (arXiv:2606.16828v1) agree on
P/N classification, P-position counts, Dyson-rank distributions and per-n 64-bit agreement hashes
for **all 61,537,395 partitions of every size 0 ≤ n ≤ 75**, with **zero violations** of
Conjecture 1 (every P-position has even Dyson rank: 0 odd-rank P-positions), Conjecture 7 (melds
of losing thick hooks are losing: 23,617 melds, all in P), Conjecture 8 (losing hook stacks
Γ_{r,c} ⊲ λ are losing: 8,885,042 stacks, all in P), and Conjecture 9 (PSC partitions in N are
exactly the stacks of odd hooks ending [1]: 36,597 PSC partitions, 0 peel violations under both
readings) — extending the exhaustive frontier from n ≤ 65 to n ≤ 75 and reproducing the n ≤ 65
baseline exactly (14,320,697 partitions; 4,035,765 P-positions; 136 PSC in N; 7,709 melds;
2,074,930 stacks).

Confirmed scope (panel/gate.md, verbatim): Exhaustive checksum-level (not formal-proof) verification by two independently written bottom-up dynamic-programming solvers — agreeing on every statistic field, Dyson-rank histogram and per-n FNV1a64 agreement hash for all 61,537,395 partitions of size 0 <= n <= 75 (p(75) = 8,118,264), reproducing the prior n <= 65 baseline exactly (4,035,765 P-positions incl. [], 15,586 PSC excl. [], 136 PSC in N) and passing the bank-prescribed calibrations (six printed Grundy anchors, Proposition 10, Theorem 11 with the lambda_1 >= 3 guard) — found zero violations of Conjectures 1, 7, 8 and 9, extending the verified frontier of Conjectures 7, 8 and 9 from n <= 65 to n <= 75, with no claim beyond n = 75 and no proof or counterexample asserted.

## Check it yourself

    sh verify-it-yourself/run_checks.sh

Expected last line: `ALL CHECKS PASS` · time: under 1 second (single core, stdlib Python 3).
The checker validates the object files against each other, against the partition numbers
recomputed from the pentagonal recurrence, and against the recorded baselines. For a full
re-derivation from the game rules (rebuild both C solvers, rerun the whole sweep, compare all
fields), ~4-5 minutes single core on a 2024 laptop (measured here: 178 s solver A + 33 s solver B
under moderate background load):

    FULL=1 sh verify-it-yourself/run_checks.sh

## Compared to

- Paper's own computation: "We verified Conjecture 9 for partitions of n ≤ 50"
  (arXiv:2606.16828v1, §5.1, fetched 2026-11-30T20:25Z).
- Bank target `crim-partition-game-even-rank-conjectures` (bank `main`, status_checked
  2026-11-06): p1 at n ≤ 65 — STALE frontier; draft PR #1095 (updated 2026-11-19) proposes p1 at
  n ≤ 75, which this package claims. Negative run of 2026-11-16 (two C++20 solvers): n ≤ 65.
- No published or repo record covers any of 66 ≤ n ≤ 75 (search 2026-11-30, scout.md;
  panel/novelty re-checks independently).

## Not claimed

- No proof of any conjecture (branch A): Conjecture 1 is proved on paper by others (Zeng
  2026-08-29; Schreib 2026-09-05); nothing here proves 7, 8, or 9.
- No counterexample (branch B): none was found at any n ≤ 75.
- Nothing beyond n = 75; no claim about asymptotics or about Conjectures 2–6 (their printed
  values are used only as calibration anchors, exactly as the bank criterion prescribes).
- The `hash` field is a content checksum tying each row to the full Grundy map — evidence of
  cross-implementation agreement, not a proof.
- p(n) = A000041 validates the enumerators, not the game logic; game-logic evidence is the
  printed-Grundy/Prop10/Thm11 calibration battery, the n ≤ 65 prior baseline, and A-vs-B
  agreement on all fields.

## Credits

- Game and conjectures: I. Bašić, E. Gottlieb, M. Krnc, "CRIM: A Natural Game on Integer
  Partitions", arXiv:2606.16828v1 (2026). https://arxiv.org/abs/2606.16828
- Prior art and the n ≤ 65 baseline: draft PR #1095 by RainRat (bank corrections, negative run
  2026-11-16); Conjecture 1 paper proof by Zeng (2026-08-29) and Schreib (2026-09-05); Lean
  formalization by Mehat (Zenodo, 2026-08-23); Question 1 settled by the-omega-institute/
  trureturing (commit f88c5c7).
- Verification package: CyberTuz (V3R1T4S run 2026-11-30-2025), two independent solvers built in
  isolated contexts (solver A + cross-agreement checksums; solver B with its own naive Python
  reference).
