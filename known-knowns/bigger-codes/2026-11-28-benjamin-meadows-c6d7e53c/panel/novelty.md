# NOVELTY verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:21:23Z

## Claim under review

object/A-26-6-11-12335words.txt, claimed A(26,6,11) >= 12335. `shasum -a 256` of the object: `c6d7e53c2bff689bc6ff644557b786d1c0d059da0c19cd435924f3a71e5457cf` (matches the claim).

My own check, written from the definition before (and without) reading verify-it-yourself/: a stdlib Python script in my scratch folder parses the 26-character 0/1 lines, asserts weight 11 for every word and distinctness, and computes the minimum distance over all pairs. Output: `M 12335 weight 11 all, distinct, min distance 6`. I did not read the claimant's checker at any point.

## 1. Live Brouwer table

One curl request to https://aeb.win.tue.nl/codes/Andw.html, started at 2026-11-28T17:55:14Z (from `date -u`).

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Sat, 28 Nov 2026 17:55:15 GMT |
| Last-Modified | Fri, 27 Nov 2026 22:15:29 GMT |
| ETag | "1fe2e-6614965db526b" |
| Content-Length | 130606 (body 130606 bytes) |
| sha256 of body | c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189 |

The page is byte-identical to the one in the-record-we-beat/RECORD.md (same sha256 and Last-Modified).

Cell, section "Bounds on A(n,6,w)", row 26, column w = 11:

```
<td><a href="cwc/d6/a26.6.11.12225H">12225</a><sup>Cha</sup>-42017<sup>Mo</sup></td>
```

Lower bound 12225, upper bound 42017. Row 26 ends at w = 13, so the table prints no separate mirror cell A(26,6,15); by complement it is the same cell. The hosted file a26.6.11.12225H, downloaded once, parses to 12225 distinct words of weight 11.

Notes on the page that name this cell:
- The reference for the label Mo: "B. Mounits, T. Etzion & S. Litsyn, New upper bounds on codes via association schemes and linear programming, Advances of Math. in Communications 1 (2007) 173-195, show ... A(26,6,11) ≤ 42017." This is the upper bound.
- The "polishing a nice group code" paragraph lists "A(26,6,11) ≥ 11660 (g)". This is below the cell value.
- The reference for the lower-bound label Cha: "Jiang Chang, A new upper bound for A(19,6,8), arXiv:2611.00173. New upper bounds for A(18,6,7), A(19,6,7), A(19,6,8), email 2026-11-05. Several upper and lower bounds, including A(64,10,6) = 128, email 2026-11-10." So the 12225 comes from Chang's email, not from the arXiv paper.

No other occurrence of "26,6,11" or "26,6,15" appears on the page.

## 2. arXiv papers

Fetched once each (abs page and arXiv HTML version, HTTP 200 for all):
- arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search", submitted 14 Aug 2026). I parsed Table 1 into 124 (n,d,w,prior,new,gain) entries (744 numeric tokens, none malformed). That matches the "124 improved cells" in the criterion. The d = 6 entries are (n,w) = (20,8), (21,5), (22,8), (30,6), (34,6), (35,6), (43,5), (44,5), (54,5), (55,5), (56,5), (58,5), (59,5). None is n = 26, and no text mention of A(26,6,11) or A(26,6,15) appears. The paper points to github.com/williamechols/cwc-seeded-tabu-search for its codes. Its file tree (one GitHub API request, 200, 140 paths, not truncated) has n = 26 files only for 26_10_13, 26_10_8, 26_8_11, 26_8_7 and 26_8_9. There is no 26_6 code.
- arXiv:2607.19550 (Lysenstoen, submitted 21 Jul 2026). Every A(n,d,w) it mentions has n ≤ 24, apart from a remark that A(25,6,8) through A(28,6,8) compositions fall below their table values. No value for this cell. Its code repository github.com/Chrislysen/solon answered 404 on the one API request, so I stopped for that URL. The paper text itself lists no value for the cell.
- arXiv:2611.00173 (Chang, submitted 30 Oct 2026): an upper bound for A(19,6,8) only. No value for this cell.

Newer papers: I ran two arXiv API searches sorted by submission date, `all:"constant weight codes"` and `all:"constant-weight code"` (HTTP 200, 92 results each). The 2025-2026 entries that concern lower bounds for binary constant-weight codes are:
- arXiv:2611.24958 ("Thirteen Improved Binary Constant-Weight Codes with Explicit Cyclic Orbit Certificates"). Table 1 has the cells (16,4,7), (20,4,5), (25,4,6), (29,4,5), (29,6,5), (36,4,5), (38,4,5), (39,4,5), (44,4,5), (54,4,5), (55,4,5), (60,4,5) and (62,4,5). Not this cell.
- arXiv:2610.24025 (prescribed-automorphism search). Its d = 6 values with n near 26 are for (26,6,9) and n = 27 cells, the largest being A(27,6,12) ≥ 24804. Nothing for (26,6,11) or (26,6,15).
- arXiv:2603.00174 (Rosin). No (26,6,11) or (26,6,15) entry.

The other 2025-2026 hits are about other problems: upper bounds, q-ary codes, Steiner systems, kissing numbers and insertion-deletion codes. The Semantic Scholar citations API for Echols answered 429 on its one request, so I stopped for that URL. The date-sorted arXiv search above is the substitute for the "papers citing Echols" check.

Recent sources named in the table's reference list: almost all are emails to Brouwer, and the 27 Nov 2026 page already includes them. The Zenodo and arXiv items among them are Gi (A(29,6,9) and A(29,6,10)), Ra (A(n,4,w)) and YZW (kissing numbers). None covers this cell.

## 3. V3R1T4S repository (main branch, raw.githubusercontent.com, HTTP 200 each)

- TROPHY_CASE.md (sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113), row 12: "A(26,6,11) ≥ 12222 (explicit code) | exceeds table lower bound 12206 by +16", fetched 2026-10-10.
- known-knowns/bigger-codes/INDEX.csv (sha256 e7ed745ea3299877231732acb040b97d5e7953c04ef7a76f228856d3b92e2ff7), line 6: "A(26,6,11)",26,6,11,12222,... The same claim of 12222.

Both are below 12335. The table's current 12225 already exceeds them.

Pull requests: the REST API request for pulls answered 403 with x-ratelimit-remaining 0, so I stopped for that URL. I then used the GitHub pull-request search page (one plain request per query, all HTTP 200):
- `is:pr "26,6,11"`: openCount 0, closedCount 0.
- `is:pr in:title constant-weight-codes`: totalCount 43 (13 open, 30 closed). I read both pages and collected 43 distinct titles. The cells they name include A(25,6,11) (8720 and 8734) and A(26,6,9) ≥ 5997. None names A(26,6,11) or A(26,6,15).
- `is:pr bigger-codes`: totalCount 24. None names this cell.
- `is:pr 26-6-11`: totalCount 78, loose token matches. The first page names no A(26,6,11) PR.

I found no existing or pending claim in the repository with a value of 12335 or more for this cell.

## 4. Codes derived from neighbouring hosted cells

I downloaded each hosted file once from aeb.win.tue.nl/codes/cwc/d6/ (HTTP 200 each). My stdlib script in my scratch folder parses each one and checks weights and distinctness. The orbit file i25.10a was expanded under its permutation group and checked in full for distance 6. In that file, point 0 of the permutations is the last character of a base word; with the other orientation the expansion has minimum distance 2.

| source code | Last-Modified | operation | size for (26,6,11) |
|---|---|---|---|
| a25.6.11.8733H (A(25,6,11) = 8733) | Tue, 10 Nov 2026 12:58:39 GMT | lengthen, append 0 | 8733 |
| i25.10a (A(25,6,10) = 6600, orbit) | Sat, 31 Mar 2018 10:19:40 GMT | lengthen, append 1 | 6600 |
| a27.6.11.19344H (A(27,6,11) = 19344) | Mon, 19 Oct 2026 08:22:42 GMT | shorten, keep 0, best coordinate | 11466 |
| a27.6.12.24804H (A(27,6,12) = 24804) | Thu, 15 Oct 2026 07:27:14 GMT | shorten, keep 1, best coordinate | 11024 |

Script output: `max derived: 11466`. Complements need no separate download. The mirror cells A(25,6,14), A(25,6,15), A(27,6,16) and A(27,6,15) are the complements of the codes above, so their derived values are the same numbers. The largest derived value, 11466, is below the table's 12225 and below M = 12335.

## Problems found

None with the claim. Three single requests could not be completed and were not retried:
- The Semantic Scholar citations API for Echols answered 429.
- The GitHub REST pulls API answered 403 because of the rate limit.
- The Lysenstoen code repository API answered 404.

Each has a substitute that the brief's methods allow: the date-sorted arXiv search, the GitHub pull-request search pages, and the paper text itself.

## Reasoning

M = 12335 is strictly greater than every value I found for this cell:
- the live table's lower bound, 12225;
- the 11660 group code noted on the page;
- the repository's earlier 12222;
- the largest code derivable from neighbouring hosted codes, 11466.

Echols, Lysenstoen and the newer arXiv papers I found list no value for (26,6,11) or (26,6,15). M does not exceed the tabulated upper bound 42017.

pass: true
