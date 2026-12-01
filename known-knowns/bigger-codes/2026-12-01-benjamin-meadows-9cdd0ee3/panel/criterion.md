# CRITERION verdict: constant-weight-codes, cell A(24,10,10)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:37:56Z

## 1. Bank entry, compared by program

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-01T03:35:50Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- A script in my scratch folder loaded the JSON, found exactly 1 entry with id constant-weight-codes, and compared its fields with the text quoted in the brief, saved to files without editing:
  - success_criterion: identical (582 characters each)
  - verification_method: identical (413 characters each)

## 2. My own all-pairs check

Written from the verification method before I read anything in verify-it-yourself/ (I did not run or read the claimant's checker). Words parsed from the 0/1 lines (lines starting with `#` skipped) as Python ints; asserted length 24 and alphabet 0/1, popcount == 10 for every word, all distinct, and popcount(x ^ y) over all pairs.

```
sha256 9cdd0ee33957f43a3a0de83a0ba7dfc12f80900e283d3154575e4a9caa0c2be9
M 76 pairs 2850 min distance 10 lines 77 comment lines 1
Johnson recursive bound 501 mirror 1866
OK
```

The sha256 matches the brief and INDEX.csv. M = 76, minimum distance 10 = d, d is even.

## 3. The table cell, read myself

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-01T03:35:52Z: HTTP 200, sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef, Last-Modified Mon, 30 Nov 2026 16:59:23 GMT, ETag "1feb5-6618154ef9d4e", Content-Length 130741. These are the same bytes as the claimant's fetch recorded in the-record-we-beat/RECORD.md (same sha256, ETag and Last-Modified).
- Section "Bounds on A(n,10,w)", row n = 24, column w = 10, as parsed by my script:
  `<a href="cwc/d10/i24.10">72</a><sup>c</sup>-170<sup>KKT</sup>`
  Lower bound 72 (legend: "c: circulant, or code with cyclic group."), upper bound 170 (legend: KKT, Kang, Kim and Toan, arXiv:1108.5104v1).
- Mirror cell A(24,10,14): row 24 of this section has cells only for w = 6 to 12 (w <= n/2), so the mirror is the same cell; no separate value exists for it. Considered.
- 76 > 72: strict improvement holds, margin 4. 76 <= 170: not above the tabulated upper bound. My own recursive Johnson bound for (24,10,10) is 501, also above 76 (d = 10 has a printed upper bound, so this is only a second check).

## 4. arXiv papers named in the criterion and newer ones

- arXiv:2608.13906 (Echols, v1 only, 14 Aug 2026): read the HTML Table 1 (124 cells). It has no row for (24,10,10), and none for (24,10,14). The nearest rows are (24,10,8) 38 to 39 and (25,10,12). Its corollary paragraph names prior bounds 130 and 583, not this cell.
- arXiv:2607.19550 (Lysenstøen, v1 only): abstract covers A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8), all d = 6. No value for this cell.
- Newer papers: one arXiv search for "constant weight codes", sorted newest first (read 2026-12-01T03:36:59Z). The newer papers giving binary constant-weight lower bounds are arXiv:2610.24025 (Dzoba, d = 6 cells only), arXiv:2611.03682 (Lin, weight 8 distance 8) and arXiv:2611.24958 (Iskandar, 13 cells; I read its Table 1: (16,4,7), (20,4,5), (25,4,6), (29,4,5), (29,6,5), (36,4,5), (38,4,5), (39,4,5), (44,4,5), (54,4,5), (55,4,5), (60,4,5), (62,4,5)). None gives a value for A(24,10,10). The other hits are upper-bound, q-ary or unrelated papers.

So 76 is strictly greater than every value I found for this cell.

## 5. Package text against the object and the live pages

- README "## What" first paragraph (the scope sentence): 76 distinct words, length 24, weight 10, minimum distance 10, the complement cell A(24,10,14), above the lower bound 72 and not above the upper bound 170 at the 2026-12-01T03:19:18Z fetch. Every part matches my checks. It claims no more than that.
- Start code: fetched https://aeb.win.tue.nl/codes/cwc/d10/a23.10.10.56H once at 2026-12-01T03:36:30Z: HTTP 200, sha256 6f4670cc8dd6acc636ca05335d709f71aa67b3ee7ff563ccaa7dadc285ec7f99 (matches RECORD.md), 56 words of weight 10, length 23, minimum distance 10. The table cell A(23,10,10) shows `56<sup>Di</sup>`, and the legend reads "Di: Kerem Dilker, email 2026-11-26 with 31 new bounds." With a 0 appended to each word, 40 start words occur in the object, which matches README's "shares 40 of its 76 words". With the 0 placed first instead, the count is 0, so "appending" is the right word.
- Run counts: how-we-built-it/logs/original-runs.tsv lists 4 runs to sizes 73, 74, 75, 76 (56 + 17 = 73 at the first). CPU 8.8 + 3.8 + 7.5 + 61.5 = 81.6 s, which matches HOW_WE_FOUND_IT.md (81.6) and README (82, rounded). All seeds are odd with tenure 5 to 15 and restart 10^6, which agrees with the parameter description in HOW_WE_FOUND_IT.md. I did not run the rebuild. Its log in the package, how-we-built-it/logs/rebuild-run.log, reports byte-for-byte equality and PASS.
- Credits: the start code's author (Kerem Dilker), the table entry 72 (label c, no author named, which is correct for this page), the table maintainer (A. E. Brouwer), the method's authors (Rosin arXiv:2603.00174 with CWBC; how-we-built-it/LICENSE-CWBC is MIT, copyright Christopher Rosin; Echols arXiv:2608.13906 for the seeded variant) and the upper-bound source (KKT) are all named.
- Banned words: a case-insensitive grep over the package for solved, first ever, breakthrough, world record, unprecedented and "first to" found nothing. "optimal" occurs only in the negations "Not an optimal code" and "Not optimal".
- "## Not claimed" stays honest: no optimality, no maximality check, no symmetry, not a new method, not yet in the table.

## Problems found

None material. One minor point: HOW_WE_FOUND_IT.md refers to "the novelty review in panel/", and no panel/ folder is in the package as reviewed. Presumably the panel output gets added later. It does not affect the claim.

## Reasoning

Every condition of the success criterion holds for this object and cell. The list is explicit, with M = 76 distinct words, length 24, weight exactly 10, all pairwise distances >= 10, and d even. 76 is strictly greater than the lower bound 72 shown in the live table at verification time. The mirror cell is the same table entry. Echols, Lysenstøen and the newer arXiv papers I found give no value for this cell. 76 does not exceed the tabulated upper bound 170. The package's statements that I could check against the object and the live pages are true, the credits are complete, and the scope sentence claims nothing beyond what is established.

pass: true
