# NOVELTY verdict: constant-weight-codes, cell A(27,8,8)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:38:29Z

## Claim under review

A(27,8,8) >= 780, object/A-27-8-8-780words.txt. Upper bound in the table: 1252.

## 0. Object sanity check (my own script, written from the definition before looking at verify-it-yourself/, which I did not read)

My scratch-folder script parses the object as 0/1 strings, checks length, weight, distinctness, and the minimum distance over all pairs:

```
sha256 cfad0332cf30e421753a4f94db1c322e0174440268568cf1762784619de0d5f5
lengths {27} M 780
min distance 8 pairs 303810
```

## 1. Live Brouwer table

One curl request at 2026-12-01T03:35:44Z (from `date -u`):

- HTTP status 200
- Date: Tue, 01 Dec 2026 03:35:45 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- Content-Length: 130741
- sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef (this matches the claimant's RECORD.md: the page has not changed since their fetch)

Cell, section "Bounds on A(n,8,w)", row 27, column w=8 (page line 1564):

```
<td><a href="cwc/d8/a27.8.8.778H">778</a><sup>Mea</sup>-1252</td>
```

Lower bound 778 (label Mea), upper bound 1252 (unmarked). The table lists only w <= n/2, so the mirror cell A(27,8,19) is not printed separately; by complement it equals this cell.

The reference for the label reads "Mea: Benjamin Meadows, A(30,12,9) ≥ 45 and more (emails, 2026-11-26,27,28)." Apart from that label, no note in the Comments section names A(27,8,8). The polishing notes cover (28,8) w=7,8,9,11 and others, and none of them gives a value for this cell.

Result: 780 > 778 and 780 <= 1252.

## 2. arXiv papers

- arXiv:2608.13906 (Echols). The abs page shows only v1, 14 Aug 2026. Table 1 has the row `| 27 | 8 | 8 | 769 | 775 | +6 |`. The linked repository williamechols/cwc-seeded-tabu-search (GitHub tree API, HTTP 200) contains `codes/27_8_8_775.txt`. Its value for this cell is 775 < 780. Table 2 (kissing numbers) and the corollary paragraph do not touch this cell.
- arXiv:2607.19550 (Lysenstoen). Only v1, 21 Jul 2026. The paper covers d=6 cells only (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)) and gives no value for A(27,8,8).
- Newer papers: I ran arXiv API searches over https (HTTP 200 each) for all:"constant weight codes", all:"constant-weight code", abs:"Brouwer's table", and abs:"constant-weight" AND abs:"lower bounds", sorted by date. The 2025-2026 papers that report constant-weight lower bounds are:
  - 2611.24958 (thirteen cyclic-orbit codes): the 13 rows are d=4 or d=6, so not this cell.
  - 2610.24025 (prescribed automorphisms): A(n,6,w) cells only.
  - 2611.03682 (kissing numbers): A(n,8,8) codes for n in 32-39 only.
  - 2603.00174 (Rosin): its tables have no 27/8/8 row. It predates Echols, whose "prior 769" is the table value after Rosin.
  - The other hits (upper bounds, Steiner systems, nonbinary codes) give no lower bounds for this cell.
- Papers citing Echols: the Semantic Scholar citations API answered HTTP 429. Per the rules I stopped for that URL. The arXiv searches above, which find every recent paper on this topic, are my substitute.
- Recent sources in the live table's reference list: Lin (A(n,8,8), 32 <= n <= 39) and Mea (the current 778) do not cover a value above 778 for this cell.

## 3. V3R1T4S repository

- TROPHY_CASE.md (raw main, HTTP 200): no A(27,8,8) entry. The nearby entries are A(27,8,10), A(27,8,11) and A(28,8,9/11/12/14).
- known-knowns/bigger-codes/INDEX.csv (raw main, HTTP 200): no A(27,8,8) row.
- Pull requests: the unauthenticated GitHub search API answered HTTP 403 (rate limit exceeded), and I stopped for that URL. I then used an authenticated read-only GitHub PR search. Queries for "27,8,8", "27, 8, 8", "27,8,19" and "constant-weight" in that repository found exactly one PR for this cell: #1261, closed, "[claim] constant-weight-codes: A(27,8,8) >= 778 (table 777)". That PR is the same contributor's earlier 778, which is now the table value. No open or closed PR claims 780 or more for this cell.

## 4. Derived codes from neighbouring hosted files

I downloaded each file once (HTTP 200 each) and checked weight, distinctness and minimum distance 8 for every code myself. The a28.8.8.1057H file uses a `$N=28` packed hex stream, which I parsed as 7-hex-digit words.

```
a26.8.8.763H: M=763 n=26 w=8 verified mindist=8
  lengthen (26,8,8)+0 column -> 763
a26.8.7.264H: M=264 n=26 w=7 verified mindist=8
  lengthen (26,8,7)+1 column -> 264
a28.8.8.1057H: M=1057 n=28 w=8 verified mindist=8
  shorten (28,8,8) keep 0 at best coordinate -> 760 coord 0
a28.8.9.1419H: M=1419 n=28 w=9 verified mindist=8
  shorten (28,8,9) keep 1 at best coordinate -> 466 coord 13
a27.8.8.778H: M=778 n=27 w=8 verified mindist=8
```

The complement (mirror) cells give the same numbers. Shortening (28,8,20) on 1s is the complement of shortening (28,8,8) on 0s, and shortening (28,8,19) on 0s is the complement of shortening (28,8,9) on 1s. The largest derived value is 763, and the hosted code for the cell itself has 778. Both are below 780.

## Problems found

None that affect novelty. Two lookups were refused and are reported above: the Semantic Scholar citation list (429) and the unauthenticated GitHub search API (403). The PR check was still completed through an authenticated read-only search.

## Reasoning

780 is strictly greater than the live table's lower bound 778. It is also greater than Echols' 775, Lysenstoen (no value), the newer 2025-2026 arXiv papers (no value for this cell), the V3R1T4S trophy case, index and PRs (at most 778), and every derived code from neighbouring hosted files (at most 763). It does not exceed the upper bound 1252.

pass: true
