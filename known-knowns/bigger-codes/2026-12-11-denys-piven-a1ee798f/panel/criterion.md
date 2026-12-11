# CRITERION verdict: constant-weight-codes, cell A(31,8,8)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Fri Dec 11 09:19:07 UTC 2026

## 1. Criterion clauses

Parameters: n=31, d=8 (even), w=8; claimed M=1374; mirror cell A(31,8,23).

- C1 explicit list of M vectors: the object file lists words explicitly.
- C2 distinct.
- C3 each of length n=31.
- C4 each of Hamming weight exactly w=8.
- C5 all pairwise distances >= d=8, d even.
- C6 M strictly greater than the live lower bound of A(31,8,8) and of the mirror cell A(31,8,23).
- C7 M strictly greater than any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
- C8 M <= tabulated upper bound; where the list prints none, the Johnson bound derived in the package is checked and flagged as not tabulated.

## 2. Own checker output

Own checker: C, uint64_t words, __builtin_popcountll, compiled with cc -O3, all pairs (no sampling), run at background priority. Input format: the object has one comment line starting with `#` (a description) and then 1374 lines; the checker skipped the `#` line (reported as one line of the wrong length, the only one) and parsed every other line as a 0/1 string of length 31, character i = coordinate i.

- lines of length 31: 1374; lines with a character other than 0/1: 0; empty lines: 0; the one other line is the `#` header
- words with weight != 8: 0 (all 1374 words have weight 8)
- duplicate words: 0 (sorted comparison)
- pairs checked: 943251 (all 1374*1373/2)
- distance 8: 133368 pairs
- distance 10: 136623 pairs
- distance 12: 410147 pairs
- distance 14: 196706 pairs
- distance 16: 66407 pairs
- minimum distance: 8
- sha256 of the object file: a1ee798fd6a7f903b181234c2eec94b11ddca4ba785b6c4dea5fba5facdf8baf
- the number of pairs and the histogram equal the ones printed in the package's RECEIPTS.md and RUN_IT_YOURSELF.md.
- Smoke test of the package's own hunt3.c: built with `cc -O3 -march=native`, run `./hunt3 31 8 8 start.txt out.txt 30 1` at background priority from the hosted start code written as hex words (header line removed). It read the start code and ran: space 7888725, 106444 neighbours per word, start 1366, after fill 1366; final line: start 1366 best 1366 iters 1280. No out.txt was written (the program writes only when the code grew; no gain in 30 s is expected and is not a check of the claim). This only shows the tool builds and runs on the start code; it does not reproduce the object.

Lineage check (my own computation): I read the hosted A(32,8,8) code of 1713 words, took the coordinate with the fewest ones (coordinate 27, 388 ones), kept the words with a zero there and deleted that coordinate: 1325 words of length 31. 1059 of them occur in the object. This is consistent with the description in HOW_WE_FOUND_IT.md and COMMANDS.md that the first gain (1366 -> 1371, `seed short0`) started from a shortening of that code; the 0 shared words with the table's own A(31,8,8) code (checked above) is consistent with it too. The log lines for the slices match the README's sizes 1366 -> 1371 -> 1374. I could not check which seed a given slice used beyond the log text.

## 3. Live table

- fetched with one plain curl request of https://aeb.win.tue.nl/codes/Andw.html at 09:10:29Z on 2026-12-11 (before this verdict); size 132469 bytes
- sha256 of the page: a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d (identical to the sha256 in RECORD.md)
- header check with curl -I at 09:11:03Z: HTTP 200, last-modified Fri, 11 Dec 2026 00:39:47 GMT, etag "20575-66250edd796ac", content-length 132469 (all equal to RECORD.md). The Date header of the package's own fetch (08:50:00 GMT) could not be checked.
- cell found in the section h3 "Lower bounds for A(n,8,8) and kissing numbers" (a list of longer codes; rows alternate between lengths n and values). Page source line 2016:
  `<td><a href="cwc/d8/a31.8.8.1366H">1366</a><sup>Car</sup></td>`
- live lower bound 1366 (label Car); The list for this cell is a lower-bounds-only list: the live cell prints no upper bound. The package uses the Johnson bound 2638 and derives it in the-record-we-beat/RECORD.md; this is NOT a tabulated value.
- the same number occurs nowhere else in the page's cells; I found no cell or text for the mirror A(31,8,23) on the page (searched for the parameter triple and looked at the section's table), so there is no separate mirror value; mathematically it equals the same value.
- the cell in the package's RECORD.md (line number, text, lower bound, label, upper bound) equals what I extracted.
- the hosted start code https://aeb.win.tue.nl/codes/cwc/d8/a31.8.8.1366H was fetched at 09:11:27Z (sha256 e6a772feca088e6cac3eb9b7b928732b4916c1c681cc9ee53e8e12b10927795b): first line `$BASE=16`, then 1366 distinct hex words, all of weight 8, minimum distance >= 8 under my checker. Overlap of the object with the hosted start code (hosted file read as hex words, bit i = coordinate i): 0 shared words; README claims 0.
Johnson derivation checked by hand: A(m,8,4)=floor(m/4) (words of weight 4 at distance >= 8 are disjoint), so A(27,8,4)=6; floor(28*6/5)=33; floor(29*33/6)=159; floor(30*159/7)=681; floor(31*681/8)=2638 (2638.9). Each step is the recursion A(n,d,w) <= floor(n/w * A(n-1,d,w-1)), a valid upper bound. 1374 <= 2638.

## 4. arXiv values

Fetched abstract pages and HTML versions of the following at about 09:12Z to 09:13Z on 2026-12-11.

- arXiv:2608.13906 (Echols, submitted 14 Aug 2026): Echols table 1 (parsed from the arXiv HTML version, 124 rows, matches the stated count of 124): the row for this cell is `31 8 8 prior 1330 new 1352`. Echols' value 1352 < 1374, so the package is strictly above it. Mirror rows (weight 23) do not occur.
- arXiv:2607.19550 (Lysenstoeen, submitted 21 Jul 2026): the abstract names the cells A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8); the HTML text lists parameter triples only for d=6 with n between 18 and 28; no value for A(31,8,8) or A(31,8,23).
- newer papers found by searching arXiv's API on title and abstract (constant-weight, "A(n,d,w)", Brouwer), sorted by date: arXiv:2610.24025 (eight A(n,6,w) cells with n in 24..29, abstract and tables read; not this cell), arXiv:2611.24958 (thirteen codes, table read; not this cell), arXiv:2603.00174 (24 cells, table read; not this cell). Others in the search results were not about binary constant weight lower bounds or were upper-bound papers (arXiv:2611.00173, A(19,6,8)) and were not read in full.
- Coverage: the search is by keywords on arXiv's API at the time of the fetch; I cannot exclude a paper that does not use these words or that appeared after 09:13Z. In what I read, no paper lists a value for A(31,8,8) that is >= 1374.

## 5. Statements in the package

README "What" paragraph (confirmed-scope sentence): says 1374 distinct words of length 31, weight 8, minimum distance 8, so also A(31,8,23) by complement, exceeding lower bound 1366 and not exceeding the bound 2638 of the cell as recorded in RECORD.md from the table fetched at 2026-12-11T08:50:00Z. Everything in it is confirmed by my checker and my table fetch (the live page I fetched is byte-identical to the recorded one). It makes no claim about arXiv or about priority, so it is not stronger than the evidence; the arXiv clause C7 is not documented in the package at all (no mention of the arXiv papers in README, RECORD.md or PREREG.md), I checked it myself above.
- margin: "a margin of 8 words" correct (1374 - 1366).
- sha256 prefix a1ee798f... matches the object; INDEX.csv: target_id constant-weight-codes, cell `A(31;8;8)` (semicolons as the CSV format requires), value 1374, table_value 1366, table_fetched_utc 2026-12-11T08:50:00Z, file path, sha256 all equal to the object and to RECORD.md.
- labels and names: Car label text matches the page's label list (checked in the page source).
- "Compared to" table: the live cell values match; the Last-Modified value matches; the row for the claimant's own site has no value to check.
- "Not claimed" list: all five bullets are true as far as I can see (no optimality claim, only this cell and its complement, not a new method, not byte-reproducible, not yet in the table: the live table still shows 1366).
- description of what the checker does (README "Check it yourself", RUN_IT_YOURSELF.md): check_cw.py was read; it checks alphabet, length, weight, distinctness and all pairs with a histogram, plus a second route by (t+1)-subsets of ones (t = w - d/2), plus a lower/upper bound comparison; the pair count and histogram quoted in the README equal mine. The planted-bug script is described accurately. I did not re-run the package's own scripts (they could write to the folder); the stated runtime is the package's own claim, not checked.
- construction paragraph: "10 slices, 3092 s (sum of the log column checked), sizes 1366 -> 1371 (slice 12-11 02:07, seed short0) -> 1374 (slice 12-11 04:07, seed best)" (from the log); the slice count and total seconds in HOW_WE_FOUND_IT.md / COMMANDS.md equal the log (sums checked by hand). The statement "shares 0 of its 1374 words with the start code" is correct (own computation above).
- construction wording: the README sentence says the start code was the table's record code, then states that the first gain started from a code derived from a neighbouring cell. Both are in the README and match the log; the shared-word count of 0 is explained by this. Not an overstatement. One wording point: the "What" sentence says "the Johnson bound 2638 of the A(31,8,8) cell as recorded in RECORD.md from the table"; the table itself prints no upper bound, which RECORD.md and the "Compared to" row ("2638 (Johnson)") and "Not claimed" state; so the sentence is accurate but could be read as if the table prints 2638.
- timing note: the last log slice is stamped 10:51:08 local time (UTC+2), i.e. 08:51 UTC, a minute after the stated table fetch of 08:50:00Z; the log header does not say whether the stamp is the start or the end of a slice. Not material to the claim.
- Summary on the "What" paragraph: it is exactly as strong as the evidence I could check (table cell, object, upper bound); it does not claim anything about arXiv.

## Clause-by-clause result

| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 1374 words listed one per line (plus one `#` description line) |
| C2 distinct | yes | 0 duplicates (sorted comparison) |
| C3 length n | yes | all 1374 words have 31 characters |
| C4 weight w | yes | popcount = 8 for every word |
| C5 distance >= d, d even | yes | all 943251 pairs checked; minimum distance 8; d=8 is even |
| C6 M > live lower bound (cell and mirror) | yes | 1374 > 1366 (live page, line 2016); no separate mirror cell on the page |
| C7 M > arXiv values | yes | Echols value 1352 < 1374; Lysenstoeen and newer papers read list no value for the cell |
| C8 M <= upper bound | yes | 1374 <= 2638 (Johnson bound re-derived by me; NOT a tabulated value, the list prints none) |

pass: true
