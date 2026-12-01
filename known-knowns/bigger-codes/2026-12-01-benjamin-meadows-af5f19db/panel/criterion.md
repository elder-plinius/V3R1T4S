# CRITERION verdict: constant-weight-codes, cell A(26,12,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:38:33Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once with curl at 2026-12-01T03:35:44Z: HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- A script in my scratch folder walked the JSON for `id == "constant-weight-codes"`: 1 entry found. String equality against the brief's quoted text:
  - `success_criterion identical: True`
  - `verification_method identical: True`

## 2. Own all-pairs check (written from the verification method before I read verify-it-yourself/)

Script in my scratch folder: reads the 26-character rows (skipping the one `#` description line), stores each as a Python int, asserts popcount == 11 for each, asserts all distinct, computes popcount(x ^ y) for all pairs.

```
sha256 af5f19dbddadfe6d030a47e7d43f4f9a1551e58a3233c44f7d54b60dfea3ce6e
comment lines 1 data rows 42
n 26 w 11 M 42 distinct 42 pairs 861 min distance 12 ok True
Counter({12: 657, 16: 159, 14: 25, 20: 19, 18: 1})
```

The sha256 matches the brief. M = 42, every word has weight 11, all 42 are distinct, and the minimum distance is 12 (d = 12, even). Only after this did I read verify-it-yourself/. Its expected output in RUN_IT_YOURSELF.md gives the same distance distribution (12:657 14:25 16:159 18:1 20:19).

## 3. Table cell, mirror and upper bound

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-01T03:35:46Z: HTTP 200, 130741 bytes, sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef. That is the same sha256 RECORD.md gives for the claimant's fetch at 03:19:18Z, so the page had not changed in between.
- Section "Bounds on A(n,12,w)" has the header `n\w, 7, 8, ..., 16`. Row 26 reads `5 | 13 | 26 | 33-37 | 41-66 | 54-83 | 58-91`, so the w = 11 cell is:
  `<td><span class="nw"><a href="cwc/d12/i26.11">41</a><sup>g</sup></span>-66<sup>S</sup></td>`
  That is lower bound 41 and upper bound 66 (label S, Schrijver 2005, as stated in the page's Sources section).
- Mirror cell: the table prints w only up to n/2 (row 26 stops at w = 13), so A(26,12,15) is the same entry as A(26,12,11) by complement. The complement of the object gives 42 words of weight 15 with the same distances, and the README states this.
- 42 > 41 (strict) and 42 ≤ 66. As an extra sanity bound I computed the Johnson bound myself: A(26,12,11) ≤ 390 (nested floors). The second Johnson-type bound does not apply here (w² − wn + δn = −9 < 0). The tabulated upper bound 66 is the binding one, and the object respects it.
- arXiv check (criterion clause on Echols, Lysenstoen and newer papers), done with `seek read`:
  - arXiv:2608.13906 (Echols): parsing its Table 1 gave 124 (n,d,w) triples and no n=26, d=12 entry.
  - arXiv:2607.19550 (Lysenstoen): the full text contains no A(26,·,·) cell.
  - arXiv search for "constant weight codes", newest first (92 results; the first 50 cover submissions back to 2603): the newer papers that improve lower bounds are 2611.24958 (Iskandar, 13 cells, all d = 4 or d = 6; I read its table), 2610.24025 (Dzoba, abstract: A(n,6,w) only) and 2611.03682 (Lin, weight 8, distance 8). None of them lists A(26,12,11).
  - Rosin arXiv:2603.00174: its tables have no n=26, d=12 row.
  - No arXiv value at or above 42 for this cell was found.

## 4. Package text

The scope sentence (first paragraph under "## What") claims 42 distinct words of length 26 and weight 11 with minimum distance 12, so also A(26,12,15) ≥ 42. It says this exceeds the lower bound 41 and does not exceed the upper bound 66 in the table fetched at 2026-12-01T03:19:18Z. Every part of that sentence matches my checks, and it claims nothing more.

Other statements I could check against the object or the live pages:
- The start code https://aeb.win.tue.nl/codes/cwc/d12/a27.12.12.82 (fetched once, HTTP 200, sha256 12c5fbf340262aa5d8dee0fb809fd4865071d061676e2d5d1e360c4385f422ff, the same as RECORD.md) has 82 words of length 27 and weight 12 with minimum distance 12. Shortening it at position 15 (0-based, keeping the words with a 1 there) gives 37 words of weight 11 with minimum distance 12. The object shares exactly 25 words with these 37, as stated.
- The 82 entry in the table is unmarked and not yellow. The page says "Unmarked lower bounds (for n ≤ 28) are taken from BSSS" (Brouwer, Shearer, Sloane, Smith 1990), so the README's attribution is correct.
- Label g ("code with specified group of automorphisms") and label S (Schrijver, IEEE Trans. Inform. Theory 51 (2005) 2859-2866) match the page's legend.
- I fetched cwc/d12/i26.11 once (HTTP 200, 392 bytes). It is an orbit description (generators plus base words) and names no author, which matches "no author named".
- Rosin's arXiv:2603.00174 (bit-swap tabu search), Echols' arXiv:2608.13906 (seeded variant) and Lysenstoen's arXiv:2607.19550 exist with the titles and authors the Credits imply.
- how-we-built-it/logs/original-runs.tsv records 13.8 CPU s for seed 5007. The README rounds this to "14 CPU seconds" and HOW_WE_FOUND_IT.md says 13.8.

Credits: the start code's authors (BSSS via the unmarked table entry, plus Brouwer as host), the table and its cell (Brouwer; the 41 entry has no named author), and the method's authors (Rosin; Echols for the seeded variant) are all credited.

Forbidden words: a grep of all .md, .csv and .txt files for solved / first ever / breakthrough / world record / record-breaking / groundbreaking / unprecedented / novel found only "The novelty review in panel/ ..." in HOW_WE_FOUND_IT.md. That phrase is not a claim word. "## Not claimed" disclaims optimality, maximality, any symmetry group and any new method, and says the code is not yet in Brouwer's table.

## Problems found

None material. Three minor observations:
- The 41 entry has a yellow background (span class "nw"). The page defines this as "For n ≤ 28, the lower bounds first given here are shown with a yellow background", so the 41 code was first published in Brouwer's table itself. "No author named" is literally true, and Brouwer is credited for the cell. Saying it was first given in the table would be more exact.
- verify-it-yourself/check_cw.py takes the bounds 41 and 66 as arguments and does not re-fetch the table. The claimant's re-fetch is recorded in RECORD.md, and my own re-fetch confirms the values, so this does not affect the criterion.
- HOW_WE_FOUND_IT.md refers to a "panel/" folder that is not in the package as reviewed. The file is marked as unverified contributor text.

## Reasoning

The bank's success criterion and verification method match the brief character for character. On this object:
- explicit list: M = 42 distinct words of length 26
- weight: exactly 11 each
- distance: all 861 pairs at distance ≥ 12 (d = 12, even)
- table: 42 is strictly greater than the live lower bound 41 for the (26,12,11) cell, which is also the mirror cell (26,12,15)
- arXiv: no value at or above 42 for this cell in Echols, Lysenstoen or any newer arXiv paper I found
- upper bound: 42 is within the tabulated upper bound 66

The package's scope sentence and its other checkable facts are true, the required credits are present, and nothing material is overstated.

pass: true
