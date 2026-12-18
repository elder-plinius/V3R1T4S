*Internal skeptic report; relative paths refer to our run folder, not this package.*

context: independent-skeptic3-glm-5.3-nous-2026-12-15

# S3 Verdict — Brutal Prior-Art & Novelty Audit
Claim: erdos-1023-union-free-n8-p2-a8-le-87 — no union-free family of 88 nonempty subsets of {1..8}; a(8) <= 87 (OEIS A347025).
Date: 2026-12-15

## 1. OEIS A347025 (live, fetched this run)
Terms: 0,1,2,4,7,13,24,44 (n=0..7). a(8) absent. Latest update Blair a(7)=44 (Jun 06 2026). No comment, link, reference or formula gives any a(8) upper bound, let alone <= 87. Internal/history page: only a(8)-related line is the lower bound a(8) >= 79 (Schoenfield). Best upper bound derivable from the entry is Loo's recursion with a(7)=44: a(8) <= 89. No kill there.

## 2. erdosproblems.com/1023, arXiv, web
Problem 1023 page: zero proof expositions, zero proof claims; comments are asymptotic (F(n) ~ binom(n,n/2)), no finite-n=8 bound. Web/arXiv searches for "a(8) <= 87/88", "no union-free family of 88", A347025 upper bounds: nothing. Only hits are asymptotic literature (Loo 2015 arXiv:1511.00170, Coppersmith–Wimmer 1998, Fox, Ordentlich multiset variant — different problem). No published/preprinted a(8) <= 87 or <= 88, no impossibility proof for an 88- or 89-family.

## 3. elder-plinius/V3R1T4S PRs (gh pr list, state=all, '1023 OR A347025 OR union-free')
- #1497 a(8) <= 88 SAT proof — OPEN, author eddwithers, branch claim/2026-12-14-edd-withers-erdos1023-a8le88. OURS. No third-party PR claims any a(8) upper bound.
- #1436 a(10) >= 284 — ours, lower bound, irrelevant to novelty.
- #1047 a(8) >= 80 — third party (estirner), lower bound only; does not touch the a(8) <= 87 upper-bound novelty.
No third-party upper-bound claim for a(8) anywhere in the repo.

## 4. PR #1497 review activity
gh api issues/1497/comments returned zero comments since it opened (2026-12-14). Nothing changes the novelty picture.

## Conclusion
Best published/known upper bound for a(8) remains 89 (Loo recursion + Blair a(7)=44). a(8) <= 88 exists only as our own open PR #1497. No source anywhere claims a(8) <= 87 or the non-existence of an 88-family. The claim is genuinely novel.

pass: true
