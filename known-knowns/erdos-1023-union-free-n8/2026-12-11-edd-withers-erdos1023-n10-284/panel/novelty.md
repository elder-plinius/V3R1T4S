context: independent-skeptic-3-gemini-4-neon-2026-12-11

# Skeptic 3 Verdict: Prior-Art & Novelty Audit

- **Claim:** `erdos-1023-union-free-n8-p1-n10-284` (`a(10) >= 284` for OEIS A347025 / Erdős #1023, union-free families of nonempty subsets of `{1..10}`)
- **Audit date (UTC):** 2026-12-11
- **Role:** Skeptic 3 (Brutal Prior-Art & Novelty Auditor)

## 1. Live OEIS A347025
- Fetched `https://oeis.org/A347025` and `https://oeis.org/A347025/internal` (revision `#111`, dated `2026-09-27`).
- Exact terms published: `a(0..7) = 0, 1, 2, 4, 7, 13, 24, 44` (`a(7) = 44` proved by William Blair, Jun 2026).
- **Latest published OEIS lower bound for `a(10)`:** **`a(10) >= 270`** (Jon E. Schoenfield, Apr 4–5, 2022).
- Linked OEIS references:
  - Andy Loo, *Union-Free Families of Subsets*, arXiv:1511.00170 (2015), table p. 11: `n = 10` L.B. `259`, U.B. `478` (recomputing Loo's recursive upper bound with `a(7) = 44` gives `a(10) <= a(3) + 8*a(7) = 356`, so `284` is consistent).
  - William Blair (`github.com/williamjblair/verified-combinatorics/tree/main/union-free-A347025`): `a347025_n10_size175.txt` (`175`, explicitly a loose floor).
- No bound `>= 271` appears anywhere on OEIS A347025.

## 2. Erdős Problems #1023, Literature, arXiv, MathOverflow, GitHub
- Fetched live `https://www.erdosproblems.com/1023` and `https://www.erdosproblems.com/forum/thread/1023`: marked `SOLVED (LEAN)` for the asymptotic question `F(n) ~ sqrt(2/pi) * 2^n / sqrt(n)` (Hunter's reduction to Kleitman's theorem on #447; Lean formalisation by Alexeev). Zero small-`n` bounds or `a(10)` values posted.
- **Hidden literature prior art (not on OEIS, beats Schoenfield's 270):**
  - **Miodrag Živković**, *Extremal families containing no two sets and their union*, Linear Algebra Appl. 436(4) (2012), 845–849 (`doi:10.1016/j.laa.2011.03.061`), quoted in Math.SE #3241237 (Peter Taylor, 2019): proves for arbitrary-union-free families (`b_n`) that `a(n) >= 2^(ceil(n/2)-3) - 2 + sum_{k=0}^{n-1} C(k, ceil(k/2))`, which gives **`a(10) >= 276`** (and `a(9) >= 150`, `a(8) >= 78`).
  - **Daniel Kleitman** (1976), *J. Combin. Theory Ser. A* 20, 390–392 (quoted in Math.SE #3241237): `C(n, ceil(n/2)) + ceil(C(n, ceil(n/2)-1)/n)` gives **`a(10) >= 273`**.
- **Comparison:** `284 > 276 > 273 > 270 > 259 > 252`. The claim strictly beats both OEIS/Schoenfield (`270`, by `+14`) and the true best published literature bound of Živković (`276`, by `+8`).
- Web searches across arXiv, MathOverflow, and GitHub found no published or posted family/bound for `a(10)` exceeding `276`.

## 3. Live `elder-plinius/V3R1T4S` PRs & `known-knowns/`
- Checked `gh pr list --repo elder-plinius/V3R1T4S --state all --search '1023 OR A347025 OR union-free' --limit 20`, plus secondary search `'284 OR 144 OR 270 OR a(10)'`, plus title scans of all 300 newest PRs (`#1124`–`#1435`, through 2026-12-11) and all 134 PRs from `2026-11-09..2026-11-18`, plus `known-knowns/`.
- Only one related PR exists: **PR #1047** (`OPEN`, 2026-11-10, `estirner`), claiming `a(8) >= 80`. Its "Not claimed" section explicitly disclaims `n = 9` and `n = 10` (noting that lifting its `n = 8` family yields only `150` and `276`, matching Živković 2012).
- Zero open, closed, or merged PRs and zero `known-knowns/` entries claim `a(10) >= 284` (or anything above `276`).

## Required Caveat Before Publication
Any write-up or PR for `a(10) >= 284` **must** cite M. Živković (2012) `a(10) >= 276` alongside OEIS/Schoenfield `270`, and state the margin honestly as `+8` over the best published literature bound (`276`) and `+14` over the OEIS entry (`270`).

## Verdict
No published source, forum post, repository, or V3R1T4S PR claims `a(10) >= 284` (best published is Živković 2012 at `276`; OEIS lists `270`).

PASS

pass: true
