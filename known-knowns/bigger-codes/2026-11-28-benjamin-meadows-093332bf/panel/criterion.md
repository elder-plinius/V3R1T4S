# CRITERION verdict: constant-weight-codes, cell A(30,10,13)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:23:53Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-11-28T18:21:27Z; HTTP 200; sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry with id constant-weight-codes. A program compared its fields with the text quoted in the brief: `success_criterion equal 582 582`, `verification_method equal 413 413` (identical, character for character).

## 2. Own all-pairs check (written from the verification method before I read verify-it-yourself/)

My script (in my scratch folder, standard-library Python run with -I) reads each 0/1 line as a Python int, asserts length 30 and alphabet {0,1}, popcount == 13 for every word, all words distinct, and computes popcount(x ^ y) over every pair. Output:

```
sha256 093332bf18f6eb3d97457c760c85ba7f7c1da1ac08696d4c3b82dc3e764a0a4f
M 945 pairs 446040 mindist 10 ok True
```

The sha256 matches the brief and INDEX.csv. d = 10 is even. After this I ran the claimant's verify-it-yourself/check_cw.py; it also printed minimum distance 10, margin 4, PASS. That checker uses the bounds 941 and 6724 as arguments rather than re-fetching the table; the re-fetch the criterion requires is my step 3.

## 3. Brouwer's table, the cell and its mirror

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-11-28T18:21:28Z; HTTP 200; Date header Sat, 28 Nov 2026 18:21:29 GMT; Last-Modified Fri, 27 Nov 2026 22:15:29 GMT; ETag "1fe2e-6614965db526b"; Content-Length 130606; sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189, the same as the sha256 recorded in the-record-we-beat/RECORD.md. The page has not changed since the claimant's fetch.
- In the section "Bounds on A(n,10,w)", the row n = 30 has columns w = 6..15, and the w = 13 cell reads `<td><a href="cwc/d10/a30.10.13.941H">941</a><sup>Bo</sup>-6724<sup>Po</sup></td>`. The lower bound is 941 and the upper bound is 6724. The label Bo is "Jordan Boisclair, email 2026-08-22, 2026-08-30, 2026-11-20". The label Po is "Sven Polak, Semidefinite programming bounds for constant weight codes, arXiv:1703.05171".
- Mirror cell A(30,10,17): the d = 10 table has no w = 17 column for n = 30 (the row stops at w = 15 <= n/2). By complement symmetry it is the same cell, so it is covered by the w = 13 entry. The package says this.
- 945 > 941 (strict, margin 4) and 945 <= 6724. For d = 10 the table prints an upper bound. As a cross-check I also computed the recursive Johnson bound, A(30,10,13) <= 17582, which is weaker than the tabulated 6724 and consistent with it.

## 3b. arXiv papers named by the criterion and newer ones

- arXiv:2608.13906 (Echols, submitted 14 Aug 2026, v1): HTTP 200. I parsed its Table 1 and got 124 rows, which matches the "124 improved cells". The n = 30 rows are (30,6,6), (30,8,7), (30,10,11), (30,8,8), (30,12,10), (30,12,13), (30,14,13). The rows with d = 10 and w in {13,17} are (26,10,13) and (27,10,13). It has no value for (30,10,13) or (30,10,17).
- arXiv:2607.19550 (Lysenstøen, submitted 21 Jul 2026, v1): HTTP 200. Every cell it names has d = 6, and (30,10,13) is not among them.
- Newer papers: I sent the arXiv API two listing queries for abstracts containing "constant-weight" / "constant weight code(s)", sorted by submission date (HTTP 200 for both). Three newer papers that state constant-weight lower or upper bounds came up: 2611.24958 (thirteen improved codes, cells with d = 4 and d = 6 only), 2610.24025 (prescribed-automorphism search, cells with d = 6 and d = 8 only) and 2611.00173 (upper bound for A(19,6,8)). None of them names A(30,10,13) or A(30,10,17). This rests on a keyword search, so a paper that never uses those phrases in its abstract would be missed.

## 4. Package text

- The scope sentence (first paragraph under "## What") says 945 distinct words, length 30, weight 13, minimum distance 10, complement A(30,10,17) >= 945, above lower bound 941 and not above upper bound 6724, as recorded from the fetch at 2026-11-28T17:43:24Z. Every part of it matches my outputs and my live fetch, and it claims nothing more.
- "446040 pairs": matches my count. "shares 814 of its 945 words with the start code": I fetched https://aeb.win.tue.nl/codes/cwc/d10/a30.10.13.941H once (HTTP 200, sha256 965b15ffbcaebe93e7c857577112d7c8f166cbc4aa50606f8fa907346185f0c5, Last-Modified Fri, 20 Nov 2026 23:30:56 GMT, Content-Length 8478; all equal to RECORD.md). The file has 941 words, all of weight 13, with minimum distance 10, and 814 of them are shared with the object. "65 CPU seconds": the per-run times in how-we-built-it/COMMANDS.md and logs/original-runs.tsv are 47.3 + 6.6 + 4.4 + 7.0 = 65.3. "4 chained runs": chain.tsv has 4 steps (942 to 945).
- Credits: A. E. Brouwer (the table and the hosted start code), Jordan Boisclair (the start code and the table entry, with the same email dates as the table), Christopher D. Rosin (the bit-swap tabu search, arXiv:2603.00174 and CWBC, MIT licence included), William Echols (the seeded variant). Sven Polak (the upper bound) is named with his label and arXiv number.
- "## Not claimed" excludes optimality, any other cell, a new method, maximality and table inclusion. A grep for solved / first ever / breakthrough / world record / record-breaking finds nothing. The only "optimal" hits are the two "not optimal" disclaimers.
- I did not rerun how-we-built-it/rebuild.sh. The byte-for-byte reproduction statement rests on logs/rebuild-run.log, which ends "search output equals the object (without its first line), byte for byte" and "PASS". The criterion does not depend on reproducibility.

## Problems found

None material. One minor wording point: HOW_WE_FOUND_IT.md (a section the package marks "contributor text, unverified") refers to "the novelty review in panel/", and the package had no panel/ folder at review time. This does not affect the claim.

## Reasoning

The object is an explicit list of 945 distinct weight-13 binary vectors of length 30 with all pairwise distances >= 10 (d even). 945 is strictly greater than the lower bound 941 in the table as re-fetched at check time (the page is unchanged from the claimant's fetch). The mirror cell is the same entry. No value for this cell appears in Echols, in Lysenstøen, or in any newer arXiv paper my search found. 945 does not exceed the upper bound 6724. The package states no more than this and credits the authors of the start code, the table and the method.

pass: true
