# RUN_IT_YOURSELF

From this folder, in a fresh shell. Requirements: Python 3 (standard library only) for the
default path; additionally a C compiler (clang or gcc) for the full path.

The package is a byte-exact object attested by SHA256SUMS: every file, line endings
included, is stored as-is in the branch, so a plain checkout reproduces the attested
bytes on any platform. If a git-side translation is suspected, verify with
`sha256sum -c SHA256SUMS` before running anything else.

## 1. Object-level consistency (fast)

    sh verify-it-yourself/run_checks.sh

Expected last line: `ALL CHECKS PASS`. Runtime: under 1 second. Exit code 0 on success, 1 on any
mismatch (tested: corrupting one digit of `object/results_a_2_75.jsonl` makes it exit 1 with
three FAIL lines).

What it checks (verify-it-yourself/check_object.py, ~120 lines, stdlib only):
1. both object files parse and cover exactly n = 0..75;
2. p(n) equals the partition number recomputed via the pentagonal recurrence (both files), and
   p(75) = 8,118,264;
3. solvers A and B agree on all 16 statistic fields plus rank_hist at every n;
4. all violation fields are zero at every n (odd_rank_P, viol_a, viol_b, meld2_bad, stack_bad,
   oae_in_N, eao_bad);
5. rank_hist: width n+1, all odd-rank entries zero, sums to P;
6. n ≤ 65 totals equal the prior independent run's baseline (14,320,697 partitions; 4,035,765 P;
   15,587 psc incl. []; 136 psc_N; 7,709 melds; 2,074,930 stacks);
7. n ≤ 75 totals equal the claimed values;
8. the recorded stats files carry the printed-Grundy calibration receipts and Prop10/Thm11
   checks; object/calib_extra_a.txt carries the PS_6/PS_7 anchors.

## 2. Full re-derivation from the game rules (optional, ~4-5 min single core)

    FULL=1 sh verify-it-yourself/run_checks.sh

Rebuilds `how-we-built-it/solver_a.c` and `how-we-built-it/solver_b.c` (clang or gcc, -O2),
reruns both full sweeps over n = 0..75, and compares every field of both fresh runs against the
object. Expected: two extra `PASS fresh sweep from solver_x.c reproduces the object on all
fields` lines and the same final `ALL CHECKS PASS`. Measured on the recording machine: solver A
178 s + solver B 33 s under moderate background load; on an idle laptop expect less.

Manual variants (note the different CLIs: solver A takes `<NMAX> <outfile>`; solver B takes
`small` or `full` and writes `out_b_75.jsonl` + `stats_b_75.txt` into its working directory):

    clang -O2 -o solver_a.exe how-we-built-it/solver_a.c && ./solver_a.exe 75 my_a.jsonl
    clang -O2 -o solver_b.exe how-we-built-it/solver_b.c && ./solver_b.exe full

Progress prints every 10 sizes; each run ends with its calibration battery
(`CALIB-FAILS: 0` for A; per-line `-> PASS` for B). Then compare `my_a.jsonl` against
`object/results_a_2_75.jsonl` and B's `out_b_75.jsonl` against `object/results_b_2_75.jsonl` —
the sweeps are deterministic and should match on every field.

## 3. What the two solvers are

- Solver A (descending-tuple lexicographic enumeration, combinatorial rank table, mex-interval
  Grundy) and its naive Python reference `reference_py.py`;
- Solver B (ascending colexicographic enumeration, perfect-packing rank from a Q[s][c] table) and
  its naive Python reference `ref_small.py`;
- `small_n_comparison.txt`: B's small-n cross-validation output (0 mismatches).

Both solvers implement the same rules (row move removes the i-th part; column move j decrements
every part ≥ j and drops zeros — see RULES_AND_SOURCES.md for the verbatim paper text), with no
shared code and different authors/contexts.
