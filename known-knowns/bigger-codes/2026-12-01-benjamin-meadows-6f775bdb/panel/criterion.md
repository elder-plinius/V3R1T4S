# CRITERION verdict: constant-weight-codes, cell A(31,10,9)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:38:09Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-01T03:35:48Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- One entry with id constant-weight-codes. A script in my scratch folder compared its fields with the text quoted in the brief, by string equality:
  - `success_criterion identical: True len 582 582`
  - `verification_method identical: True len 413 413`

## 2. My own all-pairs check (written from the verification method before I read verify-it-yourself/)

The script parses each 0/1 line into a Python int, checks length 31 and the alphabet, checks popcount == 9 for every word, checks the words are distinct, and computes popcount(x ^ y) for every pair. Output:

```
sha256 6f775bdb817db7f45517cab36885fc91ef1a57e21349daf23793a90975fc64ca
M 234 pairs 27261 min_distance 10 ok True
```

The sha256 matches the brief and INDEX.csv. I ran the claimant's verify-it-yourself/run_checks.sh only after my own check. It ended `PASS`, and all three planted bugs were rejected.

## 3. Table cell, mirror cell, bounds

- Fetched https://aeb.win.tue.nl/codes/Andw.html once at 2026-12-01T03:35:50Z: HTTP 200, sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef, Last-Modified Mon, 30 Nov 2026 16:59:23 GMT, ETag "1feb5-6618154ef9d4e", Content-Length 130741. These are identical to the values in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.
- Section "Bounds on A(n,10,w)", columns w = 6..16. Row n = 31 reads 31, 62, 124, then for w = 9: `<td><a href="cwc/d10/i31.9">232</a><sup>c</sup>-822<sup>Po</sup></td>`. The lower bound is 232 and the upper bound is 822 (Po = Sven Polak, arXiv:1703.05171; c = "circulant, or code with cyclic group").
- Mirror cell A(31,10,22): w = 22 is not a column of the table, which lists w only up to 16. By complement symmetry it equals A(31,10,9), so the bounds are the same 232 and 822. The package states the mirror cell explicitly (README, RECORD.md).
- d = 10 is even. 234 > 232 (margin 2) and 234 <= 822. As a cross-check, my recursive Johnson bound gives A(31,10,9) <= 1226; the tabulated 822 is tighter.
- arXiv comparison, as the criterion requires:
  - Echols arXiv:2608.13906, HTML v1: a script parsed every table row. Result: `A(31,10,9) rows in Echols tables: 0`. Its d = 10, w = 9 entry is A(32,10,9) only.
  - Lysenstoen arXiv:2607.19550 (abstract): covers d = 6 cells only.
  - Newer arXiv papers: an arXiv API query for "constant-weight" / "constant weight" sorted by date (HTTP 200 at 2026-12-01T03:36:57Z) returned four relevant papers after August 2026.
    - 2611.24958 (thirteen cyclic-orbit codes): its table lists d = 4 and d = 6 cells only.
    - 2610.24025: A(n,6,w) cells only.
    - 2611.03682: weight 8, distance 8 codes for kissing numbers.
    - 2611.00173: an upper bound for A(19,6,8).
  - None of these papers gives a value for A(31,10,9) or A(31,10,22). The strict improvement over the arXiv literature holds as far as these pages show.

## 4. Package statements

- README "## What" scope sentence: it claims 234 words, length 31, weight 9, minimum distance 10, the complement cell, and lower bound 232 / upper bound 822 at the stated fetch. Every part matches my checks, and it claims nothing more.
- Start code: I fetched https://aeb.win.tue.nl/codes/cwc/d10/a30.10.9.203H once. HTTP 200, sha256 2aab3367bafb356d044ef8332e0e9d9e56e8c904f9c4eaade6d763f86a526990 (same as RECORD.md), Last-Modified Mon, 19 Apr 2010 12:06:26 GMT (same). It has 203 distinct weight-9 words of 30 bits. In the table, row 30 col w = 9 reads `203-657Po` with no label on the lower bound, as the package says. The quoted table sentence ("In most cases unmarked lower bounds for n > 28 are codes first constructed here") is on the page.
- "the final code shares 199 of its 234 words with the start code": appending a 0 to each start word (MSB-first 30-bit string) gives exactly 199 words in common with the object. Confirmed.
- "27261 pairs": confirmed. The CPU times are internally consistent: 68.4 s = 49.5 + 18.9 in how-we-built-it/logs/original-runs.tsv.
- Echols and Lysenstoen "list no value for this cell": confirmed.
- Credits are all present:
  - A. E. Brouwer's table and the hosted start code (unlabeled, credited as such).
  - The table entry for 232 (label c, no author named, credited as such, with its i31.9 file).
  - The method authors: Rosin (arXiv:2603.00174, CWBC repository) and Echols (arXiv:2608.13906).
  - Polak, for the upper bound.
- Forbidden words: a grep of all package Markdown and the object header for solved / first ever / breakthrough / world record / unprecedented / new record found none. The only match was "novelty" in HOW_WE_FOUND_IT.md.
- "## Not claimed" and "What was not established" correctly disclaim three things: optimality, a symmetry group, and maximality.

## Problems found

None material. Two minor wording points, neither of which changes the claim:
- HOW_WE_FOUND_IT.md refers to "The novelty review in panel/". No panel/ folder exists in the package as reviewed.
- README says a rebuild takes "roughly the original CPU time". The replay log shows 19.4 s against the original 68.4 s.

## Reasoning

The object is an explicit list of 234 distinct length-31, weight-9 binary vectors with all pairwise distances >= 10 (d even). 234 is strictly greater than the lower bound 232 shown now in the (31,10,9) cell of the live table, which is unchanged since the claimant's fetch. The same holds for the mirror cell A(31,10,22). 234 does not exceed the upper bound 822. No value for the cell appears in Echols, in Lysenstoen, or in the newer arXiv constant-weight papers I found. The package's factual statements that I could check are true, and its scope sentence claims no more than what is established.

pass: true
