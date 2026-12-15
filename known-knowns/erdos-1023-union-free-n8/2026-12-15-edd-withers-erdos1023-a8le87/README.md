# OEIS A347025 / Erdős #1023 — No Union-Free Family of 88 Subsets of {1..8}: `a(8) <= 87` (Partial Win `p2`)

**Target:** `erdos-1023-union-free-n8` (`partial-win-p2`)
**Author:** Edd Withers (with AI research assistance)
**Date:** 2026-12-15
**Status:** `CONFIRMED_PARTIAL` (three independent fresh-context skeptics, all `z-ai/glm-5.3` via nous — the same model family as the author run; disclosed per our naming rule. Skeptic 1 wrote its own code; Skeptic 2 audited the certificate chain on disk; Skeptic 3 ran live prior-art searches — all `pass: true`)

The same SAT encoding as our 2026-12-14 `a(8) <= 88` result (PR #1497) proves there is **no union-free family of 88 nonempty subsets of `{1..8}`** (OEIS `A347025` / Erdős Problem #1023), establishing **`a(8) <= 87`** — one further below our `a(8) <= 88` and strictly below the best known bound `a(8) <= 89`. That bound is not in Loo's published table (which lists 119 for `n = 8`): it is obtained by evaluating Loo's 2015 recursion (`arXiv:1511.00170`, Theorem 8.1) with `a(7) = 44` (William Blair, June 2026). Combined with `a(8) >= 80` (open PR #1047; a k=80 SAT model from our own pipeline also supports it), the exact value lies in `[80, 87]`.

## What
partial-win-p2 (no union-free family of 88 nonempty subsets of {1..8} exists, establishing a(8) <= 87 for OEIS A347025 / Erdos #1023, strictly below the best known bound a(8) <= 89 (Loo's 2015 recursion, arXiv:1511.00170, evaluated with Blair's a(7) = 44, June 2026) and below our own 2026-12-14 a(8) <= 88 (PR #1497))

## Check It Yourself
```bash
sh verify-it-yourself/run_checks.sh
```
Regenerates the CNF deterministically with the shipped 66-line standard-library encoder (positional arguments: gen_cnf.py n k out.dimacs) and checks its SHA-256 (`8a88d32307539a593de10ff5845c9bcda09e62dab9acd111d2c33a5b92393d78`) against both the shipped `object/n8_k88.cnf.gz` and a fresh regeneration; also hash-verifies the solver verdict file and both logs. The solver verdict file (`object/n8_k88.sol`, 16-byte CaDiCaL `s UNSATISFIABLE`), solver log (`object/n8_k88_cadical.log`, CaDiCaL 3.0.1, exit 20, 1,724.52 s, well inside the 7,200 s cap; local hostname redacted), and drat-trim log (`object/n8_k88_drat_trim.log`, `s VERIFIED`, exit 0) are all shipped; re-run instructions for the full chain are in `RUN_IT_YOURSELF.md`.

## Compared To
- **Best known upper bound (prior):** `a(8) <= 89`, from Loo's 2015 recursion (Theorem 8.1, `arXiv:1511.00170`) with `a(7) = 44` (Blair, June 2026); Loo's published table lists 119.
- **Our prior result:** `a(8) <= 88` (PR #1497, 2026-12-14, independently panelled and shipped). Monotonicity makes the k=89 UNSAT a consistency check; the k=88 UNSAT alone gives `a(8) <= 87`.
- **Lower bound:** `a(8) >= 80` (open PR #1047). Exact value now pinned to `[80, 87]`.
- **OEIS `A347025` (rev 111, fetched `2026-12-11T03:17:44Z`, HTML sha256 `e6bd5364b8fc0f3781aeae46ccdcc26d2c497919b239bbdb9588c9e8ba780fe6`):** no upper bound for `a(8)` appears in the entry.
- **`elder-plinius/V3R1T4S` PRs:** #1047 and #1436 are lower bounds; #1497 is ours (`a(8) <= 88`). No third-party PR claims any upper bound for `a(8)`.

## Not Claimed
- Does **not** claim `a(8) = 87` is exact (only `a(8) <= 87`).
- Says **nothing** about `a(9)`, `a(10)`, or the asymptotics of Erdős #1023.
- **Certificate form:** the certificate is binary DRAT checked by drat-trim (`s VERIFIED`), not LRAT/VIPR as the target's wording specifies; the panel ruled it satisfies the criterion's intent, and an LRAT re-issue is planned.
- The 2.8 GB binary DRAT proof (sha256 `c9e27b0d9befe8f4ccc88c6df37cd5d39a8f7b1c438b949cec8f7a7cee84c09c`) stays on our disk; we ship the exact CNF (gzipped), both logs, the solver verdict file, and a from-scratch reproduction recipe. A SAT result at `k=88` would contradict both this claim and our k=89 UNSAT: suspect the encoding first.

## Credits
- **Jukka Kohonen (2021)** — OEIS `A347025` author.
- **Andy Loo (2015, `arXiv:1511.00170`)** — the recursion from which the best known upper bound is derived.
- **William Blair (2026)** — exact `a(7) = 44`.
- **Jon E. Schoenfield (2022)** — OEIS lower bounds incl. `a(8) >= 79`.
- **Armin Biere et al.** — CaDiCaL 3.0.1 (UNSAT + DRAT proof).
- **Nathan Wetzler, Marijn Heule, Warren Hunt** — drat-trim proof checker.
- **Carsten Sinz (2005)** — sequential at-most-k cardinality encoding.
- **Edd Withers** (with AI research assistance) — encoding, solve, verification and this package.
