# CRITERION verdict: constant-weight-codes, cell A(28,4,6)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T19:25:38Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-11-28T19:23:11Z, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry with id constant-weight-codes. A script in my scratch folder compared its `success_criterion` and `verification_method` with the text quoted in the brief: `success_criterion identical 582 582`, `verification_method identical 413 413`.

## 2. My own all-pairs check

I wrote this check from the verification method before opening verify-it-yourself/. Each word is stored as a Python int. The script asserts length 28, the 0/1 alphabet, popcount 6 for every word, and that all words are distinct. It then computes popcount(x ^ y) for every pair.

- `shasum -a 256 object/A-28-4-6-15985words.txt` gave f1eef9bc0ac1fbd84cbe49a5821fb9091430be5dcddd0a7deb8ca56991a83fd9, which matches the claim.
- Output: `header lines 1 rows 15985` / `M 15985 pairs 127752120 min distance 4 pass True`.
- A second script computed the distance distribution: `4:1286613 6:10295006 8:37324171 10:53535541 12:25310789 total 127752120`. This is identical to the distribution printed in RUN_IT_YOURSELF.md.

## 3. Table cell, mirror cell, upper bound

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-11-28T19:23:12Z: HTTP 200, sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189, Last-Modified Fri, 27 Nov 2026 22:15:29 GMT, ETag "1fe2e-6614965db526b". The page is byte-identical to the claimant's fetch recorded in RECORD.md.
- In the section "Bounds on A(n,4,w)", line 674 is `<td><a href="cwc/d4/i28.6">15288</a><sup>g</sup></td>`. Parsing the table, row 28 under header columns w = 3..15 gives `15288g` for w = 6. The legend reads "g: code with specified group of automorphisms." and names no author.
- Mirror cell: the d = 4 table lists w only up to n/2 (row 28 ends at w = 14), so A(28,4,22) is covered by the same cell through A(n,d,w) = A(n,d,n-w). The README states the complement.
- The section header reads "For now, lower bounds only. Optimum values are indicated by a dot." The cell has no dot. My Johnson-bound script (A(n,4,w) <= floor(n/w * A(n-1,4,w-1)), taking the minimum over both recursions) gives 16380, which matches the upper bound the package states.
- d = 4 is even. 15288 < 15985 <= 16380, so the strict improvement holds with margin 697, and the code does not exceed the upper bound.
- arXiv checks, one plain request per URL to the arxiv.org/html pages, all HTTP 200:
  - 2608.13906 (Echols): I parsed 124 cells. Their d values are {6, 8, 10, 12, 14}, so neither (28,4,6) nor (28,4,22) appears.
  - 2607.19550 (Lysenstøen): about d = 6 cells. No d = 4 cell and no mention of 15288.
- Newer arXiv papers: I ran one arXiv API query (abstract contains "constant weight" and "codes", newest first, 40 results; an http request returned 301 and was repeated once on https, which returned 200). Relevant newer papers:
  - 2611.24958 (thirteen improved cells): lists (16,4,7), (20,4,5), (25,4,6), (29,4,5), (29,6,5), (36,4,5), (38,4,5), (39,4,5), (44,4,5), (54,4,5), (55,4,5), (60,4,5), (62,4,5). None of these is (28,4,6).
  - 2610.24025: covers d = 6 and 8 only.
  - 2610.10973: no hit for this cell.
  - No paper found gives a value for A(28,4,6).

## 4. Package statements

- Start code: fetched https://aeb.win.tue.nl/codes/cwc/d4/a27.4.6.12580H once, HTTP 200, sha256 d42ee18771951e3b17174a4f6253abb9cb569b073d613d6172e93eb7099f2a4a, Last-Modified Wed, 25 Nov 2026 21:35:20 GMT. All three match RECORD.md.
- The start code has 12580 distinct 27-bit weight-6 words with minimum distance 4. After appending a 0 to each word, the object shares `12485` words with it, as the README states. The table credits this code to "Ha: Dustin Habersang, email 2026-11-25 with 38 new codes.", which agrees with the README credit.
- Arithmetic checks out:
  - 12580 + 2709 = 15289, the first run's size (chain.tsv step 1).
  - chain.tsv has 697 step rows ending at 15985.
  - 15985 - 15288 = 697.
  - The pair count is 127752120.
- Scope sentence (first paragraph under "## What"): it claims a list of 15985 distinct length-28 weight-6 words with minimum distance 4, also covering A(28,4,22), which beats lower bound 15288 and stays within 16380 as fetched at the stated time. Every part of that is established above. It claims nothing further.
- "## Not claimed" disclaims optimality, a new method, maximality and a symmetry group.
- Credits name:
  - the start code's author (Habersang);
  - the table entry (label g with no author named; the hosted i28.6 code is credited);
  - the method's authors (Rosin, arXiv:2603.00174 and CWBC; Echols for the seeded variant);
  - Brouwer for the table.
- I grepped README.md, HOW_WE_FOUND_IT.md, RECORD.md, RUN_IT_YOURSELF.md and INDEX.csv for solved / first ever / breakthrough / world record / record-breaking / unprecedented: no hits (grep exit 1).
- HOW_WE_FOUND_IT.md is labelled as unverified contributor text. Its run counts, seed ranges and failures at 15986 are process narrative and do not affect the criterion.

## Problems found

None material. Cosmetic only:

- RECORD.md and README.md repeat "label g" inside a parenthesis that already says label g.
- HOW_WE_FOUND_IT.md refers to "the novelty review in panel/", and no panel/ folder was in the package when I read it.

Neither changes what is claimed.

## Reasoning

Each clause of the bank's success criterion holds for this object and cell:

- explicit list, distinct words, n = 28, w = 6 exactly, all pairwise distances >= 4, d even;
- M = 15985 strictly greater than the live table's lower bound 15288, with the mirror cell considered;
- larger than any value in Echols, Lysenstøen or the newer arXiv papers I found;
- at or below the upper bound 16380 (Johnson).

The verification method was followed with an independent script and a fresh fetch of the table at check time. The package's statements that I could check against the object and the live pages are true, and its scope sentence claims no more than is established.

pass: true
