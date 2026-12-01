# NOVELTY verdict: constant-weight-codes, cell A(22,10,9)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:39:46Z

## Claim under review

object/A-22-10-9-36words.txt, sha256 `1ead74a1c88317056bc9753e71dd47c57b2c61f5ddb74beb8fbe490b86db54bc` (recomputed with `shasum -a 256`, matches). M = 36 for A(22,10,9), equivalently A(22,10,13).

My own check of the object, written from the definition in my scratch folder (derive.py) before reading anything in verify-it-yourself/ (I did not open the claimant's checker at all): 36 rows of 22 characters over {0,1}, all weight 9, 36 distinct, minimum distance over all 630 pairs = 10.

```
object: size=36 distinct=36 min_distance=10 pairs=630
```

## 1. Brouwer's live table

One plain curl request, run at `2026-12-01T03:35:44Z` (output of `date -u` just before the request).

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| HTTP status | 200 |
| Date | Tue, 01 Dec 2026 03:35:45 GMT |
| Last-Modified | Mon, 30 Nov 2026 16:59:23 GMT |
| ETag | "1feb5-6618154ef9d4e" |
| Content-Length | 130741 (body on disk 130741 bytes) |
| sha256 of body | eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef |

This is the same page version (same Last-Modified, ETag and sha256) as the claimant's snapshot in the-record-we-beat/RECORD.md.

The cell, section "Bounds on A(n,10,w)", row n = 22, column w = 9 (page line 2210):

```
<td><a href="cwc/d10/i22.9">35</a><sup>c</sup>-51</td>
```

Lower bound 35, label c ("c: circulant, or code with cyclic group." in the Constructions legend), upper bound 51 with no label. The d=10 table only has columns w = 6..16 with w <= n/2, so for n = 22 the mirror cell A(22,10,13) is not printed separately; it is the same cell by complement symmetry. No note on the page names A(22,10,9) or A(22,10,13): `grep` for `22,10,9`, `22,10,13` and `i22.9` finds only the cell itself (and the unrelated d=12 cell i22.9). The only `A(22,10,` text on the page is in the [Nu] reference, about A(22,10,10) >= 46.

The hosted file cwc/d10/i22.9 expands (cyclic format, `$EXEC cycle 7`) to 35 words, weight 9, minimum distance 10, which agrees with the cell.

36 > 35 and 36 <= 51.

## 2. arXiv papers

- arXiv:2608.13906 (Echols, v1, 14 Aug 2026). Its Table 1 of 124 new bounds has these d = 10 rows: (34..63,10,7), (24..52,10,8), (32,10,9), (30,10,11), (25,10,12), (26,10,13), (27,10,13), (28,10,14), (31,10,14). There is no (22,10,9) or (22,10,13) row. Its code repository github.com/williamechols/cwc-seeded-tabu-search (git tree via the GitHub API, HTTP 200, 140 paths, not truncated): the only path containing both "22" and "10" is codes/59_10_7_622.txt. No file for this cell.
- arXiv:2607.19550 (Lysenstøen, 21 Jul 2026). Its results are A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) and a later A(32,8,8). No d = 10 value, nothing for this cell.
- arXiv search (export.arxiv.org API, HTTP 200 for each query): `all:"constant weight codes"`, `all:"constant-weight code"`, `abs:"constant-weight codes"`, `all:"constant weight binary"`, sorted by submission date. 2025-2026 papers that present constant-weight lower bounds, each read:
  - arXiv:2611.24958 (Adel Iskandar, 10 Nov 2026): 13 cells, all d = 4 or (29,6,5). Not this cell.
  - arXiv:2610.24025 (Dzoba, 16 Oct 2026): all its listed values are 1060 or larger, so none of them can be for this cell, whose upper bound is 51.
  - arXiv:2611.03682 (kissing numbers, A(n,8,8) for n = 32..39): not this cell.
  - arXiv:2603.00174 (Rosin, Feb 2026): Table 1 (24 improved bounds) has no (22,10,9) row; its d = 10 rows are (22,10,8) 25, (25,10,8) 50 and (28,10,7) 38. Its Table 2 lists (22,10,9) s = 35 as a "Dev" instance (known to exist), and its Table 3 lists (22,10,9) s = 36 as an "Open" instance, a target the paper's runs tried. The paper does not report reaching it. Its repository github.com/Constructive-Codes/CWBC (git tree, HTTP 200, 44 paths) has codes/code-22-10-8-25.txt but no 22-10-9 file. So that paper treats 36 for this cell as an open target, which supports novelty.
  - arXiv:2611.00173 (an upper bound for A(19,6,8)), arXiv:2610.10973 (asymptotic G-invariant packings), arXiv:2609.35051 (kissing numbers): no value for this cell.
- Papers citing Echols (Semantic Scholar API, HTTP 200): 2611.24958, 2611.03682, 2610.24025, 2609.35051. All covered above.
- Sources named as recent in the live table's reference list are e-mail submissions (Ad, Bo, Can, Di, Hu, Mea, Pl, Riy, Wu and others) and the arXiv/Zenodo items above. Any value from an e-mail submission would already show in the cell. The cell still reads 35 [c].

## 3. V3R1T4S repository

- raw.githubusercontent.com .../main/TROPHY_CASE.md: HTTP 200, 31306 bytes, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113. No `A(22,` entry, no 22,10,9 / 22,10,13 / 22-10-9.
- .../main/known-knowns/bigger-codes/INDEX.csv: HTTP 200, 7579 bytes, sha256 e7ed745ea3299877231732acb040b97d5e7953c04ef7a76f228856d3b92e2ff7. No n = 22 row.
- Pull requests, GitHub REST list (`state=all`, 100 per page): pages 1-8 returned HTTP 200, 800 PRs, numbers 461-1307, oldest created 2026-10-18T19:50:56Z. No title names this cell, and no body contains `A(22,10,9)` or `A(22,10,13)`. Page 9 returned HTTP 403 (unauthenticated API rate limit). I stopped there as the review rules require, so pages 9-13 (PRs below #461) were not listed through the API.
- To cover those older PRs, I ran GitHub search: the search API for `"A(22,10,9)"` in PRs gave HTTP 200, total_count 0. A second search API query gave HTTP 403 (rate limit), and I stopped for it. The github.com pulls search page (all states) answered HTTP 200 with "No pull requests matched your search" for `"22,10,9"`, `"22,10,13"` and `"22-10-9"`. A control query, `constant-weight`, returned 25 PR links, so the search was working.

I found no existing or pending claim on this cell in that repository.

## 4. Codes derived from neighbouring cells

Each hosted file was downloaded once from https://aeb.win.tue.nl/codes/cwc/d10/ (HTTP 200 each), expanded (plain, hex, or cyclic `$EXEC cycle` format) and checked: weight, distinctness and minimum distance 10. Each expanded size matches the table cell, which shows the parsing is right.

```
a21.10.9.27: format=plain n=21 w=9 size=27 min_distance=10
i21.8: format=cycle n=21 w=8 size=21 min_distance=10
i23.9: format=cycle n=23 w=9 size=45 min_distance=10
a23.10.10.56H: format=hex n=23 w=10 size=56 min_distance=10
i22.9: format=cycle n=22 w=9 size=35 min_distance=10
derived A(22,10,9) >= 27: lengthen a21.10.9.27 by a 0 column
derived A(22,10,9) >= 21: lengthen i21.8 by a 1 column
derived A(22,10,9) >= 28: shorten i23.9 on a 0-coordinate (best of 23; per-coordinate counts [21, 28])
derived A(22,10,9) >= 30: shorten a23.10.10.56H on a 1-coordinate (best of 23; per-coordinate counts [20, 22, 23, 24, 25, 26, 30])
max derived: 30
```

The table cells used: (21,10,9) = 27-35, (21,10,8) = 21 [c], (23,10,9) = 45 [c]-78, (23,10,10) = 56 [Di]-116 (file Last-Modified Thu, 26 Nov 2026 20:15:24 GMT). Complements need no separate files: the mirror neighbours (21,10,13), (21,10,12), (23,10,14) and (23,10,13) are the complements of the cells above and give the same numbers. The largest derived value is 30, below both the table's 35 and M = 36.

## Problems found

None that affect the verdict. One coverage limit: the GitHub REST PR listing stopped at page 9 of 13 on a rate-limit 403. Three separate github.com pull-search queries and one search-API query (all HTTP 200, zero matches, with a working control query) cover the unlisted older PRs.

## Reasoning

The live table (Last-Modified 30 Nov 2026) gives 35-51 for A(22,10,9) = A(22,10,13). Echols and Lysenstøen give no value for this cell. No newer arXiv paper I found lists a value for it. Rosin (arXiv:2603.00174) lists 36 for this cell as an unsolved open target. The V3R1T4S repository has no claim on it. Codes derived from the hosted neighbouring codes reach at most 30. M = 36 is strictly greater than every published value I found and does not exceed the upper bound 51.

pass: true
