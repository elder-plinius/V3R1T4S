# CRITERION verdict: constant-weight-codes, cell A(30,10,10)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T00:19:01Z

## 1. Bank entry, compared by program

- URL: https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json
- fetched (UTC): 2026-12-04T00:16:24Z, HTTP 200, 6427050 bytes
- sha256: 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2
- exactly one entry with id `constant-weight-codes`.
- A script in my scratch folder compared the entry's fields with the two texts quoted in the review brief, character by character:
  - `success_criterion equal 582 582`
  - `verification_method equal 413 413`
- The entry's pitfalls (even d, mirror cell A(n,d,n-w), read the live page, check arXiv:2608.13906's tables as well) are covered by the checks below.

## 2. My own all-pairs check (written before I read verify-it-yourself/)

The script stores every word as a Python int, asserts length 30 and a 0/1 alphabet, popcount == 10 for every word, that all words are distinct, and popcount(x ^ y) >= 10 for all pairs. Output on object/A-30-10-10-377words.txt:

```
sha256 657160c246348eb5b37b3c07fbac8636cfa5cd04c359dfdfbd5577233835a726
M 377
pairs 70876 min_distance 10 all_weight 10 distinct True
PASS
```

Distance distribution (my count): 10:14656, 12:20258, 14:13406, 16:18131, 18:4267, 20:158.

Mutation check on my checker: three altered copies were made in my scratch folder. A duplicated line gave `AssertionError: dup`, a flipped bit gave `AssertionError: weight`, and an extra word one swap away from an existing word gave `FAIL`. The checker goes red on each.

After that I ran the claimant's verify-it-yourself/check_cw.py and planted_bugs.py, with the same interpreter in isolated mode and temp files in my scratch folder. Both end in `PASS`. Their numbers match mine: 377 words, 70876 pairs, minimum distance 10, and the same distribution. Each of the three planted bugs was rejected. One gap: check_cw.py takes 373 and 1569 as arguments and does not re-fetch the table, so I did the re-fetch myself (section 3).

## 3. Brouwer's table, read at check time

- URL: https://aeb.win.tue.nl/codes/Andw.html, one curl request
- fetched (UTC): 2026-12-04T00:16:54Z, HTTP 200, 131004 bytes
- sha256: 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7. This is identical to the sha256 that the-record-we-beat/RECORD.md gives for its fetch at 2026-12-03T22:54:37Z, so the page had not changed.
- Section "Bounds on A(n,10,w)", columns w = 6..16, row n = 30. The fifth cell (w = 10) is:
  `<td><a href="cwc/d10/a30.10.10.373H">373</a><sup>Cha</sup>-1569</td>`
- Lower bound 373 (label Cha = Jiang Chang), upper bound 1569 (no label).
- 377 > 373 strictly (margin 4), and 377 <= 1569.
- d = 10 is even.
- Mirror cell: A(30,10,20) = A(30,10,10) by complement. The table lists only w <= n/2, so the mirror is this same printed cell. No separate value exists for w = 20 that could be larger.
- Upper bound sanity check: the page says (line 68 of the source) "For n > 28 unmarked upper bounds are from the Johnson bound". I computed the restricted Johnson recursion from scratch: A(30,10,10) <= 2733. The table's 1569 equals floor(30/10 x 523), where 523 is the table's own upper bound for A(29,10,9). Either way 377 is far below it.

Other published values for this cell (each PDF fetched once from arxiv.org, HTTP 200, read with pdftotext):
- arXiv:2608.13906 (Echols): Table 1 has n = 30 rows for (30,6,6), (30,8,7), (30,8,8), (30,10,11), (30,12,10), (30,12,13) and (30,14,13). It has nothing for (30,10,10) or (30,10,20).
- arXiv:2607.19550 (Lysenstoen): cells with d = 6 only. Nothing for this cell.
- Newer arXiv papers: a query to the arXiv API at 2026-12-04T00:18:24Z (HTTP 200) asked for abstracts containing "constant-weight" or "constant weight code(s)", sorted newest first, 40 results. I fetched and searched the relevant hits: 2611.24958 (thirteen improved CW codes; cells (23,6,10), (24,6,10), (29,6,5) and n = 16..62 with d = 4), 2611.00173 (Chang, upper bound for A(19,6,8)), 2610.24025 (Dzoba; cells with d = 6 and two with d = 8), 2610.10973, 2610.15340, 2608.20287 and 2611.18156. None gives a value for A(30,10,10) or A(30,10,20). Limit of this check: it covers papers whose abstracts use those phrases. A paper that tabulates this cell without naming constant-weight codes in its abstract would not appear.

The criterion therefore holds for this object and cell at my check time: 377 > 373 (table) and 377 > every arXiv value found (there is none), 377 <= 1569, d is even, and the mirror cell was considered.

## 4. Package statements

Scope sentence (README.md, first paragraph under "## What"): it says 377 distinct words, length 30, weight 10, minimum distance 10, the complement giving A(30,10,20) >= 377, more than 373 and not more than 1569 "as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z". Every part matches my checks, and my page bytes are identical to the claimant's. It claims no more than is established.

Other facts I checked:
- The start code at https://aeb.win.tue.nl/codes/cwc/d10/a30.10.10.373H was fetched once (HTTP 200) at 2026-12-04T00:17:26Z. It is 3366 bytes with sha256 b07c8820b52f482fb0faa7c9b399d03feaf0afe347375b16665240ab32293992, which matches RECORD.md. It holds 373 distinct words of weight 10 with minimum distance 10.
- "the final code shares 243 of its 377 words with the start code": I count 243.
- RECORD.md's cell extract, page sha256 and Content-Length (131004) match my fetch. I could not check the Date, Last-Modified and ETag headers because I made only one request and did not capture headers. The identical page hash makes them plausible. They are not needed for the criterion.
- The label Cha resolves to "Jiang Chang" on the page. The Cha entry cites arXiv:2611.00173 and emails of 2026-11-05 and 2026-11-10, as the README says.
- The chain in how-we-built-it/chain.tsv (seeds 5032 and 5014 with tenure 1-5 and effectively no restart; 1001 and 1009 with tenure 5-15 and restart 10^6) is consistent with HOW_WE_FOUND_IT.md's even/odd seed rule. The CPU column of how-we-built-it/logs/original-runs.tsv sums to 1725.8, matching "1725.8 CPU seconds" and the rounded "1726".
- Results of the "## Echols ... and Lysenstoen ... list no value for this cell" line: confirmed (section 3).

Credits: A. E. Brouwer is credited as the table's author and host of the start code. Jiang Chang is credited as the start code's author. Christopher D. Rosin (arXiv:2603.00174, CWBC repository; MIT licence copied as how-we-built-it/LICENSE-CWBC) and William Echols (arXiv:2608.13906) are credited for the method. The search program's header comments also credit Rosin and Echols. "## Not claimed" disclaims optimality, a new method, maximality and symmetry, and says the code is not yet in the table.

Wording: a case-insensitive search of every .md, .txt, .csv and .tsv file in the package found no "solved", "first ever", "breakthrough", "world record", "record-breaking", "unprecedented" or "new record". The folder name the-record-we-beat/ uses "record" in the sense of the tabulated bound, not a superlative.

## Problems found

None material. Minor, non-material notes:
- The README's credit line puts arXiv:2611.00173 next to Jiang Chang's 373-word code. That paper is about an upper bound for A(19,6,8). Per the table's Cha entry, the lower-bound codes came in the email of 2026-11-10. The README does say "as credited in the table", so this is not a misattribution of authorship.
- (Corrected after review: an earlier note here said the package has no novelty review in panel/. That was wrong: panel/novelty.md is the novelty review that HOW_WE_FOUND_IT.md refers to.)
- verify-it-yourself/check_cw.py uses fixed bounds rather than re-fetching the table, as the verification method asks. I re-fetched independently.

## Reasoning

The bank text matches the quoted criterion and method exactly. The object is a valid (30,10,10) constant-weight code of 377 words by my own exhaustive check, and that check is shown to reject planted defects. The live table at check time shows 373-1569 for the cell, and its mirror is the same cell. No arXiv source I found has a value for the cell. The package's scope sentence and factual statements match what I could verify. Authorship of the table, the start code and the method is credited, and no superlative wording is used.

pass: true
