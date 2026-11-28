# CRITERION verdict: constant-weight-codes, cell A(27,10,13)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:23:22Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-11-28T18:20:49Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- A script in my scratch folder pulled the entry with id constant-weight-codes and compared its fields with the text quoted in the brief, as strings:
  - `success_criterion identical 582 582`
  - `verification_method identical 413 413`
- The quoted criterion and method are exactly the bank's text.

## 2. Own all-pairs check (written from the verification method before I read verify-it-yourself/)

- `shasum -a 256 object/A-27-10-13-427words.txt` gives 6492fbb3242dbde3cb745c160115fda73ba015e0e75a01500e44fa68838f27f0. This matches the claim.
- My script skips the one `#` header line, then checks the rest. Each row is 27 characters over {0,1}. The rows are parsed as Python ints. The script asserts popcount == 13 for every word, then asserts that all words are distinct. It then computes popcount(x ^ y) for every pair.
- Output: `M 427 pairs 90951 min distance 10 ok`.
- After that I ran the claimant's checker (`sh verify-it-yourself/run_checks.sh`, temp files sent to my scratch folder). It also printed M 427, 90951 pairs, minimum distance 10, and its three planted bugs were each rejected. Last line: PASS.

## 3. Table cell, mirror, bounds

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-11-28T18:20:51Z: HTTP 200, Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT, sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189. That is the same sha256 as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.
- Section "Bounds on A(n,10,w)". The columns are w = 6..16. In row 27, the 8th cell (w = 13) is:
  `<td><a href="cwc/d10/a27.10.13.425H">425</a><sup>E</sup>-1406<sup>KT</sup></td>`
- The lower bound is 425 (label E: William Echols, arXiv:2608.13906). The upper bound is 1406 (label KT: Hyun Kwang Kim & Phan Thanh Toan, arXiv:1212.3467v1).
- Mirror cell: the table only lists w <= n/2, so A(27,10,14) = A(27,10,13) is the same cell and has no separate entry. The package says this (README "What", RECORD.md).
- d = 10 is even. 427 > 425 strictly, and 427 <= 1406. For d = 10 the table prints an upper bound. As an extra check I computed a recursive Johnson-type bound, which gives A(27,10,13) <= 5119. That bound is weaker than 1406 and is consistent with it.
- Other arXiv papers named in the criterion (each page fetched once, HTTP 200):
  - arXiv:2608.13906 (Echols, submitted 14 Aug 2026). The HTML table row reads `27 10 13 420 425 +5`, so its value for this cell is 425, and 427 > 425.
  - arXiv:2607.19550 (Lysenstøen, 21 Jul 2026). It names only d = 6 cells and has no value for A(27,10,13).
- Newer papers: I ran one arXiv API query for "constant weight codes", sorted by submission date (HTTP 200 on https; the first http request returned 301). It listed these papers from after 2608.13906 that are about binary constant-weight bounds:
  - 2611.24958 (Thirteen Improved Binary Constant-Weight Codes...)
  - 2610.24025 (prescribed-automorphism search)
  - 2611.03682 (kissing numbers 32-39)

  I fetched each HTML once. None mentions (27,10,13), (27,10,14) or 1406. The cells they name are d = 4, 6 and 8 only.
- My API search is one keyword query, so it may not cover every newer paper.

## 4. Package text

- Scope sentence (README "What", first paragraph). It says: 427 distinct words, length 27, weight 13, minimum distance 10, the complement gives A(27,10,14) >= 427, the size exceeds 425 and does not exceed 1406, and the source is the table fetched at 2026-11-28T17:43:24Z. Every part was checked above and is true. It claims nothing beyond the object and the cell.
- Construction facts I checked against the hosted start code (one fetch; HTTP 200, sha256 7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7, the same as RECORD.md):
  - 817 words, length 28, weight 14, minimum distance 10.
  - Shortening at position 6 (counted from 0 at the left) and keeping the words with a 1 there gives 412 words. This is also the largest column count.
  - The object shares 357 words with that shortened code. This matches the README.
- Run figures:
  - chain.tsv and logs/original-runs.tsv show 2 runs (426 words with seed 5007, then 427 with seed 1001).
  - The CPU times are 277.0 + 0.5 = 277.5 s. HOW_WE_FOUND_IT.md says 277.5 and the README rounds this to "278". Consistent.
  - 412 + 14 = 426 matches step 1.
  - Both seeds are odd, and both runs used tenure 5-15 with a restart after 10^6 iterations. This matches the seed rule in HOW_WE_FOUND_IT.md.
  - I did not rerun rebuild.sh; that is outside this role.
- Credits:
  - A. E. Brouwer (the table).
  - Antoine Olivier (the start code; the table's Ol entry reads "emails 2026-10-10/19/22", as quoted).
  - William Echols (the cell's lower bound and the seeded method).
  - Christopher D. Rosin, arXiv:2603.00174 (the tabu search; the arXiv author and title match).
  - Kim and Toan (the upper bound).
  - Lysenstøen (compared against).

  The start code's author, the table entry's author and the method's authors are all credited.
- "Not claimed" excludes optimality, other cells, a new method, maximality, and inclusion in the table. HOW_WE_FOUND_IT.md is labelled "contributor text, unverified".
- A grep over the package's .md, .csv and .txt files for solved / first ever / breakthrough / world record / record-breaking / unprecedented found nothing. The folder name "the-record-we-beat" refers to the table entry, not a world record.

## Problems found

None material. Minor notes:
- The README credit "(with 126 new codes)" quotes the table's E entry correctly. The Echols abstract says "124 new constructions", which is the figure the bank criterion uses. The package does not misstate either number.
- HOW_WE_FOUND_IT.md refers to a "panel/" review that is not in the package. This is not a claim of fact about the object.

## Reasoning

The object is an explicit list of 427 distinct weight-13 words of length 27 with all pairwise distances >= 10, and d is even. 427 is strictly greater than the live table's lower bound 425 for the cell. The cell is the same as its mirror A(27,10,14). 427 is not above the table's upper bound 1406, and it is greater than Echols's 425. Lysenstøen and the newer arXiv papers I found give no value for this cell. Every package statement I could check against the object or the live pages is true, the scope sentence claims no more than this, and the required credits are present.

pass: true
