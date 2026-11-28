# CRITERION verdict: constant-weight-codes, cell A(24,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T19:18:56Z

## 1. Bank entry, compared by program

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-11-28T19:16:24Z, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- One entry with id constant-weight-codes. A Python script in my scratch folder compared its fields with the lines quoted in the brief, as exact string equality:
  - `success_criterion equal: True 582 582`
  - `verification_method equal: True 413 413`

## 2. My own all-pairs check

I wrote this check from the verification method before I opened verify-it-yourself/. It reads the words as Python ints, asserts length 24 and a 0/1 alphabet, asserts popcount == 5 for every word, asserts all words are distinct, and computes popcount(x ^ y) for every pair. Output:

```
sha256 21c82892ec44b16e2372cdd8536fd13247ca58b41b04dacc187b916747d91854
M 1926 min_distance 4 violations 0 pairs 1853775
```

The sha256 matches the brief and INDEX.csv. My distance distribution, [(4, 82761), (6, 415257), (8, 849126), (10, 506631)], matches the one printed in RUN_IT_YOURSELF.md. After my own check I ran the claimant's verify-it-yourself/run_checks.sh from the package folder, with bytecode writing off so nothing was written into the package. The exact check passed, all three planted bugs were rejected, and the last line was `PASS`.

## 3. The table cell, its mirror and the upper bound

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-11-28T19:16:46Z, HTTP 200, 130606 bytes, sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189. This is the same sha256 as the page recorded in the-record-we-beat/RECORD.md, so the cell has not changed since the claimant's fetch.
- Section "Bounds on A(n,4,w)", row 24, w = 5: `<td><a href="cwc/d4/a24.4.5.1923H">1923</a><sup>Di</sup></td>`. The lower bound is 1923 and has no optimality dot. The label Di reads "Kerem Dilker, email 2026-11-26 with 31 new bounds."
- Mirror cell: row 24 lists columns w = 3 to 12 only (w <= n/2), so A(24,4,19) has no separate entry and equals A(24,4,5) by complement. The mirror was considered and gives the same bound, 1923.
- The section header says "For now, lower bounds only." My own recursive Johnson bound (both parts, script in my scratch folder) prints `Johnson upper bound A(24,4,5) <= 2011  mirror A(24,4,19) <= 2011`. The weaker packing bound C(24,4)/C(5,4) gives 2125.
- Result: 1923 < 1926 <= 2011, and d = 4 is even. The improvement is strict, by 3 words, and the code does not exceed the upper bound.
- arXiv check:
  - arXiv:2608.13906 (Echols; abs page and HTML both HTTP 200, v1 only): Table 1 parses to 124 rows, all with d in {6, 8, 10, 12, 14}. It has no d = 4 row and no value for this cell.
  - arXiv:2607.19550 (Lysenstoeen; v1 only): covers d = 6 cells and has no A(24,4,5) or A(24,4,19).
  - Newer papers: an arXiv API listing sorted by date ("constant weight codes", HTTP 200 at 2026-11-28T19:18:05Z) turned up two relevant ones. arXiv:2611.24958 has thirteen cells and no n = 24, d = 4 row. arXiv:2610.24025 has d = 6 and d = 8 cells only. Neither gives a value for this cell.

## 4. The package text

- Scope sentence (first paragraph under "## What"): every number checks out against the object and the live page: 1926 words, length 24, weight 5, minimum distance 4, the complement cell, lower bound 1923, upper bound 2011, and the fetch time with its matching sha256. It claims only A(24,4,5) >= 1926 and the mirror cell, nothing more.
- Other statements I checked:
  - The start code at https://aeb.win.tue.nl/codes/cwc/d4/a24.4.5.1923H returned HTTP 200 with sha256 2364a84bcbdbe9578a01db791b78ae983b2498905a9cd3f4c56fcea67b4c6462, Content-Length 13470 and Last-Modified Thu, 26 Nov 2026 20:15:24 GMT, all as recorded. It holds 1923 distinct weight-5 words with minimum distance 4.
  - The object shares exactly 1783 words with the start code, as stated.
  - The CPU times in how-we-built-it/logs/original-runs.tsv add up to 1736.0 s, as stated.
  - The Di label text is quoted correctly.
  - arXiv:2603.00174 is by Rosin, Christopher D.
  - https://github.com/Constructive-Codes/CWBC returned HTTP 200 and shows an MIT licence, matching how-we-built-it/LICENSE-CWBC.
- Credits are complete: Kerem Dilker for the start code, A. E. Brouwer for the table and the hosting, Rosin for the tabu search, Echols for the seeded variant, and Lysenstøen as a comparison source.
- "## Not claimed" rules out optimality, other cells, a new method, maximality and table inclusion.
- A case-insensitive grep over all .md, .csv, .txt and .tsv files for solved, first ever, breakthrough, world record, record-breaking, unprecedented and novel finds one hit: "the novelty review in panel/" in HOW_WE_FOUND_IT.md. That word refers to a review step, not a claim about the result.

## Problems found

None material. Minor: HOW_WE_FOUND_IT.md refers to a "panel/" folder that is not in the package as reviewed. This does not affect the claim.

## Reasoning

The bank text is unchanged, character for character. The object is a valid (24,4,5) constant-weight code of 1926 words under my independent all-pairs check. 1926 is strictly greater than the live table's lower bound of 1923 for the cell and its mirror, and no greater than the Johnson bound of 2011. Neither the two named arXiv papers nor the newer ones I found give any value for this cell. The package states no more than this.

pass: true
