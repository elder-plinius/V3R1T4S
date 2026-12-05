# The record we extend — snapshot record (no pages copied)

## Bank target (the table this claim extends)

- Target: `crim-partition-game-even-rank-conjectures` in `bank/targets.json`, branch `main` of
  elder-plinius/V3R1T4S, status_checked 2026-11-06 (STALE — see PR #1095).
- Recorded frontier before this run: exhaustive verification of Conjectures 1/9 to n ≤ 65
  (bank p1), itself superseeded within draft PR #1095 by a proposed p1 at n ≤ 75.
- Bank status text as of the run's scout fetch (2026-11-30T20:25Z, GitHub API, HTTP 200):
  "open"; p1 (verbatim in CLAIM.md) reads n ≤ 65.

## Draft PR #1095 (prior-art record)

- URL: https://github.com/elder-plinius/V3R1T4S/pull/1095 (fetched 2026-11-30T20:27Z via GitHub
  API, HTTP 200; files list sha256-recorded in the run's data/pr1095_files.json).
- Branch `bank/node-kayles-and-crim-corrections-2026-11-15`, head 328cdd78, updated 2026-11-19.
- Records: Conjecture 1 proved on paper — Zeng 2026-08-29 (Corollary 1.2), Schreib 2026-09-05
  (proof.md; its Lean wrapper uses 5 custom axioms, so bank criterion (A) stays open); Mehat
  (Zenodo 2026-08-23) Lean formalization for width ≤ 6; Question 1 (4-part P-positions) settled
  in Lean 4 by the-omega-institute/trureturing, commit f88c5c7 (2026-11-04); negative run
  2026-11-16: n ≤ 65 verified with two C++20 DP solvers — 14,320,697 partitions (0 ≤ n ≤ 65),
  4,035,765 P-positions (incl. []), 15,586 PSC (excl. []), 136 PSC in N, 7,709 melds of ≥ 2
  losing thick hooks, 2,074,930 stacks (μ ≠ []).
- Proposes the p1 this run claims (verbatim in CLAIM.md).

## Primary source (the paper)

- URL: https://arxiv.org/abs/2606.16828 (abs) and https://arxiv.org/html/2606.16828v1 (full text)
- Fetched: 2026-11-30T20:25Z, HTTP 200 both.
- sha256: abs 5248d3a11d9b53e38bbfbc650cbe14603bcb1f4e89708acb163528402a5b5690 (41,228 bytes);
  full HTML e3098d23dee5d98578d267555e525de617aa4583e61600ea65cb3d9aa1fd4e6f (592,179 bytes).
- Extracted anchor cells:
  - Conjecture 9 scope: "We verified Conjecture 9 for partitions of n ≤ 50" (§5.1).
  - Conjecture 1: "Every P-position is of even rank" (§1) — proved on paper by others (above).
  - Printed Grundy anchors (with Conjectures 2-5): G(R¹_{3,2}) = G(R³_{5,4}) = 3,
    G(R²_{4,3}) = 2; Conjecture 5's SG(PS_n) table gives G(PS₆) = 1 (n ≥ 6 even), G(PS₇) = 3
    ("otherwise").
- No v2 exists (arXiv abs page shows v1 only, submitted 15 Jun 2026); arXiv search
  "Column-Row Impartial Merge" (2026-11-30T20:26Z) returns only this paper.

## What this package adds

Exhaustive verification of Conjectures 1/7/8/9 over the 47,216,698 partitions of 66 ≤ n ≤ 75
(full range 0 ≤ n ≤ 75 recomputed: 61,537,395 partitions), by two independent solvers agreeing
on every statistic at every n. The n ≤ 65 prior results are reproduced exactly and serve as
calibration.

## Redaction note (package rules)

pr1095_snapshot.json carries ONLY the PR's metadata (number, title, state, draft, dates,
URL, author login, head/base refs and shas). The PR body — RainRat's own text, 5,501
characters at fetch time — is NOT copied (kit/SUBMIT.md: never the page itself); its sha256
at fetch time is recorded inside the snapshot so the exact text can be re-fetched and
verified. The full, unredacted fetch remains receipted in the run folder (data/pr_1095.json,
sha256 recorded in scout.md). TROPHY_CASE_snapshot.md is an excerpt (no CRIM hits in the
source file); its sha256 and byte size are recorded above.
