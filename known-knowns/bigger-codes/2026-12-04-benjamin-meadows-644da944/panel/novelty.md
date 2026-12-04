# NOVELTY verdict: constant-weight-codes, cell A(25,4,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T14:01:58Z

## Claim under review

A(25,4,6) >= 7891, object file object/A-25-4-6-7891words.txt, sha256 `644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d` (recomputed with `shasum -a 256`; matches the claim). The novelty question: is 7891 strictly larger than every published value for this cell and its mirror A(25,4,19), and not above the upper bound?

All my checks were written from the definition before I opened anything in verify-it-yourself/, and I did not run or read the claimant's checker. My own d = 4 check uses the fact that two distinct weight-w words are at distance 2 exactly when one comes from the other by moving one 1 to a 0 position: no word may have such a neighbour in the set. On the object it reports: `object: words 7891 distinct 7891 valid (25,4,6) code: True`.

## 1. Brouwer's table, fetched live

One `curl` request (default user agent), headers and body saved in my scratch folder.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| request started (UTC, `date -u`) | 2026-12-04T13:56:01Z |
| HTTP status | 200 |
| Date header | Fri, 04 Dec 2026 13:56:03 GMT |
| Last-Modified header | Thu, 03 Dec 2026 01:01:20 GMT |
| Content-Length header | 131004 (body 131004 bytes) |
| sha256 of body | 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7 |

The page is byte-identical to the one in the-record-we-beat/RECORD.md (same sha256, same Last-Modified, same ETag `"1ffbc-661b04c34d3ef"`).

The cell, line 648 of the page, section "Bounds on A(n,4,w)", row n = 25, column w = 6:

```
<td><a href="cwc/d4/a25.4.6.7800H">7800</a><sup>Ad</sup></td>
```

Lower bound 7800, label Ad, which the page's reference list resolves as "Ad: Peter Adel, email 2026-11-09 with 13 new codes." The d = 4 table runs only to w <= n/2 (columns 3 to 15), so the mirror cell A(25,4,19) is not printed separately; the same value applies. The d = 4 section says "For now, lower bounds only", so no upper bound is printed. The only places the page mentions this cell are line 648 above and a commented-out list (lines 312-313, `A(25,4,8) ≥ ...`, `A(25,4,10) ≥ ...`) that names other cells. No erratum or lost-code note names A(25,4,6).

Upper bound: I computed the Johnson bound from the table's exact value A(23,4,4) = 419 (shown with the optimality dot, label BJi). The output was `A(24,4,5)<= 2011 A(25,4,6)<= 8379`, so 7891 <= 8379 holds (`7891>7800: True 7891<=8379: True`).

History, from one Wayback Machine snapshot (2026-11-04 12:18:02, HTTP 200): the cell read `<td class="be">7787<sup>p</sup></td>` before the Ad update, and A(26,4,6) read `10010<sup>p</sup>` then as now.

## 2. Published papers

- arXiv:2608.13906 (Echols), HTML v1: Table 1 lists 124 cells with d in {6, 8, 10, 12} only (column tally: 13 rows d=6, 45 d=8, 46 d=10, 16 d=12, plus Table 2 for kissing-number shells). No d = 4 cell, so no value for A(25,4,6).
- arXiv:2607.19550 (Lysenstoen), abstract: four cells, A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8). No value for this cell.
- arXiv search, sorted newest first, for "constant weight codes" and for "constant-weight code" (both HTTP 200, 92 results each). I opened the abstracts of every 2025-2026 result that reports lower bounds:
  - arXiv:2611.24958 (Peter Rafat Adel Iskandar, 10 Nov 2026, v1 only), "Thirteen Improved Binary Constant-Weight Codes with Explicit Cyclic Orbit Certificates". Table 1 has the row `| 25 | 4 | 6 | 7,787 | 7,800 | | 1,560 | 8,379 |`: the prior value is 7787, the new value is 7800, and the reported upper bound is 8379. This is the published source of the table's Ad value. 7891 > 7800.
  - arXiv:2610.24025: d = 6 cells only. arXiv:2603.00174 (Rosin, label R): 6 <= d <= 18. arXiv:2611.03682: kissing numbers built from weight-8 codes with d = 8. arXiv:2611.00173: an upper bound for A(19,6,8). None gives a value for A(25,4,6).
- Recent sources named in the table's reference list that plausibly cover d = 4, n = 25:
  - Ra, Casey Race, Zenodo record 24544651 (2026-11-25): "Thirty-six improved lower bounds for ... A(n, 4, w), for 24 ≤ n ≤ 30 and 7 ≤ w ≤ 15". It excludes w = 6, so nothing for this cell.
  - Sta, Drake Stapleton, Zenodo record 24735862 (2026-12-01): its nine cells are A(25,4,12), A(26,4,12), A(27,4,10), A(27,4,12), A(27,4,13), A(28,4,9), A(28,4,10), A(28,4,12), A(28,4,13). None is A(25,4,6).
  - The other recent labels (Bo, Ha, Hu, Riy, Mea, and so on) are e-mails to the table's maintainer, so their values reach the public only through the table cell, which reads 7800 Ad.

Largest published value found for A(25,4,6) / A(25,4,19): 7800.

## 3. The bounty repository

- TROPHY_CASE.md and known-knowns/bigger-codes/INDEX.csv on main, fetched from raw.githubusercontent.com (both HTTP 200, 100 and 31 lines). INDEX.csv lists 30 cells, all with d in {6, 8}, and neither file contains any `A(n,4,w)` cell. No entry for A(25,4,6) or A(25,4,19).
- GitHub search API, PRs in the repository matching "A(25,4,6)" and "25,4,6": total_count 0 for both.
- Pull request list via the API, state=all, 100 per page, pages 1 to 13 (all HTTP 200): 1287 PRs, numbers 1 to 1344. Only three titles name a d = 4 cell (#1282 A(28,4,6), #1280 A(24,4,5), #1274 A(29,4,5), all closed). No title or body matches 25/4/6 or 25/4/19.

No existing or pending claim on this cell in the repository.

## 4. Derived codes from neighbouring cells

The relevant table cells: (24,4,6) = 7084 (optimal, hosted file i24.6, label g), (24,4,5) = 1926 (hosted a24.4.5.1926H, label Mea), (26,4,6) = 10010 (label p, no file linked), (26,4,7) = 27050 (label p, no file linked). Under complement these are the same cells as the mirror's neighbours: (24,4,19), (24,4,18), (26,4,20), (26,4,19).

Lengthening, from the hosted files (each downloaded once, HTTP 200):
- a24.4.5.1926H (sha256 d98acf1f...656a): `words 1926 valid (24,4,5) code: True`. Appending a 1 column gives `1926 valid (25,4,6): True`.
- i24.6 (sha256 424546c2...eaa9), three generators and three orbit representatives. Read with string position i as coordinate 23 - i, it expands to `[3036, 1012, 3036] 7084 True`. Read with position i as coordinate i, it gives 12144 words that are not a code, so the first reading is the right one. Appending a 0 column gives 7084.
- These are also upper limits: A(24,4,6) = 7084 is exact, and A(24,4,5) <= 2011. No lengthening can reach 7891.

Shortening the length-26 cells: neither cell links a code file, so I could not shorten actual files. I rebuilt the construction behind both labels from the class sizes in Brouwer's hosted partition archive (codes/partitions/part13.4, part13.5, part13.6, file part_a in each; HTTP 200). I ran each archive's sum-of-squares check for every partition. The 13+13 partition construction, keeping only odd weights in the first half, reproduces both table values exactly:

```
A(26,4,6) 13+13 partition construction: odd parity 10010 even parity 8912
A(26,4,7) 13+13 odd parity terms (1716, 'za') (17446, 'jp') (7722, 'yt') (166, 'zj') total 27050
```

How the pieces fit together. Weight 1 is 13 singleton classes. Weight 2 is 13 near one-factors of K13 with 6 edges each. Weight 3 is 11 Steiner triple systems STS(13); because 11 x 26 = C(13,3), every class must be a full STS, where each point lies on 6 triples. Weights 4 to 6 are the hosted classes.

From this structure, the best shortening of any code built this way:
- (26,4,6), keep words with 0 at one coordinate. The count is (1287 minus the weight-5 class paired with that coordinate) + 11 x 20 x 26 + C(12,5) = (1287 - smallest class) + 5720 + 792. That is at most 7798 for any 13-class partition, and at most 7787 with the hosted partitions (aty, smallest class 12). 7787 is exactly the pre-Ad table value labelled p.
- (26,4,7), keep words with 1 at one coordinate. A coordinate in the first half gives at most 7592; one in the second half gives at most 7799.

Largest derived value found: 7787 when computed from hosted partitions; 7799 as the upper limit for any shortening of a 13+13 partition code. All are below 7891.

Limits of this step: the cells (26,4,6) and (26,4,7) host no code file. My bound covers codes built by the construction that reproduces their table values exactly, which matches the p label and the old 7787 entry. It does not cover some other unhosted code of those sizes. Averaging gives 7700 for (26,4,6) and about 7283 for (26,4,7), and any code of those sizes must have some coordinate reaching at least that; the bound above, by contrast, is the most the reconstructed codes can give at any coordinate. The repository's success criterion does not require derived codes; it requires beating the table cell and the arXiv values, and those checks need no unhosted file.

## Problems found

None that affect novelty. One remark only: the claim package's README.md names the 7800 table value and the Ad label, but not the arXiv paper arXiv:2611.24958 that publishes that same 7800 value. The comparison is unaffected (7891 > 7800).

## Reasoning

The live table, fetched today and byte-identical to the claimant's snapshot, gives 7800 for A(25,4,6). The mirror cell is the same cell and is not printed separately. The only paper with a value for this cell is arXiv:2611.24958, which also gives 7800. Echols, Lysenstoen, the newer arXiv papers and the two recent Zenodo d = 4 records have no value for it. The bounty repository has no claim or PR on it. Lengthening the hosted neighbouring codes gives at most 7084. Shortening the reconstructed p codes for length 26 gives at most 7799, and 7787 with the hosted partitions. 7891 exceeds all of these, and it does not exceed the Johnson bound 8379. My own definition-based check confirms that the object is a 7891-word (25,4,6) code.

pass: true
