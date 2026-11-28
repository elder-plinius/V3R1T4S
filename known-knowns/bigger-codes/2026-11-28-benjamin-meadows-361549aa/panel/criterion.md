# CRITERION verdict: constant-weight-codes, cell A(29,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:23:14Z

## 1. Bank entry

One curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-11-28T18:21:00Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. Exactly one entry has id constant-weight-codes. A Python script in my scratch folder compared its fields with the brief's quoted text as strings:

```
matches 1
success_criterion equal: True
verification_method equal: True
```

## 2. Own all-pairs check (written from the verification method before reading verify-it-yourself/)

My script reads each non-`#` line, asserts length 29 and alphabet {0,1}, stores the word as a Python int, asserts popcount == 5, asserts all words distinct, and computes popcount(x ^ y) for every pair (plain Python loop, no shortcuts).

```
sha256 361549aae402910f2436949c8df2bbd647b677cffe25382c673efa40aef5dfb6
M 4539 pairs 10298991 min distance 4 ok True
```

The sha256 matches the brief and INDEX.csv. Only after this did I run the claimant's verify-it-yourself/check_cw.py; it printed the same minimum distance 4, margin 48 and `PASS`.

## 3. Table cell, mirror cell, upper bound

One curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-11-28T18:21:01Z: HTTP 200, Date Sat, 28 Nov 2026 18:21:02 GMT, Last-Modified Fri, 27 Nov 2026 22:15:29 GMT, ETag "1fe2e-6614965db526b", sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189. That is the same sha256, Last-Modified and ETag that the-record-we-beat/RECORD.md gives, so the page has not changed since the claimant fetched it.

- Section "Bounds on A(n,4,w)", row 29, column w=5: `<td><a href="cwc/d4/a29.4.5.4491H">4491</a><sup>Ad</sup></td>`. The separate subsection "Bounds on A(n,4,5)" also shows `4491<sup>Ad</sup>` for n=29. There is no dot, so the value is not marked optimal. Label legend: "Ad: Peter Adel, email 2026-11-09 with 13 new codes."
- Mirror cell A(29,4,24): the table lists only w up to n/2, so there is no separate entry. By complement symmetry A(29,4,24) = A(29,4,5), so its bound is the same 4491. The package states this and so considers the mirror cell.
- d = 4 is even.
- Upper bound: the d=4 section says "For now, lower bounds only. Optimum values are indicated by a dot." My Johnson-bound script, using the recursion floor(n*A(n-1,d,w-1)/w), gives `Johnson A(29,4,5) <= 4750`. The same value follows from the exact A(28,4,4) = 819 that the page prints: floor(29*819/5) = 4750. 4539 <= 4750.
- 4539 > 4491: strict improvement of 48 words.

The arXiv papers the criterion names, each fetched once from arxiv.org/html (HTTP 200):
- arXiv:2608.13906 (Echols): the result tables hold 124 cells (n,d,w). None has d = 4, so there is no value for A(29,4,5).
- arXiv:2607.19550 (Lysenstoen): covers A(23,6,10) and A(24,6,10) only. There is no value for this cell.
- Newer arXiv papers: one arXiv API query (constant-weight codes, sorted by submission date, 40 results, HTTP 200 at 2026-11-28T18:22:17Z) listed two newer bound papers.
  - arXiv:2611.24958 by Peter Rafat Adel Iskandar (2026-11-10) lists `29 | 4 | 5 | 4,466 | 4,491 | ... | 4,750`, i.e. A(29,4,5) >= 4491 with upper bound 4750. This is the same 4491 the table shows, and 4539 is strictly greater.
  - arXiv:2610.24025 has no d = 4 cell.
  - No arXiv value above 4491 was found for this cell.

## 4. Package statements

The scope sentence (first paragraph under "## What") claims four things: 4539 distinct words of length 29 and weight 5, minimum distance 4, the complement giving A(29,4,24) >= 4539, and a size above 4491 and not above 4750 as recorded from the 17:43:24Z fetch. Each of these was confirmed above. It claims nothing more.

Other statements I checked against the object or the live pages:
- Start code at https://aeb.win.tue.nl/codes/cwc/d4/a28.4.5.3822H, fetched once: HTTP 200, sha256 dd5d12e69e0b56364f8aef3be821c02c05960dd0425f526eace971f89bd39735, Last-Modified Wed, 04 Nov 2026 21:18:23 GMT. Both match RECORD.md. It holds 3822 words of weight 5 and length 28. The table credits it to "Can: Arhan Canli, email 2026-11-03/04".
- "the final code shares 3651 of its 4539 words with the start code": my count of object words equal to a start word with a 0 appended at the end is 3651.
- 10298991 pairs: matches my count.
- how-we-built-it/chain.tsv has 48 runs, with sizes 4492 to 4539. 3822 + 670 = 4492 matches the first run's size.

Credits:
- Brouwer (table and hosted start code), Arhan Canli (start code) and Peter Adel (table entry) are credited.
- Rosin (arXiv:2603.00174 and CWBC) and Echols (arXiv:2608.13906) are credited as the method's authors, and Lysenstoen as a source compared against.

A grep of README.md, HOW_WE_FOUND_IT.md, RECORD.md and RUN_IT_YOURSELF.md for "solved", "first ever", "breakthrough" and "world record" found none of them. "Optimal" appears only in the denials "Not an optimal code" and "Not optimal".

## Problems found

None material. One minor omission: the package does not cite arXiv:2611.24958 (Peter Adel's paper with the same A(29,4,5) >= 4491). Its "Compared to" section names only the table, Echols and Lysenstoen, so it does not document the check against newer arXiv papers that the criterion requires. Adel is credited for the 4491 value through the table entry, the paper's value equals the table's, and the improvement holds against it. Nothing in the package is false or overstated because of this omission.

Limitation: my newer-arXiv search was one keyword API query. A paper that does not use the phrase "constant-weight codes" in its title or abstract could be missed.

## Reasoning

The words of the criterion are met for this object and cell:
- explicit list, M = 4539 distinct words
- length 29, weight exactly 5
- every pairwise distance >= 4, with d even
- M strictly greater than the live table's lower bound 4491 for A(29,4,5) and its mirror cell
- M strictly greater than every value for the cell in Echols, Lysenstoen and the newer arXiv paper found
- M not above the Johnson bound 4750

The bank text matches the brief exactly. The package's scope sentence and factual statements check out, the people behind the start code, the table entry and the method are credited, and no forbidden word is used.

pass: true
