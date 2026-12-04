# CRITERION verdict: constant-weight-codes, cell A(25,4,6)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T13:57:47Z

## 1. Bank entry and criterion text

One plain curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-04T13:56:06Z: HTTP 200, sha256 `7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2`.

A script in my scratch folder (stdlib JSON) found exactly one entry with id `constant-weight-codes` and compared its fields with the text quoted in the review brief, as strings:

```
entries found 1
success_criterion identical 582 582
verification_method identical 413 413
```

The criterion judged below is therefore the bank's own text, character for character.

## 2. Own all-pairs check of the object

Written from the verification method before I opened verify-it-yourself/. Words stored as Python ints, popcount via `bin(x).count('1')`, every one of the M(M-1)/2 pairs checked, comment lines starting with `#` skipped, every data line checked for 25 characters from {0,1}.

```
644da944af289434e1e2a098e24dfbd72dc00356af1b3f9d527e02f543ce340d  object/A-25-4-6-7891words.txt
comment lines 1 M 7891 pairs 31129995 min distance 4 d even True
Johnson A(25,4,6) 8379
```

Every word has weight 6, all 7891 are distinct, and the minimum distance is 4 (so it is not above 4 either). The sha256 matches the brief, INDEX.csv and README.md. The pair count 31129995 matches the README's figure. The Johnson bound was computed as floor(n/w * A(n-1,4,w-1)) down to A(m,4,1) = 1, which gives 8379 for (25,4,6); the mirror cell A(25,4,19) equals A(25,4,6) under complement, so the same bound applies to it.

After my check I looked at verify-it-yourself/run_checks.sh only to confirm that it runs check_cw.py on this object with the arguments 25 4 6 7891 7800 8379 and the same sha256. I did not depend on it.

## 3. The table cell and its mirror

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-04T13:56:07Z: HTTP 200, sha256 `6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7`. Headers: `date: Fri, 04 Dec 2026 13:56:08 GMT`, `last-modified: Thu, 03 Dec 2026 01:01:20 GMT`, `etag: "1ffbc-661b04c34d3ef"`, `content-length: 131004`. The sha256, Last-Modified, ETag and length are identical to those in the-record-we-beat/RECORD.md, so my copy of the page is the one the claimant compared against.

Section "Bounds on A(n,4,w)" (line 511 of the page) begins "For now, lower bounds only." The header row reads w = 3 to 15. Row n = 25 reads 100. | 550. | 2380 (BHLÖ) | 7800 (Ad) | 21226 | ..., so the w = 6 cell is:

```
<td><a href="cwc/d4/a25.4.6.7800H">7800</a><sup>Ad</sup></td>
```

The label line reads `Ad: Peter Adel, email 2026-11-09 with 13 new codes.` The d = 4 table lists w only up to n/2 (row 25 stops at w = 12), and the page has no a25.4.19 entry, so the mirror cell A(25,4,19) appears only through the cell A(25,4,6). Its lower bound is 7800.

- M = 7891 > 7800: holds, with a margin of 91.
- M ≤ upper bound: no upper bound is printed for d = 4; 7891 ≤ Johnson 8379 holds.
- d = 4 is even: holds.
- Mirror cell considered: yes (README and RECORD both state it, and the page confirms that it is not listed separately).

## 4. arXiv papers named by the criterion and newer ones

One request per URL: the abstract pages and PDFs of arXiv:2608.13906 and arXiv:2607.19550 (all HTTP 200). One arXiv API query (`abs:"constant weight codes"`, newest first, 30 results); the http form answered 301, and the https form, a different URL, answered 200. In that listing, the papers newer than 2608.13906 that touch this subject are arXiv:2611.24958 (2026-11-10) and arXiv:2610.24025 (2026-10-16). I fetched both PDFs (HTTP 200) and searched the text of all four.

- arXiv:2608.13906 (Echols): no row for (25,4,6) or (25,4,19). Its n = 25 rows are (25,10,12) and (25,8,11).
- arXiv:2607.19550 (Lysenstøen): no (25,4,6) value. Its only A(25,...) mention is A(25,6,8).
- arXiv:2610.24025: its stated bounds are all d = 6 cells for n = 24 to 29; it gives no (25,4,6) value.
- arXiv:2611.24958 (Peter Rafat Adel Iskandar, "Thirteen Improved Binary Constant-Weight Codes with Explicit Cyclic Orbit Certificates"), Table 1 row: `25 4 6  7,787  7,800 ... 1,560  8,379`. It gives 7800 for this cell, the same as the table, and the same upper bound of 8379.

The largest arXiv value I found for this cell is 7800, and 7891 exceeds it. The listing search was a keyword query, not a full survey of arXiv; within its results, the strict-improvement requirement holds.

## 5. Package statements against the object and the live pages

- Scope sentence (README, first paragraph under "## What"): 7891 distinct words, length 25, weight 6, minimum distance 4; A(25,4,19) by complement; exceeds 7800 as recorded at 2026-12-04T13:38:53Z; does not exceed the Johnson bound 8379. Every part was confirmed above. It claims nothing beyond a lower bound.
- "the final code shares 6454 of its 7891 words with the start code": I fetched https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H once (HTTP 200, sha256 `b5884b82d8e59118c03d6f5e10d3e3487b1738687f38f877cfe377e13ec37a9e`, last-modified Mon, 09 Nov 2026 17:58:39 GMT, content-length 62409, all as in RECORD.md). It holds 7800 distinct weight-6 words. The intersection with the object is 6454 under both bit-order readings. Confirmed.
- "Echols ... and Lysenstoen ... list no value for this cell": confirmed (section 4).
- "The code was not yet in Brouwer's table": confirmed at my fetch, where the cell still reads 7800.
- The iteration count 1696699, the 231 s run time, the seed recovery and the byte-for-byte rebuild were not checked in this role. They belong to the reproduction review and do not bear on the criterion.
- Credits: the table's author (A. E. Brouwer), the table entry's and start code's author (Peter Adel, label Ad), and the papers compared against (Echols, Lysenstøen) are all credited. No published method is claimed: the README calls the search the contributor's own ordinary local-search exchanges, which is a fair description.
- Wording: a grep of README.md, HOW_WE_FOUND_IT.md, RECORD.md, RUN_IT_YOURSELF.md and INDEX.csv for solved, first ever, breakthrough, world record, record-breaking, unprecedented and historic returned no matches. The directory name "the-record-we-beat" is plain description, not a claim of a world record.
- "## Not claimed" disclaims optimality, other cells, a new method, maximality and a symmetry group. These are appropriate.

## Problems found

None that block a pass. One minor completeness note: the "Compared to" table and the Credits section do not cite arXiv:2611.24958, the start-code author's own paper, which records this cell at 7800. The criterion asks for a comparison with any newer arXiv paper. That comparison holds (7891 > 7800), but the package does not show it. This is an omission, not an overstatement. Citing that paper alongside the table credit would make the comparison complete.

## Reasoning

The bank's success criterion and verification method match the brief exactly. The object is an explicit list of 7891 distinct length-25, weight-6 vectors with every pairwise distance at least 4 (d even), checked over all pairs by my own script. 7891 is strictly greater than the live table's lower bound of 7800 for A(25,4,6) and its mirror A(25,4,19). It is also strictly greater than every value found for this cell in the named arXiv papers and in the newer ones I found (the highest is 7800). It does not exceed the Johnson bound of 8379, the only upper bound available since the table prints none for d = 4. The package's checkable facts are true, and its scope sentence claims only what is established.

pass: true
