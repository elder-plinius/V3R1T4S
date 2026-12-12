# CRITERION verdict: constant-weight-codes, cell A(37,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Fri Dec 11 09:19:07 UTC 2026

## 1. Criterion clauses

Parameters: n=37, d=4 (even), w=5; claimed M=12518; mirror cell A(37,4,32).

- C1 explicit list of M vectors: the object file lists words explicitly.
- C2 distinct.
- C3 each of length n=37.
- C4 each of Hamming weight exactly w=5.
- C5 all pairwise distances >= d=4, d even.
- C6 M strictly greater than the live lower bound of A(37,4,5) and of the mirror cell A(37,4,32).
- C7 M strictly greater than any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
- C8 M <= tabulated upper bound; where the list prints none, the Johnson bound derived in the package is checked and flagged as not tabulated.

## 2. Own checker output

Own checker: C, uint64_t words, __builtin_popcountll, compiled with cc -O3, all pairs (no sampling), run at background priority. Input format: the object has one comment line starting with `#` (a description) and then 12518 lines; the checker skipped the `#` line (reported as one line of the wrong length, the only one) and parsed every other line as a 0/1 string of length 37, character i = coordinate i.

- lines of length 37: 12518; lines with a character other than 0/1: 0; empty lines: 0; the one other line is the `#` header
- words with weight != 5: 0 (all 12518 words have weight 5)
- duplicate words: 0 (sorted comparison)
- pairs checked: 78343903 (all 12518*12517/2)
- distance 4: 950228 pairs
- distance 6: 8871087 pairs
- distance 8: 32354890 pairs
- distance 10: 36167698 pairs
- minimum distance: 4
- sha256 of the object file: c04a86e4df406721b40a1fae3d1b8a9724422962521a049ee456f7231e16b7a7
- the number of pairs and the histogram equal the ones printed in the package's RECEIPTS.md and RUN_IT_YOURSELF.md.
- Smoke test of the package's own hunt3.c: built with `cc -O3 -march=native`, run `./hunt3 37 4 5 start.txt out.txt 30 1` at background priority from the hosted start code written as hex words (header line removed). It read the start code and ran: space 435897, 160 neighbours per word, start 12516, after fill 12516; final line: start 12516 best 12516 iters 210624. No out.txt was written (the program writes only when the code grew; no gain in 30 s is expected and is not a check of the claim). This only shows the tool builds and runs on the start code; it does not reproduce the object.

## 3. Live table

- fetched with one plain curl request of https://aeb.win.tue.nl/codes/Andw.html at 09:10:29Z on 2026-12-11 (before this verdict); size 132469 bytes
- sha256 of the page: a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d (identical to the sha256 in RECORD.md)
- header check with curl -I at 09:11:03Z: HTTP 200, last-modified Fri, 11 Dec 2026 00:39:47 GMT, etag "20575-66250edd796ac", content-length 132469 (all equal to RECORD.md). The Date header of the package's own fetch (08:50:00 GMT) could not be checked.
- cell found in the section h3 "Bounds on A(n,4,5)" (a list of longer codes; rows alternate between lengths n and values). Page source line 860:
  `<td><a href="cwc/d4/a37.4.5.12516H">12516<sup>Di</sup></td>`
- live lower bound 12516 (label Di); The list for this cell is a lower-bounds-only list: the live cell prints no upper bound. The package uses the Johnson bound 13186 and derives it in the-record-we-beat/RECORD.md; this is NOT a tabulated value.
- the same number occurs nowhere else in the page's cells; I found no cell or text for the mirror A(37,4,32) on the page (searched for the parameter triple and looked at the section's table), so there is no separate mirror value; mathematically it equals the same value.
- the cell in the package's RECORD.md (line number, text, lower bound, label, upper bound) equals what I extracted.
- the hosted start code https://aeb.win.tue.nl/codes/cwc/d4/a37.4.5.12516H was fetched at 09:11:27Z (sha256 0c9aee8447597bf56de987acdee009a9868555d8e8902d6b12e3ccf8b03291cb): first line `$BASE=16`, then 12516 distinct hex words, all of weight 5, minimum distance >= 4 under my checker. Overlap of the object with the hosted start code (hosted file read as hex words, bit i = coordinate i): 12203 shared words; README claims 12203.
Johnson derivation checked by hand: A(34,4,2)=17; floor(35*17/3)=198 (198.33); floor(36*198/4)=1782; floor(37*1782/5)=13186 (13186.8). Each step is the recursion A(n,d,w) <= floor(n/w * A(n-1,d,w-1)), a valid upper bound. 12518 <= 13186.

## 4. arXiv values

Fetched abstract pages and HTML versions of the following at about 09:12Z to 09:13Z on 2026-12-11.

- arXiv:2608.13906 (Echols, submitted 14 Aug 2026): Echols table 1 (parsed from the arXiv HTML version, 124 rows, matches the stated count of 124): no row for A(37,4,5) and none for the mirror cell A(37,4,32). The abstract's kissing-number remark concerns A(n,8,8) only.
- arXiv:2607.19550 (Lysenstoeen, submitted 21 Jul 2026): the abstract names the cells A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8); the HTML text lists parameter triples only for d=6 with n between 18 and 28; no value for A(37,4,5) or A(37,4,32).
- newer papers found by searching arXiv's API on title and abstract (constant-weight, "A(n,d,w)", Brouwer), sorted by date: arXiv:2610.24025 (eight A(n,6,w) cells with n in 24..29, abstract and tables read; not this cell), arXiv:2611.24958 (thirteen codes, table read; not this cell), arXiv:2603.00174 (24 cells, table read; not this cell). Others in the search results were not about binary constant weight lower bounds or were upper-bound papers (arXiv:2611.00173, A(19,6,8)) and were not read in full.
- Coverage: the search is by keywords on arXiv's API at the time of the fetch; I cannot exclude a paper that does not use these words or that appeared after 09:13Z. In what I read, no paper lists a value for A(37,4,5) that is >= 12518.

## 5. Statements in the package

README "What" paragraph (confirmed-scope sentence): says 12518 distinct words of length 37, weight 5, minimum distance 4, so also A(37,4,32) by complement, exceeding lower bound 12516 and not exceeding the bound 13186 of the cell as recorded in RECORD.md from the table fetched at 2026-12-11T08:50:00Z. Everything in it is confirmed by my checker and my table fetch (the live page I fetched is byte-identical to the recorded one). It makes no claim about arXiv or about priority, so it is not stronger than the evidence; the arXiv clause C7 is not documented in the package at all (no mention of the arXiv papers in README, RECORD.md or PREREG.md), I checked it myself above.
- margin: "a margin of 2 words" correct (12518 - 12516).
- sha256 prefix c04a86e4... matches the object; INDEX.csv: target_id constant-weight-codes, cell `A(37;4;5)` (semicolons as the CSV format requires), value 12518, table_value 12516, table_fetched_utc 2026-12-11T08:50:00Z, file path, sha256 all equal to the object and to RECORD.md.
- labels and names: Di label text matches the page's label list (checked in the page source).
- "Compared to" table: the live cell values match; the Last-Modified value matches; the row for the claimant's own site has no value to check.
- "Not claimed" list: all five bullets are true as far as I can see (no optimality claim, only this cell and its complement, not a new method, not byte-reproducible, not yet in the table: the live table still shows 12516).
- description of what the checker does (README "Check it yourself", RUN_IT_YOURSELF.md): check_cw.py was read; it checks alphabet, length, weight, distinctness and all pairs with a histogram, plus a second route by (t+1)-subsets of ones (t = w - d/2), plus a lower/upper bound comparison; the pair count and histogram quoted in the README equal mine. The planted-bug script is described accurately. I did not re-run the package's own scripts (they could write to the folder); the stated runtime is the package's own claim, not checked.
- construction paragraph: "12 slices (11 x 301 s + 1 x 300 s = 3611 s), sizes 12516 -> 12518 (slice 12-11 07:54, seed best)" (from the log); the slice count and total seconds in HOW_WE_FOUND_IT.md / COMMANDS.md equal the log (sums checked by hand). The statement "shares 12203 of its 12518 words with the start code" is correct (own computation above).
- Johnson wording: the "What" sentence says "the Johnson bound 13186 of the A(37,4,5) cell as recorded in RECORD.md from the table"; the table prints no upper bound for this list, which RECORD.md, the "Compared to" row ("13186 (Johnson)") and "Not claimed" state; accurate but could be read as if the table prints 13186. 13186 is a loose bound, not a tabulated value.
- Summary on the "What" paragraph: it is exactly as strong as the evidence I could check (table cell, object, upper bound); it does not claim anything about arXiv.

## Clause-by-clause result

| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 12518 words listed one per line (plus one `#` description line) |
| C2 distinct | yes | 0 duplicates (sorted comparison) |
| C3 length n | yes | all 12518 words have 37 characters |
| C4 weight w | yes | popcount = 5 for every word |
| C5 distance >= d, d even | yes | all 78343903 pairs checked; minimum distance 4; d=4 is even |
| C6 M > live lower bound (cell and mirror) | yes | 12518 > 12516 (live page, line 860); no separate mirror cell on the page |
| C7 M > arXiv values | yes | no value for the cell in 2608.13906, 2607.19550 or the newer papers read; coverage limited as stated in section 4 |
| C8 M <= upper bound | yes | 12518 <= 13186 (Johnson bound re-derived by me; NOT a tabulated value, the list prints none) |

pass: true
