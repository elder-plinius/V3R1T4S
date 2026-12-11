# NOVELTY verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-03T23:11:57Z

## Claim under review

A(27,8,12) >= 3400, object object/A-27-8-12-3400words.txt. I wrote my own checks in my scratch folder from the definition and did not read or run the claimant's checker (verify-it-yourself/).

Object, my own check (Python standard library, all pairs):

```
ffb0a04d55035376ded02fbfb2ece5c43f272883db8856d0f5864415ebb87d53  object/A-27-8-12-3400words.txt
header lines 1 words 3400 distinct 3400 weights [12]
mindist 8
```

So M = 3400, and the sha256 matches the one in the brief.

## 1. Brouwer's live table

One curl request at 2026-12-03T23:08:52Z to https://aeb.win.tue.nl/codes/Andw.html:

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Thu, 03 Dec 2026 23:08:52 GMT |
| Last-Modified | Thu, 03 Dec 2026 01:01:20 GMT |
| Content-Length | 131004 |
| sha256 | 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7 |

The sha256 matches the copy recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant fetched it.

The cell, from section "Bounds on A(n,8,w)", row 27, column w=12:

```
<td><a href="cwc/d8/a27.8.12.3393H">3393</a><sup>Mea</sup>-10460<sup>KT</sup></td>
```

Lower bound 3393 (label Mea), upper bound 10460 (label KT). The table prints only w <= n/2, so the mirror cell A(27,8,15) has no entry of its own. A grep for "27,8,12", "27,8,15", "a27.8.12" and "a27.8.15" finds no other line on the page: no comment or note names this cell. The Mea reference on the page reads "Benjamin Meadows, A(30,12,9) >= 45 and much more (emails, 2026-11-26,27,28, 2026-12-01)", which means the current lower bound is the claimant's own earlier code. 3400 > 3393 and 3400 <= 10460.

## 2. arXiv papers

- arXiv:2608.13906 (Echols): the HTML table has the row `27 8 12 3335 3337 +2`. The paper's repository (github.com/williamechols/cwc-seeded-tabu-search, one git-tree API request, 140 entries, not truncated) holds only `codes/27_8_12_3337.txt` for this cell. The value is 3337, below 3400.
- arXiv:2607.19550 (Lysenstoen): the HTML text never mentions A(27,8,...). No value for this cell.
- Newer papers: one arXiv API query (abstract or title phrase "constant weight codes" / "constant-weight code", sorted by submission date, 60 results) returned these 2026 papers on lower bounds:
  - arXiv:2611.24958 (thirteen improved codes, cyclic orbit certificates): its Table 1 has d=4 and d=6 cells only.
  - arXiv:2610.24025 (Dzoba, prescribed-automorphism search): the A(n,d,w) cells in its formulas are d=6 cells plus A(28,8,6) and A(29,8,8), and A(27,8,...) does not appear.
  - arXiv:2611.00173 is an upper-bound paper for A(19,6,8) and does not apply here.
  - None of these lists a value for A(27,8,12).
- Most recent sources in the table's reference list are e-mails to Brouwer, and their results are in the table itself. The only labelled source for this cell is Mea.

## 3. V3R1T4S repository

- TROPHY_CASE.md on main (HTTP 200): only A(27,8,10) and A(27,8,11) appear. A(27,8,12) and A(27,8,15) do not.
- known-knowns/bigger-codes/INDEX.csv on main (HTTP 200, 31 lines): no row for A(27,8,12) or A(27,8,15).
- The pulls API (state=all, first page of 100, PRs 1239 to 1340), GitHub issue search for "27,8,12" (2 hits) and for "27,8,15" (the same 2 hits) found:
  - PR 1281 "[claim] constant-weight-codes: A(27,8,12) >= 3393 (table 3387)": closed, not merged.
  - PR 1262 "[claim] constant-weight-codes: A(27,8,12) >= 3387 (table 3374)": closed, not merged.
  - Both values are below 3400, and no open or merged claim for this cell exists. A third search with the phrase "A(27,8" returned 0 hits, which I read as a search-syntax miss, not as evidence either way. The two phrase searches cover PRs older than 1239.

## 4. Derived codes from hosted neighbour codes

I downloaded each file once from https://aeb.win.tue.nl/codes/cwc/d8/ (all HTTP 200). Each was decoded and checked in full: weights, distinctness and all-pair minimum distance. Then I took the best coordinate.

| source file | sha256 (prefix) | checked size, min distance | operation | size for (27,8,12) |
|---|---|---|---|---|
| a26.8.12.3074H | 7c90614a | 3074, d=8 | lengthen with a 0 column | 3074 |
| a26.8.11.2049H | 085418ac | 2049, d=8 | lengthen with a 1 column | 2049 |
| a28.8.12.4962H | d228596a | 4962, d=8 | shorten, keep 0 at best coordinate | 2847 |
| i28.13 (orbit file, 70 base words, 2 generators, group order 192) | c7ef6796 | 6848, d=8 | shorten, keep 1 at best coordinate | 3196 |

The table does not print the mirror cells (26,8,14), (26,8,15), (28,8,15) and (28,8,16) separately. Their complements are the same four codes, so they give the same numbers. In the orbit file, the generators' points index bits from the right. Read that way, the file expands to the tabulated 6848 words with distance 8. Read from the left, it gives 11640 words with distance 2, so the right-to-left reading is the correct one. The largest derived value is 3196, below 3400.

## Problems found

None for novelty. A note on context only: the table's current lower bound 3393 and the hosted 3387 start code come from the same contributor and the same chain of runs. Two earlier claims by that contributor in the repository (PRs 1262 and 1281) were closed without merge. Neither changes the comparison: 3400 is larger than every value found.

## Reasoning

M = 3400 is strictly greater than every value I found:
- the live table's lower bound, 3393
- Echols, 3337
- Lysenstoen: no value
- newer arXiv papers: no value
- the V3R1T4S repository: 3393 and 3387 at most, both in closed, unmerged PRs
- codes derived from neighbour cells: 3196 at most

M does not exceed the upper bound 10460.

pass: true
