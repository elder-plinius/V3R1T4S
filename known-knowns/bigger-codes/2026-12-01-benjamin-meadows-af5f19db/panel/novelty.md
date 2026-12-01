# NOVELTY verdict: constant-weight-codes, cell A(26,12,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:39:24Z

## Claim under review

A(26,12,11) >= 42, object file object/A-26-12-11-42words.txt. Before reading verify-it-yourself/ (which I did not open at all) I checked the object with my own standard-library script, written from the definition:

```
af5f19dbddadfe6d030a47e7d43f4f9a1551e58a3233c44f7d54b60dfea3ce6e  object/A-26-12-11-42words.txt
words 42 distinct 42 lengths [26] alphabet ['0', '1'] weights [11] mindist 12
```

So M = 42.

## 1. Live Brouwer table

One plain curl request, started at 2026-12-01T03:35:44Z (from `date -u`):

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| HTTP status | 200 |
| Date | Tue, 01 Dec 2026 03:35:45 GMT |
| Last-Modified | Mon, 30 Nov 2026 16:59:23 GMT |
| ETag | "1feb5-6618154ef9d4e" |
| Content-Length | 130741 (130741 bytes on disk) |
| sha256 | eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef |

This is byte-for-byte the same page the claimant recorded in the-record-we-beat/RECORD.md (same sha256, Last-Modified and ETag).

The cell, under "Bounds on A(n,12,w)", row n = 26, column w = 11:

```
<td><span class="nw"><a href="cwc/d12/i26.11">41</a><sup>g</sup></span>-66<sup>S</sup></td>
```

- Lower bound 41, label g ("code with specified group of automorphisms"). The yellow `span.nw` marks a lower bound "first given here" (the page says that for n <= 28 such bounds have a yellow background). No author is named for this cell.
- Upper bound 66, label S (Schrijver, IEEE Trans. Inform. Theory 51 (2005) 2859-2866).
- The table lists only w <= n/2 for d = 12, so the mirror cell A(26,12,15) is not printed separately. It is the same cell by complement.
- A grep of the page for "26,12,11" and "26,12,15" finds no note naming the cell. The only d=12, n=26 references are Ho (A(26,12,12) >= 54, A(26,12,13) >= 58), the BSSS erratum about those same two cells, and a contributor entry for A(26,12,10) >= 33. None of them concern w = 11.
- Check of the hosted record code cwc/d12/i26.11: my orbit expansion needs coordinates counted from the right. With that convention it gives 41 words of weight 11 with minimum distance 12 (orbit sizes 5x8 + 1). That matches the printed 41.

42 > 41 and 42 <= 66.

## 2. arXiv papers

- arXiv:2608.13906 (Echols, v1). Table 1 of the HTML version lists all 124 cells. Its d = 12 entries are (34..38,12,8), (56..59,12,8), (62,12,8), (29..31,12,10), (29..30,12,13) and (29,12,14). There is no (26,12,11) and no (26,12,15). The only corollaries in the text are for (29,8,6) and (47,8,6).
- arXiv:2607.19550 (Lysenstoen, v1). It covers only d = 6 cells, (23,6,10), (23,6,11), (24,6,8) and (24,6,10), plus A(32,8,8) through the table entry. Its ancillary files are four d = 6 codes. No value for this cell.
- arXiv search, sorted newest first, for "constant weight codes" (92 results), "constant-weight code" (92 results) and "constant weight binary codes lower bounds" (31 results). The 2025-2026 hits that give lower bounds for binary constant-weight codes are these:
  - 2611.24958: 13 codes, all d = 4 or d = 6 according to its ancillary file list.
  - 2610.24025: d = 6 cells only.
  - 2611.03682: weight 8, distance 8 codes for kissing numbers.
  - 2603.00174 (Rosin): Table 1 has 24 cells; its only d = 12 cell is (30,12,9).
  - 2611.00173: an upper bound for A(19,6,8).
  - None of them gives a value for (26,12,11) or (26,12,15).
- Papers citing Echols: one Semantic Scholar API request returned HTTP 200 with four citing papers: 2611.24958, 2611.03682, 2610.24025 and 2609.35051. 2609.35051 (YZW, kissing numbers) is about kissing configurations. No table cell carries the label YZW (grep count 0). None of the four gives a value for this cell.
- The newer sources named in the table's reference list are mostly e-mails. None of them is cited at this cell, whose only label is g. Race's Zenodo record covers A(n,4,w) only.

## 3. V3R1T4S repository

- raw TROPHY_CASE.md (HTTP 200, 100 lines) and known-knowns/bigger-codes/INDEX.csv (HTTP 200, 31 lines) on main: neither contains "26,12,11" or "26,12,15". The only d = 12 entries are Delsarte upper bounds for n = 31, 32.
- Pull requests: the unauthenticated GitHub search API answered HTTP 403 (rate limit) to all three queries. As the rules require, I did not retry those URLs. I ran the same searches once each through the read-only GitHub search tool:
  - "26,12,11": total_count 0.
  - "26,12,15": total_count 0.
  - "A(n,12" OR "d=12" OR "constant-weight": 110 results, all of whose titles I read. The d = 12 constant-weight PRs are #1279 A(29,12,13) >= 154, #1254 A(30,12,9) >= 45, and Delsarte upper bounds #454 and #456 for (35,12,12) and (36,12,12). None names A(26,12,11) or A(26,12,15).

No existing or pending claim for this cell was found in the repository.

## 4. Derived codes from neighbouring hosted files

I downloaded each file once (all HTTP 200), expanded it, checked that it is a valid code, and then lengthened or shortened it at the best coordinate:

| hosted file (table size) | expanded size, weight, min distance | operation | size for (26,12,11) |
|---|---|---|---|
| cwc/d12/i25.11 (36) | 36, w 11, d 12 | lengthen, append 0 | 36 |
| cwc/d12/i25.10 (28) | 28, w 10, d 12 | lengthen, append 1 | 28 |
| cwc/d12/i27.11 (54) | 54, w 11, d 12 | shorten, keep 0s, best coordinate 26 | 32 |
| cwc/d12/a27.12.12.82 (82) | 82, w 12, d 12 | shorten, keep 1s, best coordinate 26 | 37 |

The per-coordinate count of 1s in a27.12.12.82 is 36 at coordinates 0-14 and 37 at coordinates 15-26. The mirror-side neighbours, (25,12,14), (25,12,15), (27,12,15) and (27,12,16), are complements of the same four codes and give the same numbers. The largest derived value is 37, which is less than 42 and less than the table's 41.

sha256 of the downloaded files: a27.12.12.82 12c5fbf3...f422ff (the same file the claimant cites), i25.10 f994a01f...bd2db130, i25.11 0e328b9a...2e4616f, i27.11 6d15527a...51ae90, i26.11 e5b12375...ec24d92.

## Problems found

None that affect novelty. One process note: the GitHub REST search API returned 403 (rate limit) to unauthenticated requests. I ran the PR search once through the read-only GitHub search tool and did not retry the refused URLs.

## Reasoning

M = 42 is greater than the live table's lower bound 41 for A(26,12,11) = A(26,12,15). It does not exceed the upper bound 66. No arXiv paper I found (Echols, Lysenstoen, Rosin, the 2025-2026 constant-weight papers, or the papers citing Echols) lists a value for this cell. The V3R1T4S repository has no claim on it. The best code that the neighbouring hosted files imply has 37 words. The size 42 is new.

pass: true
