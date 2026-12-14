# CLAIM — CRIM on integer partitions: exhaustive conjecture verification to n = 75

**Claim (one sentence).** Two independently written bottom-up dynamic-programming solvers for the
CRIM game (arXiv:2606.16828v1) — one enumerating partitions in descending lexicographic order with
a combinatorial rank table, one in ascending colexicographic order with a perfect-packing rank —
agree on the Sprague-Grundy P/N classification, the exact P-position counts, the Dyson-rank
distributions, and 64-bit per-n agreement hashes for **all 61,537,395 partitions of every size
0 ≤ n ≤ 75**, finding **zero violations** of Conjecture 1 (every P-position has even Dyson rank),
Conjecture 7 (melds of losing thick hooks are losing: 23,617 melds, all in P), Conjecture 8 (losing
hook stacks Γ_{r,c} ⊲ λ are losing: 8,885,042 stacks, all in P), and Conjecture 9 (parity
self-conjugate N-positions are exactly the stacks of odd hooks ending [1]: 36,597 PSC partitions,
0 peel violations under both readings), extending the previously verified frontier from n ≤ 65 to
n ≤ 75 and reproducing the n ≤ 65 baseline exactly.

- **target id:** `crim-partition-game-even-rank-conjectures`
- **claimed partial win:** p1 as proposed in draft PR #1095 (this is the run's goal, verbatim from
  target.md):

> p1: Extend exhaustive verification of Conjecture 9 (characterization of parity self-conjugate
> N-positions), Conjecture 7 (melds of losing thick hooks), and Conjecture 8 (losing hook stacks
> Gamma_{r,c} <| lambda) beyond n <= 65 to all 61,537,395 partitions of size 0 <= n <= 75
> (p(75) = 8,118,264), by two independent bottom-up dynamic programming solvers that reproduce all
> n <= 65 results (4,035,765 P-positions, 15,586 PSC partitions, 136 PSC in N) and agree on the
> exact count of P-positions and Dyson-rank distributions for every n <= 75.

- **Success criterion (bank `main`, verbatim, branch A form):**

> CONFIRMED: either (A) a kernel-checked formal proof (Lean, Rocq or Isabelle; no sorry, admitted
> goals or axioms beyond the system's standard ones) of one of Bašić, Gottlieb, and Krnc's
> normal-play P-position conjectures (Conjecture 1, Conjecture 7, Conjecture 8, or Conjecture 9),
> or of a complete closed-form characterization of the 4-part P-positions (Question 1) proved by
> establishing internal stability (no P -> P move) and external stability (every non-P 4-part
> partition has a legal row/column move to P, using Theorem 11 for 3-part row removals); OR (B) an
> explicit counterexample partition lambda refuting Conjecture 1 (with size n > 50), Conjecture 7,
> Conjecture 8, or Conjecture 9, verified by two independently written normal-play CRIM solvers
> that both reproduce the authors' computational baseline for all partitions of size n <= 50 (no
> odd-rank P-position, and Conjecture 9 holding) and the paper's printed values (Proposition 10,
> Theorem 11, and the Sprague-Grundy values printed with Conjectures 2-5, for example
> G(R^1_{3,2}) = 3 and G(R^4_{6,5}) = 5) and agree on the P/N status of lambda and all its
> reachable subpartitions (with all package files strictly <= 1 MB per kit/SUBMIT.md).

This claim does NOT meet branch A (no formal proof) and asserts no counterexample (branch B).
It is the enumerated partial win p1 above.

## What is new here (honest scope)

- The paper (arXiv:2606.16828v1, 2026-06-15) states: "We verified Conjecture 9 for partitions of
  n ≤ 50". The bank's stale p1 records verification to n ≤ 65 (negative run of 2026-11-16, two
  C++20 solvers). **This package extends the exhaustive verification of Conjectures 1/7/8/9 to
  66 ≤ n ≤ 75** — 47,216,698 partitions beyond the old frontier — and re-derives 0 ≤ n ≤ 65 as
  calibration.
- Conjecture 1 is proved on paper (Zeng 2026-08-29, Corollary 1.2; Schreib 2026-09-05; see
  target_record.md): our C1 check is a *confirmation of prior theory*, not a new result. The
  novel verification content is C7, C8, C9 (and C1 as baseline) over 66..75.
- p(n) = A000041 is checked at every n: this validates the *enumerators*, not the game logic (the
  enumeration is partition-complete by construction). The game-logic evidence is: six printed
  Grundy anchors, Proposition 10 and Theorem 11 closed forms, the n ≤ 65 baseline from a prior
  independent run, and the A/B cross-agreement on all fields including per-n hashes.

## Conventions (pinned)

- P-counts include the empty partition [] (P(0) = 1; terminal, G([]) = 0). The n ≤ 65 baseline
  figure 4,035,765 includes [].
- `psc` includes the vacuously PSC [] at n = 0; the baseline's 15,586 excludes it (15,587 = 15,586
  + 1). `psc_N` excludes [] ([] has G = 0).
- Meld property "meld of ≥ 1 losing thick hooks" excludes [] (identity, not a meld); C7 counts
  melds of ≥ 2.
- C8 stacks counted with μ ≠ []; the 1,369 degenerate stacks Γ_{r,c} ⊲ [] (hooks themselves) are
  reported separately as `stack_we`.
- Conjecture 9 peel readings: (a) hooks odd, final element [1]; (b) additionally every hook
  self-conjugate (r = c). The paper says "odd self-conjugate hooks", so (b) is the literal
  reading; (a) is the weaker reading. Both give 0 violations.
- rank_hist at n = 0 is not applicable (the single position [] has Dyson rank 0; its
  P-membership is carried by P(0) = 1 and hash(0) by the FNV basis): solver A omits the
  field, solver B writes an empty list. The checker enforces exactly this convention at
  n = 0; "agree on every statistic field" covers rank_hist for n = 1..75.

## Object

`object/results_a_2_75.jsonl` and `object/results_b_2_75.jsonl`: one JSON line per n = 0..75 with
fields n, p, P, odd_rank_P, psc, psc_N, viol_a, viol_b, oae, oae_in_N, eao_bad, meld2, meld2_bad,
stack, stack_bad, stack_we, hash, rank_hist (rank_hist omitted at n = 0). The two files come from
the two independent solvers; they agree on every field at every n (checked by
`verify-it-yourself/check_object.py`). Per-n `hash` = Σ FNV1a64("λ1,λ2,...") · (G(λ)+1) mod 2^64
over all partitions of size n — a content checksum tying each row to the full Grundy map, not a
proof; re-derivation path in RUN_IT_YOURSELF.md.
