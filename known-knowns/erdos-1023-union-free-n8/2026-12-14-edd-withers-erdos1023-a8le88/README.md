# OEIS A347025 / Erdős #1023 — No Union-Free Family of 89 Subsets of {1..8}: `a(8) <= 88` (Partial Win `p2`)

**Target:** `erdos-1023-union-free-n8` (`partial-win-p2`)
**Author:** Edd Withers (with AI research assistance)
**Date:** 2026-12-14
**Status:** `CONFIRMED_PARTIAL` (three independent fresh-context skeptics, all `z-ai/glm-5.3` via nous — the same model family as the author run; disclosed per our naming rule — Skeptics 1 and 2 wrote their own code; Skeptic 3 ran live prior-art searches — all `pass: true`)

A complete SAT encoding (with Sinz at-most constraints) of the union-free-family problem proves there is **no union-free family of 89 nonempty subsets of `{1..8}`** (OEIS `A347025` / Erdős Problem #1023), establishing **`a(8) <= 88`** — strictly below the best known upper bound `a(8) <= 89`. That bound is not in Loo's published table (which lists 119 for `n = 8`): it is obtained by evaluating Loo's 2015 recursion (`arXiv:1511.00170`, Theorem 8.1) with `a(7) = 44` (William Blair, June 2026). Combined with the known `a(8) >= 80`, the exact value lies in `[80, 88]`.

## What
partial-win-p2 (no union-free family of 89 nonempty subsets of {1..8} exists, establishing a(8) <= 88 for OEIS A347025 / Erdos #1023, strictly below the best known upper bound a(8) <= 89 obtained from Loo's 2015 recursion with Blair's a(7) = 44)

## Check It Yourself
```bash
sh verify-it-yourself/run_checks.sh
```
Regenerates the CNF deterministically with the shipped 66-line standard-library encoder and checks its SHA-256 (`0584813f7baeb9c367517219dfb0f114e71ed68a519b5c44b79402e2d3b9083c`) against both the shipped `object/n8_k89.cnf.gz` and a fresh regeneration; also hash-verifies the solver verdict file and both logs. The solver log (`object/n8_k89_cadical.log`, CaDiCaL 3.0.1 `s UNSATISFIABLE`, exit 20, 2,869.63 s, well inside the 5,400 s cap; local hostname redacted) and the drat-trim log (`object/n8_k89_drat_trim.log`, `s VERIFIED`, exit 0) are both shipped; re-run instructions for the full chain are in `RUN_IT_YOURSELF.md`.

## Compared To
- **Best known upper bound:** `a(8) <= 89`, obtained from Loo's 2015 recursion (Theorem 8.1, `arXiv:1511.00170`) with `a(7) = 44` (Blair, June 2026). Loo's published table itself lists 119 for `n = 8` (2015 values). Our result cuts the best known bound by 1 to `a(8) <= 88`.
- **Lower bound:** `a(8) >= 80` (open PR #1047; also verified in our runs). Exact value now pinned to `[80, 88]`.
- **OEIS `A347025` (rev 111, fetched `2026-12-11T03:17:44Z`, HTML sha256 `e6bd5364b8fc0f3781aeae46ccdcc26d2c497919b239bbdb9588c9e8ba780fe6`):** lists `a(0..7)` exact and the lower bounds; no upper bound for `a(8)` appears in the entry, comments, links or history — the 89 bound is derived from the recursion, not quoted.
- **`elder-plinius/V3R1T4S` PRs:** #1047 (`a(8) >= 80`) and #1436 (`a(10) >= 284`, ours) are lower bounds only; no PR claims any upper bound for `a(8)`.

## Not Claimed
- Does **not** claim `a(8) = 88` is exact (only `a(8) <= 88`).
- Says **nothing** about `a(9)`, `a(10)`, or the asymptotics of Erdős #1023.
- **Certificate form:** the certificate is binary DRAT checked by drat-trim (`s VERIFIED`), not an LRAT/VIPR certificate as the target's wording specifies; the panel ruled it satisfies the criterion's intent, and an LRAT re-issue is planned.
- The 4.0 GB binary DRAT proof (`n8_k89.proof`, sha256 `983cdf5edbfca6ddfbeb30595936276bcd40e0132033ddcb89cc3b9f41de4ec3`) is too large for GitHub and stays on our disk; we ship the exact CNF (gzipped), both logs, the solver verdict file, and a from-scratch reproduction recipe. A SAT result at `k=89` would contradict Loo's bound and indicate an encoding bug.

## Credits
- **Jukka Kohonen (2021)** — OEIS `A347025` author.
- **Andy Loo (2015, `arXiv:1511.00170`)** — the recursion from which the best known upper bound is derived.
- **William Blair (2026)** — exact `a(7) = 44`, the input that makes the recursion yield 89.
- **Jon E. Schoenfield (2022)** — OEIS lower bounds incl. `a(8) >= 79`.
- **Armin Biere et al.** — CaDiCaL 3.0.1 (UNSAT + DRAT proof).
- **Nathan Wetzler, Marijn Heule, Warren Hunt** — drat-trim proof checker.
- **Carsten Sinz (2005)** — sequential at-most-k cardinality encoding.
- **Edd Withers** (with AI research assistance) — encoding, solve, verification and this package.
