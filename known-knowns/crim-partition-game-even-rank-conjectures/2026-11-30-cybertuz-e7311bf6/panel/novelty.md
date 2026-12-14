# NOVELTY check — target `crim-partition-game-even-rank-conjectures` (CRIM conjecture-verification frontier)

context: subagent

**Claim under review** (partial win p1, as proposed in draft PR #1095): exhaustive verification of
Conjectures 9, 7, 8 (Conjecture 1 as baseline) of arXiv:2606.16828v1 over all 61,537,395 partitions
of 0 <= n <= 75, by two independent bottom-up DP solvers that reproduce the n <= 65 baseline and
agree on P-counts and Dyson-rank distributions for every n <= 75 — extending the recorded frontier
n <= 65 (bank p1; negative run of 2026-11-16 recorded in draft PR #1095) and the paper's own
n <= 50 for Conjecture 9.

**Protocol execution.** One honest fetch per resource with User-Agent `V3R1T4S-agent-run`, no
retries after a block; verdict based only on the claim package (all subfolders of claim/ read,
including the-record-we-beat/) plus the live fetches receipted below. No other workspace folder
was opened. Check performed 2026-11-30 (UTC). Literature window: 2024-11-30 .. 2026-11-30
(last 24 months). All file references below are relative to claim/.

## Fetch receipts (URL, UTC, HTTP status)

| # | resource | URL | UTC start -> end | HTTP | bytes | outcome |
|---|---|---|---|---|---|---|
| 1 | bank targets.json | https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json | 2026-11-30T22:14:00Z -> 22:14:01Z | 200 | 6,427,050 | entry extracted (below) |
| 2 | open PRs, page 1 | https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=open&per_page=100 | 2026-11-30T22:14:01Z -> 22:14:02Z | 200 | 2,036,646 | 100 PRs, numbers #1176..#1305 |
| 3 | PR #1095 live | https://api.github.com/repos/elder-plinius/V3R1T4S/pulls/1095 | 2026-11-30T22:14:02Z -> 22:14:03Z | 200 | 21,404 | sha256 8ec0f21362c1…7797dbeac — byte-identical to the-record-we-beat/pr1095_snapshot.json |
| 4 | in-repo issues+PRs search `crim` | https://api.github.com/search/issues?q=crim+repo:elder-plinius/V3R1T4S&per_page=100 | 2026-11-30T22:14:03Z -> 22:14:04Z | 200 | 11,138 | total_count 2, incomplete_results=false |
| 5 | arXiv phrase (attempt, http) | http://export.arxiv.org/api/query?search_query=all:%22Column-Row+Impartial%22&max_results=50 | 2026-11-30T22:15:17Z | 301 | 0 | redirect notice, empty body; completed once as row 11 |
| 6 | arXiv variant phrase (attempt, http) | http://export.arxiv.org/api/query?search_query=all:%22CRIM+partition+game%22&max_results=50 | 2026-11-30T22:15:17Z | 301 | 0 | completed as row 12 |
| 7 | arXiv id/versions (attempt, http) | http://export.arxiv.org/api/query?id_list=2606.16828&max_results=1 | 2026-11-30T22:15:17Z -> 18Z | 301 | 0 | completed as row 13 |
| 8 | arXiv author triple (attempt, http) | http://export.arxiv.org/api/query?search_query=au:Basic+AND+au:Gottlieb+AND+au:Konvalinka&max_results=50 | 2026-11-30T22:15:17Z -> 18Z | 301 | 0 | completed as row 14 |
| 9 | arXiv author scan (attempt, http) | http://export.arxiv.org/api/query?search_query=au:Konvalinka&sortBy=submittedDate&sortOrder=descending&max_results=75 | 2026-11-30T22:15:18Z | 301 | 0 | completed as row 15 |
| 10 | GitHub global search `"CRIM partition"` | https://api.github.com/search/issues?q=%22CRIM+partition%22&per_page=100 | 2026-11-30T22:15:18Z -> 19Z | 200 | 137,123 | total_count 15, incomplete_results=false |
| 11 | arXiv phrase (completion) | https://export.arxiv.org/api/query?search_query=all:%22Column-Row+Impartial%22&max_results=50 | 2026-11-30T22:15:47Z -> 48Z | 200 | 2,560 | 1 result |
| 12 | arXiv variant phrase (completion) | https://export.arxiv.org/api/query?search_query=all:%22CRIM+partition+game%22&max_results=50 | 2026-11-30T22:15:48Z | 200 | 728 | 0 results |
| 13 | arXiv id/versions (completion) | https://export.arxiv.org/api/query?id_list=2606.16828&max_results=1 | 2026-11-30T22:15:48Z -> 49Z | 200 | 2,521 | 1 entry, v1 only |
| 14 | arXiv author triple (completion) | https://export.arxiv.org/api/query?search_query=au:Basic+AND+au:Gottlieb+AND+au:Konvalinka&max_results=50 | 2026-11-30T22:15:49Z | 200 | 760 | 0 results |
| 15 | arXiv author scan (completion) | https://export.arxiv.org/api/query?search_query=au:Konvalinka&sortBy=submittedDate&sortOrder=descending&max_results=75 | 2026-11-30T22:15:49Z -> 50Z | 200 | 56,005 | 37 papers, 2006-07-28 .. 2026-10-05 |
| 16 | GitHub code search | https://api.github.com/search/code?q=%22CRIM+partition%22&per_page=100 | 2026-11-30T22:17:29Z -> 30Z | 401 | 120 | body: "Requires authentication" — blocked; supplementary venue; recorded, no retry |

Note on rows 5–9 / 11–15: the protocol prescribed the `http://` arXiv URLs; arXiv answers 301
(moved to https) with an empty body. I treated the redirect as part of the same single logical
fetch (it is HTTP's own forwarding instruction) and completed each query once by following it.
Both steps are receipted above; no resource was fetched twice for content, and no block occurred
(rows 5–9 are not error responses). The only blocked fetch is row 16, a supplementary literature
venue; the primary status source (rows 1–4) all returned HTTP 200, so this is **not** a
"PENDING STATUS CHECK" situation.

## 1. Primary status source — bank and open PRs

**Bank (live, HTTP 200, fetched 2026-11-30T22:14:00Z).** The entry `crim-partition-game-even-rank-conjectures`
is present and is field-for-field identical to the-record-we-beat/bank_entry.json
(partial_wins equal, success_criterion equal, status_checked equal = 2026-11-06; disclosure "open").
Its p1, verbatim:

> "Exhaustive verification of Conjecture 1 (every P-position has even Dyson rank) and Conjecture 9
> (characterization of parity self-conjugate N-positions) extended from n <= 50 to all partitions of
> size n <= 65, by two independent bottom-up dynamic programming solvers that reproduce all n <= 50
> results and agree on the exact count of P-positions and Dyson-rank distributions for every n <= 65."

p2 is a different cell (Question 1, 4-part P-positions, lambda_1 <= 150). **No bank text claims
verification beyond n <= 65 for any of C1/7/8/9, and no bank text claims a proof of C7/C8/C9**
(branch A of the success criterion remains an open criterion, not a result).

**Open PRs (live, HTTP 200, fetched 2026-11-30T22:14:01–03Z).** Page 1 of /pulls?state=open
(100 newest, #1176..#1305) contains zero CRIM mentions in any title or body. The repo-wide
issues+PRs search for `crim` (all states, complete, incomplete_results=false) returns exactly two
hits: #1095 (open) and #854 (closed, 2026-10-30 — the PR that added the bank target). PR #1095
live is byte-identical to the-record-we-beat/pr1095_snapshot.json: still open, still draft,
updated 2026-11-19. It *proposes* p1 at n <= 75 ("advances `p1` to `n <= 75` (`61,537,395`
partitions for `0 <= n <= 75`)") — a target wording for future runs, **not** a performed
verification; its recorded computational content is the negative run of 2026-11-16 at n <= 65
(two C++20 solvers; 14,320,697 partitions; 4,035,765 P-positions; 0 counterexamples to C1/7/8/9)
plus prior-art records (Zeng 2026-08-29 and Schreib 2026-09-05 paper proofs of C1; Mehat Lean
width <= 6; Question 1 settled by trureturing commit f88c5c7). Nothing in any PR verifies any
partition of 66..75.

**Conclusion 1:** no open PR and no bank text claims CRIM conjecture verification beyond n <= 65,
and none claims a proof of C7/C8/C9. Status-source fetches were NOT blocked.

## 2. Literature, last 24 months (2024-11-30 .. 2026-11-30)

**arXiv (rows 11–15).**
- `all:"Column-Row Impartial"` → exactly **one** paper: "CRIM: A Natural Game on Integer
  Partitions", Ina Bašić, Eric Gottlieb, Matjaž **Krnc**, arXiv:2606.16828**v1** (2026-06-15).
- `id_list=2606.16828` → latest version is **v1** (entry id .../abs/2606.16828v1; updated =
  published = 2026-06-15). **No v2 exists** — no extended verification could hide in a revision.
- `all:"CRIM partition game"` → 0 results. `au:Basic AND au:Gottlieb AND au:Konvalinka` →
  0 results. (Observation, not a novelty item: arXiv lists the third author as Krnc, not
  Konvalinka; RULES_AND_SOURCES.md misnames the third author. Cosmetic.)
- `au:Konvalinka`, complete author listing (37 papers, 2006-07-28 .. 2026-10-05): no CRIM or
  partition-game paper.
- The paper's own computed frontier: "We verified Conjecture 9 for partitions of n ≤ 50" (quoted
  in the-record-we-beat/RECORD.md from §5.1). No arXiv source goes beyond that for C9, and the
  paper publishes no computational verification range at all for C7/C8.

**GitHub (rows 4, 10, 16).**
- the-omega-institute/trureturing-requests #593–#597 (open, 2026-11-24, DOI
  10.5281/zenodo.24406584): Lean formalization requests for already-written **small-domain**
  proofs — C1-rank parity for boards with r ≤ 4 or w ≤ 4 (#593), losing hook stacks with at most
  four rows or columns, explicitly "the restricted case of the original authors' Conjecture 8"
  (#597), one/two-part padding losing criteria (#595, #596), small-CRIM edge move (#594). Bodies
  confirm each "has a written proof" in a **restricted domain only**. None is exhaustive over any
  size range approaching 66..75; none proves C7/C8/C9 in general.
- the-omega-institute/trureturing #34411 (open, 2026-11-26): preregistration for **Conjecture 5**
  (padded staircases) — Conjectures 2–6 are outside this target's scope.
- trureturing #23809 / #26523 (closed): Question 1 four-part classification (46,376 positions,
  width ≤ 30) — the p2 cell, already recorded in PR #1095; different cell from the claimed
  frontier. #6828 / #8628 (closed): printed-Conjecture-2 refutations — known, out of scope.
- #23809's body also notes MathDB lists **0 posted solutions** for Conjecture 7 and Conjecture 8
  (mathdb.com/p/375374, /p/375375 — read secondhand from the hit body, not fetched directly).
- Remaining hits irrelevant (crim-ca climate org; salesforce/storm-dynamic-spout).

**Conclusion 2:** no source in the 24-month window verifies any of C7/C8/C9 beyond n = 65 (nor
beyond the paper's n = 50 for C9), and none proves them. Known theory content is width-bounded
(≤ 4 rows/columns per trureturing-requests; ≤ 6 per Mehat) — a different, much smaller cell.

## 3. Tie check vs the record we beat

- the-record-we-beat/TROPHY_CASE_snapshot.md: 53 rows across 7 families (degree-diameter,
  constant-weight codes, matrix multiplication, Lehmer, VNN-COMP 2026, RobustBench, Bouchaudy
  cipher commitments). There is **no CRIM row and no graphs-games-automata family row at any
  value** — the conjecture-verification-frontier cell is not claimed in this repository's trophy
  case, equal or better, anywhere.
- the-record-we-beat/RECORD.md and bank_entry.json: the recorded frontier for this cell is
  n <= 65 (bank p1; paper n <= 50 for C9). The claim's n <= 75 (47,216,698 partitions beyond the
  old frontier) is **strictly beyond** the recorded value; this is not a tie.

## 4. Verdict

- Bank main: frontier n <= 65 < claimed 75. Open PRs: #1095 proposes the rung but verifies
  nothing; no other PR mentions CRIM. Literature: one paper, v1 only, C9 computed to n <= 50,
  no v2, no follow-up paper; width-bounded formalizations only. Nothing known covers 66..75 for
  C7/C8/C9 and nothing known proves them (MathDB: 0 posted solutions for C7/C8; bank branch A
  still open).
- The package correctly treats C1 as confirmation of prior theory (proved on paper by Zeng
  2026-08-29 and Schreib 2026-09-05); the new content — exhaustive C7/C8/C9 verification over
  66..75 with two independent solvers agreeing, plus exact n <= 65 baseline reproduction —
  strictly beats every record found. No tie found anywhere. A tie would not have been a record;
  none exists.
- Residual limitations (do not overturn the verdict): arXiv API searches metadata
  (title/abstract/authors/comments), not full text; GitHub code search is auth-gated (401
  receipted, no retry — supplementary venue only; the block-fail rule of the protocol applies to
  the primary status source, which all returned HTTP 200); open-PR completeness beyond page 1
  (#1176..#1305) rests on the complete repo-wide `crim` search (2 hits); MathDB was read
  secondhand from a search-hit body.

pass: true
