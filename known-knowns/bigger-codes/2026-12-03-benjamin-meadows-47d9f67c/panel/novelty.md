# NOVELTY verdict: constant-weight-codes, cell A(27,12,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-03T23:14:09Z

## Claim under review

object/A-27-12-11-58words.txt, M = 58, cell A(27,12,11) (mirror A(27,12,16)). sha256 of the object as read from the package: `47d9f67ca76dfe2551869533a17907e0d26864c9efb425b41e10b26af59871b6` (matches the brief).

My own size check, written from the definition (stdlib Python, in my scratch folder), run before and without reading verify-it-yourself/ (I never opened the claimant's checker):

```
header lines 1 words 58 distinct 58
weights [11]
min distance 12 pairs 1653
```

## 1. Brouwer's live table

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, started 2026-12-03T23:08:55Z.

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Thu, 03 Dec 2026 23:08:55 GMT |
| Last-Modified | Thu, 03 Dec 2026 01:01:20 GMT |
| ETag | "1ffbc-661b04c34d3ef" |
| Content-Length | 131004 |
| sha256 of body | 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7 |

Same Last-Modified, length and sha256 as the claimant's RECORD.md snapshot.

Cell, section "Bounds on A(n,12,w)", row 27, column 11 (raw HTML):

```
<td><a href="cwc/d12/i27.11">54</a><sup>c</sup>-90</td>
```

Lower bound 54, label c ("c: circulant, or code with cyclic group"), no author. Upper bound 90, unmarked; the page says "Unmarked upper bounds (for n ≤ 28) are taken from AVZ: Erik Agrell, Alexander Vardy & Kenneth Zeger". The table lists w ≤ n/2 only, so the mirror A(27,12,16) has no separate cell. The page has no note naming A(27,12,11) or A(27,12,16): a full-text search of the page for "27,12," finds only the Honkala et al. note on A(27,12,9) = 39, and the text after the d=12 table holds no remarks. The hosted file cwc/d12/i27.11 (HTTP 200, Last-Modified Sun, 11 Apr 2010) is a "$EXEC cycle" description with 2 representatives; I expanded it to 54 words, weight 11, minimum distance 12, which agrees with the cell. The directory listing of cwc/d12/ (HTTP 200) contains no other file for (27,12,11): entries matching 27.11 or 27.12.11 are only i27.11.

58 > 54 and 58 ≤ 90.

## 2. arXiv papers

- arXiv:2608.13906 (Echols), HTML v1: Table 1 parsed to 124 rows. The d=12 rows are (34,12,8), (35,12,8), (36,12,8), (37,12,8), (38,12,8), (56..59,12,8), (62,12,8), (29,12,10), (30,12,10), (31,12,10), (29,12,13), (30,12,13), (29,12,14). No (27,12,11) or (27,12,16). Its code repository github.com/williamechols/cwc-seeded-tabu-search (git tree via the GitHub API, HTTP 200, 140 paths, not truncated) has no 27_12_11 or 27_12_16 file.
- arXiv:2607.19550 (Lysenstoen): abstract and HTML are about A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) only; no d=12 value.
- arXiv searches sorted newest first: "constant weight codes" (92 results) and "constant-weight code" (92 results), first 50 of each read, and "constant weight binary codes" (8 results). The 2025-2026 papers that give lower bounds: 2611.24958 (Iskandar: 13 codes, all d=4 or d=6), 2610.24025 (Dzoba: d=6 only), 2611.03682 (Lin: A(n,8,8)), 2603.00174 (Rosin: 24 values; its only d=12 row is (30,12,9) 42 to 43; its repository Constructive-Codes/CWBC tree has 44 paths, none for (27,12,11) or (27,12,16)). The other 2025-2026 results are about upper bounds, other metrics or other topics.
- Papers citing Echols (Semantic Scholar citations API, HTTP 200): 2611.24958, 2611.03682, 2610.24025, 2609.35051 (kissing-number constructions). None gives a d=12, n=27 value.
- Recent sources the live table names (Bo, Hu, Ha, Car, Di, Mea and others, by e-mail): their codes are what the table now shows, and this cell still reads 54 c.

## 3. V3R1T4S repository

- TROPHY_CASE.md on main (raw.githubusercontent.com, HTTP 200, 100 lines, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113): no entry for A(27,12,11) or A(27,12,16). Its d=12 entries are upper-bound certificates for n=31, 32.
- known-knowns/bigger-codes/INDEX.csv on main (HTTP 200, 31 lines, sha256 e7ed745ea3299877231732acb040b97d5e7953c04ef7a76f228856d3b92e2ff7): no row for this cell. The rows for n=27 are (27,6,9), (27,8,10), (27,8,11).
- Pull requests: all 1283 PRs (state=all, 13 API pages of 100, each HTTP 200, PR numbers 1 to 1340). A regex for "27 12 11/16" with any separators, run over titles and bodies, finds nothing. The only d=12 claim titles near this cell are #1310 "A(26,12,11) >= 42 (table 41)" and #1279 "A(29,12,13) >= 154 (table 153)", both closed. Two GitHub issue searches restricted to PRs ("27,12,11" and "27-12-11") returned total_count 0.

No existing or pending claim on this cell there.

## 4. Derived codes from hosted neighbour files

I downloaded each file once from cwc/d12/ and expanded it myself. "$EXEC orbit" and "$EXEC cycle" files list generator permutations on 0-indexed coordinates, where coordinate 0 is the rightmost character of a representative. That reading reproduces every table size below; reading coordinate 0 as the leftmost character gives wrong sizes (64, 195, 693). "$BASE=16" files are one hex word per line. Every expanded code was checked for weight, distinctness and minimum distance 12.

| file | cell | HTTP | expanded size | min dist |
|---|---|---|---|---|
| a26.12.11.42H | (26,12,11) | 200 | 42 | 12 |
| i26.10 | (26,12,10) | 200 | 33 | 12 |
| i28.11 | (28,12,11) | 200 | 65 | 12 |
| i28.12 | (28,12,12) | 200 | 119 | 12 |
| i27.11 | (27,12,11) | 200 | 54 | 12 |
| a27.12.12.82 | (27,12,12) | 200 | 82 | 12 |
| i29.11 | (29,12,11) | 200 | 87 | 12 |
| a29.12.12.121H | (29,12,12) | 200 | 121 | 12 |
| a29.12.13.154H | (29,12,13) | 200 | 154 | 12 |

The table's links for (29,12,12) and (29,12,13) point to a29.12.12.121 and a29.12.13.154, and both returned HTTP 404 (not a challenge page). The directory listing shows the files as a29.12.12.121H and a29.12.13.154H, and I used those.

One step (best coordinate, every coordinate tried):

```
lengthen (26,12,11) append 0 -> 42
lengthen (26,12,10) append 1 -> 33
shorten (28,12,11) keep 0 at best coord -> 40
shorten (28,12,12) keep 1 at best coord -> 51
```

Complements give nothing new: shortening (28,12,16) (keep 0) and (28,12,17) (keep 1) are the same as the rows above.

Two steps (best ordered pair of coordinates, every pair tried):

```
27->26->27: (27,12,12) keep1 then append0: 37
(29,12,11) keep0,keep0: 36
(29,12,12) keep1,keep0: 46
(29,12,13) keep1,keep1: 35
```

The other two-step routes are bounded by the sizes of the hosted codes: lengthening (25,12,9), (25,12,10) or (25,12,11) twice gives at most 25, 28 or 36; (27,12,10) keep 0 then append 1 gives at most 39.

Largest derived value: 51 (shortening the 119-word (28,12,12) code). That is below 58, and it matches the 51 the contributor reported.

## 5. Extra scrutiny (margin 4)

- (a) Published constructions: the cell's lower bound is the 1990-era cyclic code (label c, 54 words, file dated 2010). The page notes for d=12 (Honkala, Hämäläinen and Kaikkonen on A(25,12,11), A(26,12,12), A(26,12,13), A(27,12,9)) do not cover this cell. The neighbouring bounds' sources (Nu, g, Ho, Mea, Hu, Bo, E) were covered through their hosted files in section 4. No Golay-code or design construction listed on the page gives this cell.
- (b) Recent arXiv: see section 2. No value for this cell.
- (c) Other online tables: Brouwer's page is the maintained successor of the BSSS 1990 table. The Smith-Hughes-Perkins table covers n > 28 only (title as cited in Echols' references). I found no other online table that lists this cell.
- (d) Derived-code closure (one and two steps, with complements): at most 51.

## Problems found

None for novelty. One side note that does not affect the verdict: two of the table's links for d=12 hosted codes (a29.12.12.121, a29.12.13.154) return 404, and the files are hosted with an "H" suffix.

## Reasoning

M = 58 is strictly greater than the live table's lower bound 54 for A(27,12,11), the mirror has no separate cell, and 58 does not exceed the upper bound 90. Echols, Lysenstoen and the newer 2025-2026 arXiv papers I found give no value for this cell, and the V3R1T4S repository has no claim on it. The best code I could derive from hosted neighbouring codes by one- or two-step lengthening, shortening and complement has 51 words. Every source I checked gives fewer than 58 words.

pass: true
