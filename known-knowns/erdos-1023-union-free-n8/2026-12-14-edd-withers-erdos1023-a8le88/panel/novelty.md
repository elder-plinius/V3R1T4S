*Internal skeptic report; relative paths refer to our run folder, not this package.*

context: independent-skeptic3-glm-5.3-nous-2026-12-14

# S3 VERDICT — Brutal Prior-Art & Novelty Audit
## Claim: erdos-1023-union-free-n8-p2-a8-le-88 (no union-free family of 89 subsets of {1..8}; a(8) <= 88)
Auditor: Skeptic 3. Date: 2026-12-14.

## 1. OEIS A347025 (live, fetched 2026-12-14)
- Entry lists a(0..7) = 0, 1, 2, 4, 7, 13, 24, 44. No value or upper bound for a(8) anywhere in the entry.
- COMMENTS: only a(6) <= 27 discussion (Branicky), a(7) >= 44 / a(8) >= 79 lower bounds (Schoenfield), a(7) <= 45 (Wang), a(7) = 44 (Blair, Jun 2026). Nothing on a(8) upper bounds.
- FORMULA: Loo's recursion a(n) <= min_h a(h) + 2^h*a(n-h). Recomputed with the newest confirmed term a(7)=44: h=1 gives a(1) + 2*a(7) = 1 + 2*44 = 89; h=2 gives 2 + 4*24 = 98; all larger h worse. Even post-Blair, the recursion's best is exactly 89 — no published datum derives 88. Best cited upper bound remains Loo's a(8) <= 89. KILL FAILED.
- History page requires login (404 on keyless fetch); live entry and its dated EXTENSIONS block show no reverted a(8) upper-bound claim. Residual risk assessed minimal.

## 2. erdosproblems.com/1023, arXiv, web
- erdosproblems.com/1023: Proof expositions (0), Proof claims (0). All 5 forum comments (read in full via browser) concern the asymptotic F(n) ~ c*2^n/sqrt(n) question (Hunter/Cambie/Bloom, Alexeev's Lean formalization of Kleitman) — none touch finite a(8).
- arXiv:1511.00170 (Loo): single version v1 (31 Oct 2015), never revised. No successor or citing paper found claiming a(8) <= 88 or non-existence of an 89-family. Targeted web searches ("union-free families" 2026 improvement, A347025 a(8) 88/89, "Sperner union-free 89") returned nothing but noise.
- Blair's verified-combinatorics repo (solved a(7)=44 via CP-SAT, Jun 2026) — the likeliest competitor: union-free-A347025 dir holds construction witnesses only (a(8)>=60, a(9)>=107, a(10)>=175, explicitly labelled "loose lower bounds... floor, not a record" in DISCOVERIES.md). No upper-bound work beyond n=7. KILL FAILED.

## 3. elder-plinius/V3R1T4S PRs
gh pr list --state all --search '1023 OR A347025 OR union-free' returns: PR #1436 (a(10) >= 284, open, ours), PR #1047 (a(8) >= 80, open, estirner) — both lower bounds. No PR, open/closed/merged, claims a(8) <= 88 or 89-family non-existence. No collision.
## Verdict
All four kill vectors exhausted. Best published upper bound for a(8) remains Loo's 89 (arXiv:1511.00170 v1, 2015), unchanged even after Blair's a(7)=44 and not derivable as 88 from any published term. No preprint, OEIS record, forum claim, or repo PR anticipates a(8) <= 88 or the non-existence of an 89-family. The claim is genuinely novel on the prior-art axis.

Caveat for the panel record: this verdict covers novelty/prior art only, not the correctness of the SAT certificate (Skeptic 1/2 territory).

pass: true