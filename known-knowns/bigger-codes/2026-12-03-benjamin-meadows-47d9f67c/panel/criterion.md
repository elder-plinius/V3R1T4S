# CRITERION verdict: constant-weight-codes, cell A(27,12,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-03T23:29:32Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-03T23:26:34Z: HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- One entry has id constant-weight-codes. A script in my scratch folder pulled the two `> ` quoted lines out of the review brief and compared them with the entry's fields as Python strings:
  - success_criterion equal: True (582 characters both)
  - verification_method equal: True (413 characters both)

## 2. Own all-pairs check (written from the verification method before reading verify-it-yourself/)

My script (scratch folder, allpairs.py) parses each non-`#` line as a 27-character 0/1 string, stores it as a Python int, asserts popcount == 11 for every word, asserts all words distinct, and computes popcount(x ^ y) over all pairs.

- sha256 of object/A-27-12-11-58words.txt: 47d9f67ca76dfe2551869533a17907e0d26864c9efb425b41e10b26af59871b6 (matches the claim and INDEX.csv)
- Output: `M 58 pairs 1653 min_distance 12 all_weights 11 distinct True ok True`
- Mutation check of my own script: a copy with one word duplicated failed with `AssertionError: duplicates`; a copy with two bits swapped in one word (weight kept) failed the distance assertion. The checker goes red on planted faults.

I did not use or run the claimant's checker for these numbers.

## 3. Table cell, mirror and upper bound

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-12-03T23:27:04Z: HTTP 200, 131004 bytes, sha256 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7. This is the same sha256 as recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.
- Section "Bounds on A(n,12,w)", row 27, columns w = 7..13 read 6, 15, 39, 39-58, 54-90, 82-139, 87-155. The w = 11 cell is `<td><a href="cwc/d12/i27.11">54</a><sup>c</sup>-90</td>`, identical to RECORD.md.
- Mirror cell: n - w = 16. The table lists only w up to n/2 = 13.5, so A(27,12,16) is the same cell as A(27,12,11); there is no separate value to check.
- d = 12 is even. 58 > 54 (strict improvement of 4). 58 <= 90 (not above the tabulated upper bound).
- Johnson bound (computed, though d is not 4): floor(27 * 37 / 11) = 90 using the table's A(26,12,10) <= 37, and floor(27 * 66 / 16) = 111 using A(26,12,11) <= 66. The first agrees with the table's 90; 58 is below both.
- I fetched the record code cwc/d12/i27.11 (HTTP 200; two base words, `$EXEC cycle`): its 54 cyclic shifts are distinct, weight 11, minimum distance 12. None of the 54 words is in the object.

### arXiv clause of the criterion

- arXiv:2608.13906 (Echols; PDF fetched, HTTP 200): every d = 12 row in its tables is for (34..38,12,8), (56..62,12,8), (29..31,12,10), (29..30,12,13), (29,12,14); no (27,12,11) or (27,12,16) row.
- arXiv:2607.19550 (Lysenstoen; PDF fetched, HTTP 200): no A(n,12,w) value at all.
- Newer papers: one arXiv API query (`"constant weight" AND code*`, newest first, 25 results, HTTP 200). The two newer lower-bound papers it returned, arXiv:2611.24958 and arXiv:2610.24025 (PDFs fetched, HTTP 200), contain no d = 12 cell. This search is a sample of arXiv, not an exhaustive one; the novelty role covers that.

The criterion holds: 58 words, all of weight 11, distinct, pairwise distance >= 12, strictly above 54, not above 90, and above every value for this cell I found on arXiv.

## 4. Package statements

Checked against the object and live pages:

- README "## What" scope sentence: 58 distinct words, length 27, weight 11, minimum distance 12, complement cell A(27,12,16), exceeds 54, does not exceed 90, table fetch time as recorded. All true per sections 2 and 3. It claims nothing beyond the object and this cell.
- Start code: cwc/d12/i26.11 fetched (HTTP 200, sha256 e5b123755aac7dc760b69ad1d262b38cc832fac36f03862aeca038360ec24d92, Last-Modified Mon, 12 Apr 2010 20:11:17 GMT; same sha256, header and date as RECORD.md). Expanding its orbit format with positions numbered from the rightmost digit gives 41 words, weight 11, minimum distance 12. The left-to-right numbering gives 80 words at distance 2, so the right-to-left reading is the one that yields a valid code. With a 0 appended, 20 of the 41 words are in the object, matching "shares 20 of its 58 words with the start code".
- "given in the table with label g": the live table now shows `42 Mea - 66 S` for A(26,12,11). One Wayback snapshot (20261124103155, HTTP 200) shows `<a href="cwc/d12/i26.11">41</a><sup>g</sup>-66<sup>S</sup>`, which confirms label g and no author named. The live table's "Mea: Benjamin Meadows" entry is the contributor's own, and the package says so.
- "50 CPU seconds": how-we-built-it/logs/original-runs.tsv lists 27.0 + 0.3 + 0.4 + 22.8 = 50.5 s, which matches HOW_WE_FOUND_IT.md's "50.5 CPU seconds" and the README's rounded figure.
- Credits: Brouwer (table and hosted codes), the start code's table entry (label g, no author named, cell and file URL given), the record entry (label c, no author named, file URL given), Rosin (arXiv:2603.00174 "Automated Discovery of Improved Constant Weight Binary Codes", Christopher D. Rosin; CWBC MIT licence included as how-we-built-it/LICENSE-CWBC, copyright Christopher Rosin), Echols (arXiv:2608.13906, title and author confirmed), Lysenstoen (arXiv:2607.19550, confirmed). All authors the brief asks about are credited.
- "## Not claimed" disclaims optimality, other cells, a new method, maximality, and table inclusion. HOW_WE_FOUND_IT.md is labelled "contributor text, unverified".
- A case-insensitive grep over the package's .md/.txt/.csv/.tsv/.sh/.py files for solved, first ever, breakthrough, world record, record-breaking, unprecedented and optimal finds only the two "Not optimal" disclaimers.

## Problems found

None material. One minor item: HOW_WE_FOUND_IT.md ends with "The novelty review in panel/ reports its own check", but there is no panel/ folder in the package as reviewed. This points to a later addition and does not affect the claim. The contributor's neighbour-derived bound ("the largest was 51 words") was not re-derived here and is left to the novelty role.

## Reasoning

The bank text matches the brief exactly. My independent all-pairs check confirms that the object is a valid (27,12,11) constant-weight code of size 58. The live table cell, the same page the claimant recorded, gives lower bound 54 and upper bound 90, and the mirror cell is the same cell. None of the arXiv papers checked lists a value for this cell. Every package statement I could check against the object or the live pages is true, the credits are complete, and the package uses no forbidden wording.

pass: true
