# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:35:43Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-11-28T18:33:18Z, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry with id `constant-weight-codes`. Program comparison (Python `==` on the strings) against the texts quoted in my brief:
  - `success_criterion identical True 582 582`
  - `verification_method identical True 413 413`

## 2. My own all-pairs check

I wrote my scratch-folder checker from the verification method alone, before opening verify-it-yourself/. It parses each 0/1 row as a Python int, asserts length 26, popcount 11 and distinctness, then computes `(x ^ y).bit_count()` for all pairs. Output:

```
sha256 c6d7e53c2bff689bc6ff644557b786d1c0d059da0c19cd435924f3a71e5457cf
header_lines 1 rows 12335
M 12335 n 26 w 11 distinct True min_distance 6 ok True
```

A second pass of my own produced `pairs 76069945` and the distribution `6:941937 8:4347942 10:13892453 12:22989905 14:20586139 16:10378002 18:2602182 20:318855 22:12530`. This matches the number of pairs given in README.md and the distribution given in RUN_IT_YOURSELF.md exactly. After that I read verify-it-yourself/check_cw.py. It does the same int/popcount check and does not change my result.

## 3. Table cell, mirror, bounds

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-11-28T18:33:19Z, HTTP 200, sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189. That is the same sha256 that the-record-we-beat/RECORD.md gives for the claimant's fetch at 17:43:24Z, so the page has not changed since the claim was made.
- In the section "Bounds on A(n,6,w)" the column headers are w = 4..13. In row 26, column w = 11:
  `<td><a href="cwc/d6/a26.6.11.12225H">12225</a><sup>Cha</sup>-42017<sup>Mo</sup></td>`
- Lower bound 12225, upper bound 42017. M = 12335 > 12225 (margin 110) and 12335 <= 42017. d = 6 is even.
- Mirror: the table lists only w <= n/2 = 13, so A(26,6,15) has no cell of its own and is the same as this cell. README.md states the complement cell. Complementing every word preserves pairwise distances, so the A(26,6,15) statement holds.
- Johnson bound as an extra sanity check (my recursion, A(m,6,2) = floor(m/2)): 454480. That is above M, and the tighter tabulated bound 42017 is also above M.
- Other sources named in the criterion:
  - arXiv:2608.13906 (Echols), Table 1 and Table 2: no row for (26,6,11).
  - arXiv:2607.19550 (Lysenstoen): its subject is A(23,6,10) and A(24,6,10), with no value for (26,6,11).
  - Newer arXiv papers: I ran the arXiv API search `abs:"constant weight"`, newest first, 40 results (HTTP 200 at 2026-11-28T18:34:18Z, after one 301 on the http URL). It returned 2611.24958 (13 codes, table read in full, no (26,6,11)), 2610.24025 (abstract lists its eight cells, all with n = 27..29) and 2611.00173 (an upper bound for A(19,6,8)). None has a value for this cell at or above 12335.

## 4. Package statements

- Scope sentence (first paragraph under "## What"): every part checks out against the object or the live page. It claims 12335 distinct words, length 26, weight 11, minimum distance 6, the complement cell, above 12225 and not above 42017, as recorded from the table fetch. It claims nothing more.
- Construction facts I could check:
  - Start code https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8733H, fetched once: HTTP 200, sha256 4aff8c8ef9841f73faef082760a36f3949cb9eda5291461d525eccce506a6e37, Last-Modified Tue, 10 Nov 2026 12:58:39 GMT, Content-Length 69873. All four match RECORD.md.
  - The start code has 8733 distinct words, all of weight 11, with minimum distance 6.
  - With a 0 appended as the last character, 8655 start words appear in the object. This matches README's "shares 8655 of its 12335 words".
  - how-we-built-it/chain.tsv has 110 steps. how-we-built-it/logs/original-runs.tsv has 110 FOUND rows summing to 1285.8 CPU s, which matches "1286 CPU seconds" and HOW_WE_FOUND_IT.md. I did not rerun the rebuild; that is not part of this role.
- Credits:
  - The table entry's author, Jiang Chang (label Cha), is credited. The emails of 2026-11-05 and 2026-11-10 and arXiv:2611.00173 match the page's reference list.
  - The upper bound's authors (Mo: Mounits, Etzion, Litsyn) are credited.
  - The start code's author is credited (Chang, per the table).
  - The method's authors are credited: Rosin, arXiv:2603.00174 with the CWBC repository, and Echols, arXiv:2608.13906.
  - Brouwer is credited for the table.
- "## Not claimed" excludes optimality, maximality, a new method and any symmetry group. README.md, RUN_IT_YOURSELF.md, HOW_WE_FOUND_IT.md and RECORD.md contain no "solved", "first ever", "breakthrough" or "world record" (grep exit 1).

## Problems found

None material. Three editorial points, none of which changes what is claimed:
- HOW_WE_FOUND_IT.md says "the novelty review in panel/ reports its own check". No panel/ folder exists in the package as reviewed.
- HOW_WE_FOUND_IT.md contains a stray sentence, "(Penalty 2 means one pair at distance 4.)", that refers to nothing nearby.
- The folder name the-record-we-beat uses the word "record" for the table entry. It does not say "world record".

## Reasoning

The object meets every clause of the success criterion. It is an explicit list of 12335 distinct length-26 weight-11 vectors, with every pairwise distance at least 6 (d even) by my own all-pairs check. 12335 is strictly greater than the live table's lower bound 12225 for this cell. The mirror cell is the same cell. No value is listed for this cell in Echols, Lysenstoen or any newer arXiv paper I found. M is below the tabulated upper bound 42017. The package's statements match the object and the live pages, and the scope sentence claims no more than this.

pass: true
