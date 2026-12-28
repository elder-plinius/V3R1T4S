# OEIS A347025 / Erdős #1023 — Explicit Union-Free Family of 284 Subsets of {1..10} (Partial Win `p1`)

**Target:** `erdos-1023-union-free-n8` (`partial-win-p1`)
**Author:** Edd Withers (with AI research assistance)
**Date:** 2026-12-11
**Status:** `CONFIRMED_PARTIAL` (`3/3` independent cross-model skeptic panel `pass: true`)

`object/union_free_n10_284.txt` (SHA-256 `07100a5e98aff8335453cf6e7bdbd6b82cbc4fbeb2f2b9f548f03082451d44bf`) lists **284 distinct nonempty subsets of `{1, ..., 10}`** (`2` of size 3, `40` of size 4, `242` of size 5) such that no member equals the union of any nonempty subset of other members in the family, establishing **`a(10) >= 284`** for OEIS `A347025` / Erdős Problem #1023.

## What
partial-win-p1 (explicit union-free family of 284 nonempty subsets of {1..10}, establishing a(10) >= 284 for OEIS A347025 / Erdos #1023)

Layer profile: `k3=2, k4=40, k5=242`, inclusion-maximal, `+8` above Živković (2012) `276`, `+14` above OEIS `270`.

## Check It Yourself
```bash
bash verify-it-yourself/run_checks.sh
```
Runs the zero-dependency Python 3 frozenset verifier (`verify-it-yourself/verify.py`), brute-force self-tests exact `a(1..3) = 1, 2, 4` plus 4 negative controls, verifies the object SHA-256, and checks all 284 subsets in `< 0.1 s`. See `RUN_IT_YOURSELF.md`.

## Compared To
- **OEIS `A347025` (rev 111, fetched `2026-12-11T03:17:44Z`):** Jon E. Schoenfield (2022) lists `a(10) >= 270`. Our explicit family beats OEIS by **`+14`** (`284` vs `270`).
- **Best published literature bound:** M. Živković (2012) established `a(10) >= 276` (also matched by the iterated middle-layer lift `80 + 70 + 126 = 276`). Our non-lifted family beats Živković (2012) by **`+8`** (`284` vs `276`).
- **Upper bound sanity:** Andy Loo (2015, `arXiv:1511.00170`) gives `a(10) <= 356`; `284 <= 356`.
- **Upstream `elder-plinius/V3R1T4S` PRs (checked `2026-12-11`):** Open PR `#1047` claims `a(8) >= 80` only and explicitly disclaims `n = 9` and `n = 10`. Zero PRs claim `a(10) >= 284` (or anything above `276`).

## Not Claimed
- Does **not** solve the general asymptotic Erdős Problem #1023 for all `n`.
- Does **not** claim `a(10) = 284` is exact (only the lower bound `a(10) >= 284`).
- Does **not** claim a new `n = 8` record (our `n = 8` witness of size 80 ties open PR `#1047` and is excluded from this claim).

## Credits
- **Jukka Kohonen (2021)** — OEIS `A347025` author.
- **M. Živković (2012)** — prior literature lower bound `a(10) >= 276`.
- **Jon E. Schoenfield (2022)** — OEIS `A347025` published lower bounds `a(8) >= 79`, `a(9) >= 144`, `a(10) >= 270`.
- **Andy Loo (2015, `arXiv:1511.00170`)** — recursive upper bound `a(10) <= 356`.
- **William Blair (2026)** — exact `a(7) = 44`.
- **Edd Withers** (with AI research assistance) — non-lifted `n = 10` witness (`284`) and verification package.
