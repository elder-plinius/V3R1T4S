# CRITERION verdict: constant-weight-codes, cell A(29,10,10)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T00:18:12Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-04T00:16:21Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- Exactly one entry with id constant-weight-codes. A script in my scratch folder compared its fields with the text quoted in the review brief, character by character: `success_criterion equal 582 582`, `verification_method equal 413 413`. The criterion I judged against is the bank's own text.

## 2. Own all-pairs check (written from the verification method before I read verify-it-yourself/)

My script (standard library, run with `-I`) reads the 0/1 rows as Python ints, asserts length 29 and alphabet {0,1}, popcount == 10 for every word, all distinct, and computes popcount(x ^ y) for all pairs. Output:

```
sha256 aac23c53181aafce4fb14915f2fa47988cc16dd82f598d8f40c00c7d40b5919d
M 272 n 29 w 10 min_distance 10 pairs 36856 ok True
```

Mutation check of my own script: a copy with a duplicated word stopped with `AssertionError: distinct`; a copy with one bit flipped stopped with `AssertionError: weight`. So the script can fail.

Only afterwards I read and ran the claimant's verify-it-yourself/check_cw.py: it agrees (minimum distance 10, distance distribution 10:8443 12:11141 14:7307 16:8109 18:1787 20:69, last line PASS).

## 3. Table cell, mirror, upper bound

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-04T00:16:41Z: HTTP 200, 131004 bytes, sha256 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7. This is the same sha256 that the-record-we-beat/RECORD.md gives for the claimant's fetch, so the page has not changed since then.
- Section "Bounds on A(n,10,w)", row 29, column w=10: `<td><a href="cwc/d10/i29.10">266</a><sup>g</sup>-1090</td>`. Lower bound 266, upper bound 1090. 272 > 266 (strict, margin 6) and 272 <= 1090.
- d = 10 is even.
- Mirror: the table's columns for n = 29 run up to w = 14 (n/2), so A(29,10,19) has no separate cell; by complementation it equals the w = 10 cell, which I read. The package states this (README and RECORD.md).
- Upper bound: the page says "For n > 28 unmarked upper bounds are from the Johnson bound". From the table's own value A(28,10,9) <= 376, the first Johnson step gives floor(29*376/10) = 1090, which matches the printed bound; the second part gives floor(29*785/19) = 1198. A plain recursive Johnson bound computed from scratch (no table values) gives 1795. 272 is below all of them.
- arXiv papers named in the criterion: I fetched arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search") and arXiv:2607.19550 (Lysenstoeen, about A(23,6,10) and A(24,6,10)) abstract and PDF, HTTP 200 each. Text search of both PDFs found no entry for A(29,10,10) or A(29,10,19); Echols' tables have no d=10, w=10 rows.
- Newer arXiv papers: one arXiv API query (HTTP 200, 2026-12-04T00:17:33Z) for abstracts with "constant weight"/"constant-weight", newest first, listed three relevant newer papers: 2611.24958, 2610.24025, 2611.00173. I fetched each PDF (HTTP 200); none mentions A(29,10,10) or A(29,10,19) (2610.24025 has d=6 cells for n=29 only). Brouwer's page was last modified 2026-12-03 per RECORD.md and still shows 266. Coverage of "any newer arXiv paper" is limited to what that search returned.

## 4. Package statements

Scope sentence (first paragraph under "## What"): 272 distinct words, length 29, weight 10, minimum distance 10, complement cell A(29,10,19) at least 272, above lower bound 266 and not above upper bound 1090 of the cell as fetched at 2026-12-03T22:54:37Z. Every part of it is confirmed above. It claims no more than is established.

Other facts checked against the object or live pages:
- Start code https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H: HTTP 200, sha256 b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992 (matches RECORD.md), 373 words of weight 10. Shortening at position 1 (0-based, left to right), keeping words with 0 there: 252 words (matches "252 start words"). Words shared with the object: 162 (matches "shares 162 of its 272 words").
- The table credits the 373 code with label Cha, defined on the page as "Jiang Chang", citing arXiv:2611.00173 and emails of 2026-11-05 and 2026-11-10 (matches README Credits).
- Label g is defined on the page as "code with specified group of automorphisms" (matches).
- Rosin arXiv:2603.00174 is titled "Automated Discovery of Improved Constant Weight Binary Codes", author Christopher D. Rosin; Echols arXiv:2608.13906 author William Echols (matches Credits).
- Credits name the start code's author (Jiang Chang), the table and its entry (A. E. Brouwer's table; the 266 entry is credited as label g with no author named, which is how the page shows it), and the method's authors (Rosin; Echols for the seeded variant).
- Search over all .md, .csv and .txt files for "solved", "first ever", "breakthrough", "world record", "new record", "best known", "optimal": the only hits are negations ("Not an optimal code", "Not optimal").
- "## Not claimed" disclaims optimality, maximality, a new method and a symmetry group, and states the code is not yet in Brouwer's table.

Not checked by me (outside this role, and not part of the criterion): the rebuild in how-we-built-it/ and the run logs. HOW_WE_FOUND_IT.md is labelled "contributor text, unverified".

## Problems found

None material. Two cosmetic points: README gives 2763 CPU seconds where HOW_WE_FOUND_IT.md gives 2762.6 (rounding); HOW_WE_FOUND_IT.md refers to a "panel/" folder that is not yet in the package.

## Reasoning

The object meets every clause of the bank's success criterion for this cell: explicit list, 272 distinct words of length 29 and weight 10, all pairwise distances >= 10 with d even, strictly above the lower bound 266 shown at my check time, mirror cell considered, not above the tabulated upper bound 1090, and not beaten by any value in the named arXiv papers or the newer ones my search found. The verification was done per the bank's method with an independent script and a fresh fetch of the table. The package's wording matches what the checks establish and credits the right people.

pass: true
