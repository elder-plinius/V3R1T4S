# CRITERION verdict: constant-weight-codes, cell A(23,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:10:50Z

## 1. Bank entry

One curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-01T05:09:03Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. Exactly one entry has id constant-weight-codes. A script in my scratch folder extracted the two `> ` quoted lines from the review brief and compared them with the entry's fields by string equality:

```
entries found 1
success_criterion identical 582 582
verification_method identical 413 413
```

The criterion quoted in the brief is the bank's criterion, character for character.

## 2. Own all-pairs check (written before I read verify-it-yourself/)

My own script (Python ints, `bin(x).count('1')` popcount, plain double loop over all pairs, standard library only) on object/A-23-6-11-3647words.txt:

```
sha256 f003e26b49fb63c67eb305b0d47c996b5a8ef5a8271455160232e60b51de89aa
header lines 1 blank lines 0
M 3647 distinct 3647
pairs 6648481 min distance 6
[(6, 247607), (8, 769099), (10, 1841444), (12, 2128139), (14, 1195797), (16, 414441), (18, 49387), (20, 1803), (22, 764)]
PASS
```

Every word has length 23, only 0/1, weight exactly 11 (asserted per word); all 3647 are distinct; all 6648481 pairs have distance >= 6. The sha256 matches the claim and INDEX.csv. Only after this did I read verify-it-yourself/check_cw.py and RECEIPTS.md; the distance distribution printed there is identical to mine.

## 3. Table cell, mirror, upper bound

One curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-12-01T05:09:05Z: HTTP 200, sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef, Last-Modified Mon, 30 Nov 2026 16:59:23 GMT, ETag "1feb5-6618154ef9d4e", Content-Length 130741. These are the same bytes as the claimant's fetch recorded in the-record-we-beat/RECORD.md, so the table has not changed since.

Section "Bounds on A(n,6,w)", row n = 23, column w = 11 (header columns 4..14; row 23 has eight cells for w = 4..11):

```
<td><a href="cwc/d6/a23.6.11.3646H">3646</a><sup>Mi</sup>-7953</td>
```

- Lower bound 3646; 3647 > 3646 (strict, margin 1).
- d = 6 is even. The table prints an upper bound for d = 6: 7953 (unmarked; the page says "Unmarked upper bounds (for n ≤ 28) are taken from" Agrell, Vardy and Zeger). 3647 <= 7953. As an extra check, my recursive Johnson bound gives A(23,6,11) <= 14812, also not exceeded.
- Mirror: A(23,6,12) = A(23,6,11) by complement; the table lists w <= n/2 only for n = 23 (the row stops at w = 11), so the w = 11 cell is the only cell for this pair. The package states the mirror explicitly.

Other sources the criterion names:
- Echols, arXiv:2608.13906 (PDF fetched once, HTTP 200): Table 1 (124 rows, read in full) has no row with n = 23, d = 6. The repository it points to (GitHub API tree listing, HTTP 200, 140 paths, not truncated) has no code file for n = 23, d = 6 (the only paths containing both "23"-like and "6" substrings are codes/26_10_13_234.txt and codes/55_6_5_2365.txt).
- Lysenstøen, arXiv:2607.19550 (PDF fetched once, HTTP 200): gives A(23,6,11) >= 3539, and a later section mentions 3550; the table's note says polishing reached 3588. All below 3647.
- Newer arXiv papers: one arXiv API query (HTTP 200) for "constant-weight"/"constant weight", newest 40. The constant-weight code papers after 2608.13906 that could hold lower bounds are 2610.24025 and 2611.24958 (both PDFs fetched once, HTTP 200); neither contains A(23,6,11) or any value for n = 23, w = 11 (2610.24025 mentions A(23,6,10) only). 2611.00173 is an upper bound for A(19,6,8) and 2611.03682 concerns A(n,8,8)/kissing numbers, from their titles. This search is a keyword query, not an exhaustive survey of arXiv.

The criterion holds: M = 3647 is strictly greater than every lower bound found for this cell and its mirror, and does not exceed the upper bound.

## 4. Package text

Facts checked against the object or live pages:
- README "## What" scope sentence: 3647 distinct words, length 23, weight 11, min distance 6, exceeds 3646, not above 7953, table fetched at 2026-12-01T03:19:18Z. All true per my checks; it claims nothing beyond the established cell bound (and its complement, which follows).
- Start code: one curl to https://aeb.win.tue.nl/codes/cwc/d6/a23.6.11.3646H (HTTP 200) gives sha256 f73cb219d70328d91ae195e48f196332a65c6edc18b27fc902f996d678a822ea, Content-Length 25531, Last-Modified Thu, 26 Nov 2026 15:21:35 GMT, all as in RECORD.md. It holds 3646 distinct weight-11 words with minimum distance 6. The object shares exactly 3575 words with it (most-significant-bit-first reading of the hex), as README states.
- Credits: the table entry's author (label Mi, Moshe Milshtein; the page's Mi reference lists the 2023 Cryptography and Communications paper and emails from 2026-10-23 on, as README says), the table's maintainer (A. E. Brouwer), the method's authors (Rosin, arXiv:2603.00174, whose abstract page title is "Automated Discovery of Improved Constant Weight Binary Codes" and describes "tabu search that operates at the level of bit swaps"; CWBC repository licence reported by GitHub as MIT; Echols for the seeded variant) and Lysenstøen are all credited.
- Run record: how-we-built-it/chain.tsv (seed 5025, tenure 5-15, restart 10^6, 5022163 steps) and logs/original-runs.tsv (cap 1200 s, 322.6 CPU s) agree with HOW_WE_FOUND_IT.md (odd seeds from 5001 at 1200 s use tenure 5-15 with restarts) and with the "323 CPU seconds in the original" in README. I did not run the rebuild (not part of this role).
- Words: none of "solved", "first ever", "breakthrough", "world record" appears. "record" appears only in the required folder name the-record-we-beat and its heading.
- "## Not claimed" correctly disclaims optimality, maximality, other cells, a new method and table inclusion.

## Problems found

None material. One imprecision, which understates rather than overstates: README says Lysenstøen "builds codes for neighbouring cells", but arXiv:2607.19550 itself also states A(23,6,11) >= 3539 for this exact cell (and 3550 in a later section). The next clause (the table's 3588 for this cell) and the conclusion are unaffected, since all are below 3647.

## Reasoning

The bank text matches the brief exactly; the object meets every condition of the criterion (explicit list, distinct, constant weight 11, length 23, all pairwise distances >= 6 with d even, M strictly above the live table's lower bound for the cell and its complement, not above the tabulated upper bound, above every value in the two named papers and in the newer arXiv papers my query found); and the package's scope sentence and supporting statements are true as far as I could check and claim no more than that.

pass: true
