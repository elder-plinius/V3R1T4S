# CRITERION verdict: constant-weight-codes, cell A(30,6,6)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Fri Dec 11 09:19:07 UTC 2026

## 1. Criterion clauses

Parameters: n=30, d=6 (even), w=6; claimed M=1321; mirror cell A(30,6,24).

- C1 explicit list of M vectors: the object file lists words explicitly.
- C2 distinct.
- C3 each of length n=30.
- C4 each of Hamming weight exactly w=6.
- C5 all pairwise distances >= d=6, d even.
- C6 M strictly greater than the live lower bound of A(30,6,6) and of the mirror cell A(30,6,24).
- C7 M strictly greater than any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
- C8 M <= tabulated upper bound; where the list prints none, the Johnson bound derived in the package is checked and flagged as not tabulated.

## 2. Own checker output

Own checker: C, uint64_t words, __builtin_popcountll, compiled with cc -O3, all pairs (no sampling), run at background priority. Input format: the object has one comment line starting with `#` (a description) and then 1321 lines; the checker skipped the `#` line (reported as one line of the wrong length, the only one) and parsed every other line as a 0/1 string of length 30, character i = coordinate i.

- lines of length 30: 1321; lines with a character other than 0/1: 0; empty lines: 0; the one other line is the `#` header
- words with weight != 6: 0 (all 1321 words have weight 6)
- duplicate words: 0 (sorted comparison)
- pairs checked: 871860 (all 1321*1320/2)
- distance 6: 78635 pairs
- distance 8: 218572 pairs
- distance 10: 382102 pairs
- distance 12: 192551 pairs
- minimum distance: 6
- sha256 of the object file: a0c5fa6db1b9e16876fec3dc03b7ecbf6a532c93f38daaa7b0a14f4cbf615e05
- the number of pairs and the histogram equal the ones printed in the package's RECEIPTS.md and RUN_IT_YOURSELF.md.
- Smoke test of the package's own hunt3.c: built with `cc -O3 -march=native`, run `./hunt3 30 6 6 start.txt out.txt 30 1` at background priority from the hosted start code written as hex words (header line removed). It read the start code and ran: space 593775, 4284 neighbours per word, start 1319, after fill 1319; final line: start 1319 best 1319 iters 27840. No out.txt was written (the program writes only when the code grew; no gain in 30 s is expected and is not a check of the claim). This only shows the tool builds and runs on the start code; it does not reproduce the object.

## 3. Live table

- fetched with one plain curl request of https://aeb.win.tue.nl/codes/Andw.html at 09:10:29Z on 2026-12-11 (before this verdict); size 132469 bytes
- sha256 of the page: a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d (identical to the sha256 in RECORD.md)
- header check with curl -I at 09:11:03Z: HTTP 200, last-modified Fri, 11 Dec 2026 00:39:47 GMT, etag "20575-66250edd796ac", content-length 132469 (all equal to RECORD.md). The Date header of the package's own fetch (08:50:00 GMT) could not be checked.
- cell found in the section h3 "Values of A(n,6,6)" (a list of longer codes; rows alternate between lengths n and values). Page source line 1363:
  `<td><a href="cwc/d6/a30.6.6.1319H">1319</a><sup>Car</sup>-1820</td>`
- live lower bound 1319 (label Car); Tabulated upper bound 1820 (printed in the cell, unlabelled).
- the same number occurs nowhere else in the page's cells; I found no cell or text for the mirror A(30,6,24) on the page (searched for the parameter triple and looked at the section's table), so there is no separate mirror value; mathematically it equals the same value.
- the cell in the package's RECORD.md (line number, text, lower bound, label, upper bound) equals what I extracted.
- the hosted start code https://aeb.win.tue.nl/codes/cwc/d6/a30.6.6.1319H was fetched at 09:11:27Z (sha256 11c451ea30ea7dc5df25581e17cbef8906c48c4dbfa61fd35cebcbc60d926d85): first line `$BASE=16`, then 1319 distinct hex words, all of weight 6, minimum distance >= 6 under my checker. Overlap of the object with the hosted start code (hosted file read as hex words, bit i = coordinate i): 1181 shared words; README claims 1181.


## 4. arXiv values

Fetched abstract pages and HTML versions of the following at about 09:12Z to 09:13Z on 2026-12-11.

- arXiv:2608.13906 (Echols, submitted 14 Aug 2026): Echols table 1 (parsed from the arXiv HTML version, 124 rows, matches the stated count of 124): the row for this cell is `30 6 6 prior 1277 new 1316`. Echols' value 1316 < 1321, so the package is strictly above it. Mirror rows (weight 24) do not occur.
- arXiv:2607.19550 (Lysenstoeen, submitted 21 Jul 2026): the abstract names the cells A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8); the HTML text lists parameter triples only for d=6 with n between 18 and 28; no value for A(30,6,6) or A(30,6,24).
- newer papers found by searching arXiv's API on title and abstract (constant-weight, "A(n,d,w)", Brouwer), sorted by date: arXiv:2610.24025 (eight A(n,6,w) cells with n in 24..29, abstract and tables read; not this cell), arXiv:2611.24958 (thirteen codes, table read; not this cell), arXiv:2603.00174 (24 cells, table read; not this cell). Others in the search results were not about binary constant weight lower bounds or were upper-bound papers (arXiv:2611.00173, A(19,6,8)) and were not read in full.
- Coverage: the search is by keywords on arXiv's API at the time of the fetch; I cannot exclude a paper that does not use these words or that appeared after 09:13Z. In what I read, no paper lists a value for A(30,6,6) that is >= 1321.

## 5. Statements in the package

README "What" paragraph (confirmed-scope sentence): says 1321 distinct words of length 30, weight 6, minimum distance 6, so also A(30,6,24) by complement, exceeding lower bound 1319 and not exceeding the bound 1820 of the cell as recorded in RECORD.md from the table fetched at 2026-12-11T08:50:00Z. Everything in it is confirmed by my checker and my table fetch (the live page I fetched is byte-identical to the recorded one). It makes no claim about arXiv or about priority, so it is not stronger than the evidence; the arXiv clause C7 is not documented in the package at all (no mention of the arXiv papers in README, RECORD.md or PREREG.md), I checked it myself above.
- margin: "a margin of 2 words" correct (1321 - 1319).
- sha256 prefix a0c5fa6d... matches the object; INDEX.csv: target_id constant-weight-codes, cell `A(30;6;6)` (semicolons as the CSV format requires), value 1321, table_value 1319, table_fetched_utc 2026-12-11T08:50:00Z, file path, sha256 all equal to the object and to RECORD.md.
- labels and names: Car label text matches the page's label list (checked in the page source).
- "Compared to" table: the live cell values match; the Last-Modified value matches; the row for the claimant's own site has no value to check.
- "Not claimed" list: all five bullets are true as far as I can see (no optimality claim, only this cell and its complement, not a new method, not byte-reproducible, not yet in the table: the live table still shows 1319).
- description of what the checker does (README "Check it yourself", RUN_IT_YOURSELF.md): check_cw.py was read; it checks alphabet, length, weight, distinctness and all pairs with a histogram, plus a second route by (t+1)-subsets of ones (t = w - d/2), plus a lower/upper bound comparison; the pair count and histogram quoted in the README equal mine. The planted-bug script is described accurately. I did not re-run the package's own scripts (they could write to the folder); the stated runtime is the package's own claim, not checked.
- construction paragraph: "8 slices of 301 s = 2408 s, sizes 1319 -> 1321 (gain +2 in the slice of 12-11 03:07, seed best)" (from the log); the slice count and total seconds in HOW_WE_FOUND_IT.md / COMMANDS.md equal the log (sums checked by hand). The statement "shares 1181 of its 1321 words with the start code" is correct (own computation above).
- Summary on the "What" paragraph: it is exactly as strong as the evidence I could check (table cell, object, upper bound); it does not claim anything about arXiv.

## Clause-by-clause result

| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 1321 words listed one per line (plus one `#` description line) |
| C2 distinct | yes | 0 duplicates (sorted comparison) |
| C3 length n | yes | all 1321 words have 30 characters |
| C4 weight w | yes | popcount = 6 for every word |
| C5 distance >= d, d even | yes | all 871860 pairs checked; minimum distance 6; d=6 is even |
| C6 M > live lower bound (cell and mirror) | yes | 1321 > 1319 (live page, line 1363); no separate mirror cell on the page |
| C7 M > arXiv values | yes | Echols value 1316 < 1321; Lysenstoeen and newer papers read list no value for the cell |
| C8 M <= upper bound | yes | 1321 <= 1820 (tabulated) |

pass: true
