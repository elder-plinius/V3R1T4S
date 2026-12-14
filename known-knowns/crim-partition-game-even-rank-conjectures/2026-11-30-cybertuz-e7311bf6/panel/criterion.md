# CRITERION skeptic — verdict (run 2026-11-30-2025, package claim/)

context: subagent

## Claim under review

Enumerated partial win p1, PR-#1095-proposed wording (quoted verbatim in CLAIM.md): exhaustive
verification of Conjectures 9, 7, 8 beyond n <= 65 to all 61,537,395 partitions of
0 <= n <= 75 (p(75) = 8,118,264), by two independent bottom-up DP solvers that reproduce all
n <= 65 results (4,035,765 P-positions, 15,586 PSC partitions, 136 PSC in N) and agree on the
exact count of P-positions and Dyson-rank distributions for every n <= 75. Branch A (formal
proof) is explicitly not claimed; branch B (counterexample) explicitly not asserted.

## Checks performed (files named relative to claim/)

1. `python3 verify-it-yourself/check_object.py` from claim/: exit 0, last line ALL CHECKS PASS.
   All 26 package files verify against SHA256SUMS (`sha256sum -c`); INDEX.csv hash for
   object/results_a_2_75.jsonl matches SHA256SUMS.
2. Object files: 76 rows each, exactly n = 0..75; both files agree on all 16 statistic fields +
   rank_hist at every n (checker check 3); all violation fields zero at every n; rank_hist width
   n+1, odd entries zero, sums to P; p(n) equals pentagonal-recurrence partition numbers,
   p(75) = 8,118,264.
3. Quantifier arithmetic, recomputed independently from the object rows: rollup 0..65 =
   14,320,697 partitions, P 4,035,765 (incl. []), psc 15,587 (incl. []) = 15,586 excl. [],
   psc_N 136, meld2 7,709, stack 2,074,930 — the PR-#1095 baseline exactly; rollup 0..75 =
   61,537,395 partitions, P 17,320,629, psc 36,597, psc_N 216, meld2 23,617, stack 8,885,042,
   stack_we 1,369 — the claimed totals exactly. 61,537,395 - 14,320,697 = 47,216,698 new
   partitions, as CLAIM.md states.
4. Independent re-implementation from the paper rules as quoted in RULES_AND_SOURCES.md (my own
   code, not derived from the solver sources): reproduces every object field — P, odd_rank_P,
   psc, psc_N, viol_a, viol_b, oae, oae_in_N, eao_bad, meld2, meld2_bad, stack, stack_bad,
   stack_we, hash, rank_hist — for n = 0..12, including the per-n hash
   FNV1a64("l1,l2,...") * (G+1) summed mod 2^64. This confirms the hash field means what
   CLAIM.md says and that the object's statistics derive from the paper's game (row move deletes
   a part; column move decrements every part >= j, drops zeros; G([]) = 0; mex). My first two
   attempts had my own rule bugs (zero parts not dropped; untouched parts dropped) and the
   object correctly disagreed — the pinned "drops zeros" convention is load-bearing and correctly
   implemented in both solvers.
5. Full re-derivation from source on this machine (clang 18, Windows): fresh sweep from
   how-we-built-it/solver_a.c reproduces object/results_a_2_75.jsonl on all fields (checker
   FULL=1 line "PASS fresh sweep from solver_a.c reproduces the object on all fields"). The
   shipped checker's FULL path then crashed on solver B — a checker bug, not a data failure (see
   defects). I reran how-we-built-it/solver_b.c manually in its actual `full` mode: the fresh
   out_b_75.jsonl is byte-identical to object/results_b_2_75.jsonl, with its calibration battery
   (six printed Grundy anchors, Prop 10, Thm 11 with the lambda_1 >= 3 guard) passing live.
6. Solver independence: solver A = descending-tuple lexicographic enumeration, combinatorial
   rank table Ptab[k][m], interval-fill conjugate, snprintf-based FNV; solver B = ascending-tuple
   ascending-colex enumeration, perfect-packing rank Q[s][c], forward-pointer conjugate heights,
   manual digit FNV, per-size emission-count guard. No shared implementation code; shared items
   are the necessarily-common hash specification, output schema and game rules. Both are
   bottom-up DP (all referenced states strictly smaller). Same package author in two isolated
   contexts; residual same-author risk is mitigated by external anchors: the six printed Grundy
   values, Prop 10 on all 2-part and Thm 11 (lambda_1 >= 3) on all 3-part partitions to n = 75,
   solver B's independent Python reference comparison over the full G map to n = 30
   (how-we-built-it/small_n_comparison.txt), and the n <= 65 baseline of the prior 2026-11-16
   run (two C++20 solvers).
7. Non-subsumption, from the-record-we-beat/ only: bank main p1 covers n <= 65 (and only C1+C9);
   PR #1095 (draft, unmerged) proposes the n <= 75 wording but its recorded result is the
   2026-11-16 negative run at n <= 65; the paper verified C9 only to n <= 50; TROPHY_CASE_snapshot
   has no CRIM rows. Nothing in the snapshots covers 66..75 or proves C7/C8/C9. C1 is proved on
   paper by others (Zeng, Schreib) and the package claims its own C1 check only as confirmation
   of prior theory.
8. Conventions: pinned in CLAIM.md (P includes []; psc includes [], so baseline 15,586 is
   excl. [] and rollups read 15,587; psc_N excludes []; melds of >= 2, identity excluded; stacks
   with mu != [], the 1,369 degenerate Gamma<|[] reported separately as stack_we; C9 checked
   under both peel readings — odd hooks, and additionally self-conjugate hooks — 0 violations
   under each). The quoted p1 baseline numbers match the package's rollups under exactly these
   conventions. Nothing is stretched: no number is redefined between sections.
9. Null model: the package makes no statistical claim anywhere. PREREG.md (frozen
   2026-11-30T20:40Z, before results) states the null design explicitly: deterministic exhaustive
   computation, every partition visited, no sampling, exact integer/hash equality against fixed
   recorded baselines. Confirmed — no p-values, confidence language or sampling in the package.
10. Honesty framing: CLAIM.md and README.md mark the bank-main entry stale, claim neither branch
    A nor B, and state the hash is "a content checksum ... not a proof" and that p(n) validates
    the enumerators, not the game logic. The calibration battery is exactly what the bank's own
    success criterion prescribes for solver validation (authors' baseline + printed values
    Prop 10 / Thm 11 / G(R^1_{3,2}) = 3, G(R^4_{6,5}) = 5, etc.).

## Defects found (non-blocking; none affect the numbers)

- verify-it-yourself/check_object.py (FULL=1 branch) invokes solver B as
  `solver_b_repro.exe 75 repro_b.jsonl`, but how-we-built-it/solver_b.c only accepts `small` or
  `full` as argv[1]; the B fresh-sweep step therefore always fails (FileNotFoundError on
  repro_b.jsonl) right after solver A's PASS line, and the checker does not check the run's exit
  code. RUN_IT_YOURSELF.md's manual solver-B variant (`./solver_b.exe 75 my_b.jsonl`) has the
  same wrong CLI; the correct invocation is `./solver_b.exe full` (writes out_b_75.jsonl +
  stats_b_75.txt in the working directory). I completed B's rerun manually; byte-identical.
- Minor prose/artifact drift: HOW_WE_FOUND_IT.md says solver B's reference validation went to
  n <= 20 (<= 26 "on the full output"); the recorded small_n_comparison.txt actually covers
  n = 0..30 — drift in the favorable direction.
- object/stats_a_2_75.txt prints "psc 15587 (expect 15586)" — the documented incl-[]-vs-excl-[],
  delta, explained in CLAIM.md's conventions; not an error.

## Verdict

Every element of the named p1 is evidenced: exhaustive sweep over all 61,537,395 partitions of
0 <= n <= 75 (partition counts verified against the pentagonal recurrence; enumeration
completeness enforced by p(n) equality, solver B's emission-count guard, and cross-agreement of
independent ranking schemes); two genuinely independent bottom-up DP solvers agreeing on every
statistic, rank histogram and per-n agreement hash at every n; n <= 65 baseline reproduced
exactly under pinned conventions; calibrations exactly the bank-prescribed anchors, all passing
(included in my live re-derivation); zero violations of C1/C7/C8/C9, with non-vacuous checked
classes (36,597 PSC, 23,617 melds, 8,885,042 stacks); no proof or counterexample claimed; no
statistical claim; nothing in the snapshots already covers 66..75. The one reproducibility bug
is in the package's own checker tooling, not in the data, and I closed the gap it left by
rerunning solver B in its real mode (byte-identical).

confirmed_scope: Exhaustive checksum-level (not formal-proof) verification by two independently written bottom-up dynamic-programming solvers — agreeing on every statistic field, Dyson-rank histogram and per-n FNV1a64 agreement hash for all 61,537,395 partitions of size 0 <= n <= 75 (p(75) = 8,118,264), reproducing the prior n <= 65 baseline exactly (4,035,765 P-positions incl. [], 15,586 PSC excl. [], 136 PSC in N) and passing the bank-prescribed calibrations (six printed Grundy anchors, Proposition 10, Theorem 11 with the lambda_1 >= 3 guard) — found zero violations of Conjectures 1, 7, 8 and 9, extending the verified frontier of Conjectures 7, 8 and 9 from n <= 65 to n <= 75, with no claim beyond n = 75 and no proof or counterexample asserted.

pass: true
