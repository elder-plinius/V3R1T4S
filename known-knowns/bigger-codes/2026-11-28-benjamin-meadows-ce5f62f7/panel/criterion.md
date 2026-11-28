# CRITERION verdict: constant-weight-codes, cell A(29,12,13)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:56:36Z

## 1. Bank entry

- `curl` of https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-11-28T18:54:24Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry with id `constant-weight-codes` was found. A script in my scratch folder pulled the two quoted lines out of the brief and compared them with the entry's fields using Python string equality:
  - `success_criterion identical: True 582 582`
  - `verification_method identical: True 413 413`
- The criterion quoted in the brief is the bank's criterion, character for character.

## 2. My own all-pairs check (written before I opened verify-it-yourself/; I did not need the claimant's checker)

My script follows the verification method. It reads every line that is not a comment as a 29-character 0/1 string, converts it to a Python int, and asserts three things: popcount == 13 for every word, all words distinct, and popcount(x ^ y) >= 12 for every pair. Output:

```
sha256 ce5f62f7a33f74946bb4689a439347a565f83c6c1e3e8babace6e2fb8d775091
M 154 pairs 11781 min_distance 12 all weights 13 distinct True
```

The sha256 matches the claimed hash. M = 154, the minimum distance is 12, and d = 12 is even.

## 3. Table cell and mirror

- `curl` of https://aeb.win.tue.nl/codes/Andw.html at 2026-11-28T18:54:26Z: HTTP 200, 130606 bytes, sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189. This is the same sha256 that the-record-we-beat/RECORD.md gives for the claimant's fetch, so the page has not changed since then.
- Section "Bounds on A(n,12,w)" has columns w = 7..16. Row n = 29 has eight cells (w = 7..14). The seventh cell, w = 13, reads `<td><a href="cwc/d12/a29.12.13.153">153</a><sup>E</sup>-441</td>`.
  - Lower bound 153, label E = "William Echols, arXiv:2608.13906 (with 126 new codes)".
  - Upper bound 441, with no label. Page line 68 reads: "For n > 28 unmarked upper bounds are from the Johnson bound."
- Mirror cell: A(29,12,16) = A(29,12,13) by complement. The table lists only w <= n/2, so w = 16 has no separate entry, and the w = 13 cell is the mirror cell.
- Upper bound: 154 <= 441. I recomputed the Johnson bound from the table's n = 28 upper bounds: 29*198//13 = 441 (from A(28,12,12) <= 198) and 29*244//16 = 442 (from A(28,12,13) <= 244). So 441 is the Johnson value. My looser recursive Johnson bound, carried down to the base case, gives 2487. 154 is below every one of these bounds.
- 154 > 153, so the improvement is strict.

## 4. arXiv papers named in the criterion, and newer ones

- arXiv:2608.13906 (Echols), PDF fetched with HTTP 200. Its table row is `29 12 13 146 153 +7`, so it lists 153 for this cell. 154 > 153.
- arXiv:2607.19550 (Lysenstoen), PDF fetched with HTTP 200. Every cell it names has d = 6 (A(18..28, 6, w)), so it gives no value for this cell.
- I ran one arXiv search for "constant weight codes", newest first (HTTP 200, 92 results). Two papers newer than 2608.13906 report constant-weight lower bounds:
  - arXiv:2610.24025: its cells are all d = 6 or d = 8.
  - arXiv:2611.24958 (Iskandar, 13 cells): its cells are all d = 4 or d = 6.
  - Neither PDF (both HTTP 200) names A(29,12,13) or any d = 12 cell. No newer arXiv paper found gives a value for this cell.

## 5. Package text against the object and the live pages

These facts in README.md, HOW_WE_FOUND_IT.md and RECORD.md are true where I checked them:

- 154 words, length 29, weight 13, minimum distance 12; 11781 pairs. All confirmed above.
- Bounds 153 and 441, the label E credited to Echols, and the Johnson note for n > 28: confirmed against the page.
- The page sha256 in RECORD.md matches my fetch.
- The start code at https://aeb.win.tue.nl/codes/cwc/d12/a29.12.13.153 (fetched once, HTTP 200) has sha256 696781ad27eb2dbc4d9c93aae10cffa2ebebec0478a209f784f16b0bd5092937, which matches RECORD.md. It is a valid 153-word code (weights 13, distinct, minimum distance 12).
- "the final code shares 130 of its 154 words with the start code": my script computed `shared words 130`.
- Echols lists 153 for this cell and Lysenstoen lists no value: both confirmed from the PDFs.
- arXiv:2603.00174 is "Automated Discovery of Improved Constant Weight Binary Codes" by Christopher D. Rosin (abs page, HTTP 200). how-we-built-it/LICENSE-CWBC is the MIT License, copyright Christopher Rosin.
- 1578 CPU seconds and seed 3002: how-we-built-it/logs/original-runs.tsv has `154 3002 3600 FOUND 0 1578.1 401082356`, and how-we-built-it/chain.tsv has the same seed and step count.
- The scope sentence (first paragraph under "## What") claims only this: 154 distinct words with the stated parameters, the complement cell A(29,12,16), and a size above the lower bound 153 and not above the upper bound 441 of the table fetched at the stated time. Each part is established. "Not claimed" disclaims optimality, a new method, maximality, a symmetry group and presence in the table.
- Credits name all three required parties: Brouwer (author of the table), Echols (author of the start code and of the seeded variant of the search), and Rosin (author of the bit-swap tabu search).
- A grep for solved / first ever / breakthrough / world record / record-breaking / unprecedented over the package's .md, .txt and .csv files found nothing (exit 1).

Not checked by me: the byte-for-byte rebuild (how-we-built-it/rebuild.sh), which takes about 1578 CPU seconds and belongs to another role.

## Problems found

None material. Three minor points:

- HOW_WE_FOUND_IT.md (labelled "contributor text, unverified") gives run counts such as "of 16 longer runs (3600 CPU s), 5 found a code". The run log in the package contains only the one successful run, so the package does not show those counts. The claim does not rely on them.
- HOW_WE_FOUND_IT.md refers to "the novelty review in panel/", but the package has no panel/ folder.
- "## Compared to" names only Echols and Lysenstoen and does not mention the newer papers arXiv:2610.24025 and arXiv:2611.24958. I checked both and neither has a value for this cell, so leaving them out overstates nothing.

## Reasoning

The bank criterion matches the brief exactly. The object is an explicit list of M = 154 distinct weight-13 vectors of length 29 with all pairwise distances >= 12, and d is even. 154 is strictly greater than the lower bound 153 in the live (n,d,w) cell, and that cell is also the mirror cell A(29,12,16). 154 is strictly greater than Echols' 153, Lysenstoen gives no value, and no newer arXiv paper found has a value for this cell. 154 does not exceed the upper bound 441. The scope sentence claims no more than this, the required credits are present, and the package uses none of the listed words.

pass: true
