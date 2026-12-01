# CRITERION verdict: constant-weight-codes, cell A(22,10,9)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:37:48Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-01T03:35:41Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry with id constant-weight-codes. A Python script in my scratch folder compared its `success_criterion` and `verification_method` with the text quoted in the brief, as whole strings: `success_criterion equal: True`, `verification_method equal: True`.

## 2. My own all-pairs check

I wrote this check from the verification method before I opened verify-it-yourself/. It stores each word as a Python int, asserts popcount == 9 for every word and that all words are distinct, and computes popcount(x ^ y) for every pair. Output:

```
sha256 1ead74a1c88317056bc9753e71dd47c57b2c61f5ddb74beb8fbe490b86db54bc
M 36 min_dist 10 pairs 630 ok True
```

Distance distribution from my script: `[(10, 464), (12, 76), (14, 73), (16, 3), (18, 14)]`. This matches the distribution printed in RUN_IT_YOURSELF.md. All 36 words have length 22 and use only 0 and 1. The sha256 matches the brief and INDEX.csv. I read verify-it-yourself/check_cw.py only afterwards. It checks the same properties (length, alphabet, weight, distinctness, every pair's distance, even d, lb < M <= ub).

## 3. Table cell and mirror

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-01T03:35:43Z: HTTP 200, sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef. This is the same sha256 that the-record-we-beat/RECORD.md gives for the claimant's fetch, so the page had not changed in between.
- Section "Bounds on A(n,10,w)" has columns w = 6..16. In row n = 22 the fourth cell (w = 9) is `<td><a href="cwc/d10/i22.9">35</a><sup>c</sup>-51</td>`. So the lower bound is 35 (label c) and the upper bound is 51.
- Mirror cell A(22,10,13): row 22 lists w only up to 11 = n/2, so the mirror is the same cell under complement symmetry. Complementing every word gives 36 words of weight 13 with the same distances. 36 > 35 holds for the mirror too.
- 36 > 35 holds strictly, 36 <= 51 holds, and d = 10 is even. The upper bound 51 is printed, so no Johnson bound is needed for d = 10. My crude recursive Johnson computation gives 158, which does not bind either.
- Page legend checks: line "c: circulant, or code with cyclic group." (no author named); "Unmarked lower bounds (for n ≤ 28) are taken from BSSS" (Brouwer, Shearer, Sloane, Smith 1990); "Unmarked upper bounds (for n ≤ 28) are taken from AVZ" (Agrell, Vardy, Zeger 2000). The start cell is `<td><a href="cwc/d10/a21.10.9.27">27</a>-35</td>`: no label and no "first given here" span. All of these match the package's wording.

## 4. arXiv papers named by the criterion, and newer ones

- arXiv:2608.13906 (Echols; abs 200, PDF 200): Table 1 lists 124 cells. Its d = 10 rows are w = 7 (n 34..63), w = 8 (n 24..52), w = 9 (n = 32 only), w = 11 (n = 30), w = 12 (n = 25), w = 13 (n 26, 27) and w = 14 (n 28, 31). Neither (22,10,9) nor (22,10,13) appears.
- arXiv:2607.19550 (Lysenstøen; abs 200, PDF 200): the abstract covers A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8) only. Grepping the text for A(22 / (22,10 found nothing.
- Newer papers: I ran one arXiv API query (constant weight codes, sorted by submission date). Its first request got a 301 redirect from http to https, and I sent one request to the https URL, which answered 200. I fetched the PDFs of the relevant newer results: 2611.24958 (thirteen cyclic codes, all d = 4 or d = 6), 2610.24025 (prescribed-automorphism search, d = 6 cells), 2611.03682 (kissing numbers via A(n,8,8)) and 2611.00173 (an upper bound for A(19,6,8)). None gives a value for A(22,10,9) or A(22,10,13).
- So 36 is strictly greater than every value I found for this cell.

## 5. Package statements

- Scope sentence (first paragraph under "## What"): 36 distinct words, length 22, weight 9, minimum distance 10, complement cell A(22,10,13), above 35 and not above 51 as recorded at the 03:19:18Z fetch. Every element was verified above. It claims no more than the cell bound.
- "the final code shares 12 of its 36 words with the start code": I fetched https://aeb.win.tue.nl/codes/cwc/d10/a21.10.9.27 once (200, sha256 9244457ee5655ad86bb9a3c281cd9f170017a312bf24a63e44b819310dd69381, which matches RECORD.md and RUN_IT_YOURSELF.md). It holds 27 words of length 21 and weight 9. Appending a 0 to each word and intersecting with the object gives `shared with seed+0 column: 12`. True.
- "63 CPU seconds in the original": how-we-built-it/logs/original-runs.tsv records cpu_s 63.2 for seed 5003. This is consistent. The 23.4 s in the replay output is labelled as a separate replay.
- Credits: the start code is unlabelled for n <= 28, so it comes from BSSS 1990, which is credited. The table entry 35 carries label c with no author on the page; it is credited to the table and its host file cwc/d10/i22.9. The method's authors are credited: Rosin (arXiv:2603.00174, title "Automated Discovery of Improved Constant Weight Binary Codes", author Rosin, Christopher D.; the copy of the MIT licence in the package names Christopher Rosin) and Echols (arXiv:2608.13906, author William Echols). Lysenstøen's name matches the PDF's author line.
- "## Not claimed" disclaims optimality, maximality, symmetry and a new method, and states that the code is not yet in the table. These are accurate limits.
- A grep of README.md, HOW_WE_FOUND_IT.md, RECORD.md and COMMANDS.md for solved, first ever, breakthrough, world record, new record, unprecedented and historic found no matches.
- Not checked here: the replay of the search (how-we-built-it/rebuild.sh), and the "9 words of least distance shortfall" description of the start. These belong to the other roles and are not needed for the criterion.

## Problems found

None material. HOW_WE_FOUND_IT.md refers to a "novelty review in panel/" that is not in the package at review time. This is a forward reference and does not affect the claim.

## Reasoning

The object is an explicit list of 36 distinct weight-9 words of length 22 with all pairwise distances >= 10 (d even). 36 is strictly greater than the live table's lower bound 35 for A(22,10,9), and the mirror cell is the same cell. 36 does not exceed the upper bound 51. No value for this cell appears in Echols, in Lysenstøen, or in any newer arXiv paper I found. The package's scope sentence and factual statements match what I could check, and the required credits are present. Each clause of the bank's success criterion holds.

pass: true
