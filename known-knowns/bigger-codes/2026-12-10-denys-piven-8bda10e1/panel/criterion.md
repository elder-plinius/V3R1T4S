# CRITERION verdict: constant-weight-codes, cell A(52,6,6)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim packages, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T11:12:44Z

## 1. Criterion clauses
Verbatim success criterion from the bank entry `constant-weight-codes`:
"Success means an explicit list of M distinct binary vectors of length n, each with Hamming weight exactly w, with all pairwise distances >= d (d even), where M is STRICTLY GREATER (direction: max) than the lower bound shown at verification time in the (n,d,w) cell of https://aeb.win.tue.nl/codes/Andw.html (also checking the mirror cell A(n,d,n-w)), and also strictly greater than any value for that cell in arXiv:2608.13906 (Echols, 124 improved cells), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper. M must not exceed the tabulated upper bound; exceeding it means a bug."

Clauses: C1 explicit list of M vectors; C2 distinct; C3 length n=52; C4 weight w=6; C5 pairwise distance >= d=6 (even); C6 M > live lower bound of cell A(52,6,6) and mirror A(52,6,46); C7 M > any value for the cell in arXiv:2608.13906, arXiv:2607.19550 or newer arXiv papers; C8 M <= tabulated upper bound.

## 2. Own checker output
Own C checker (uint64_t, __builtin_popcountll, cc -O3, all pairs, no sampling), run on object/A-52-6-6-12713words.txt (first line '#' comment, then one 52-character 0/1 word per line):
```
sha256 8bda10e1d8c3b9e757648fdab8ca7b945a16a5e0e1248fc8acd53074e5d08065
words=12713 bad=0 dup_pairs=0 mindist=6 pairs=80803828
hist: 6:1368993 8:9624793 10:32759367 12:37050675
```
bad=0 covers length (every line 52 characters), alphabet (0/1 only) and weight (every word weight 6). The histogram equals the package's RECEIPTS.md histogram. File has 12714 lines (1 comment + 12713 words). Check of the start code claim: the live record file a52.6.6.12712H (header $BASE=16, 12712 words) vs the object: 12463 common words, 250 words only in the object, so 12712 - 12463 = 249 start words dropped, 250 added (net +1); matches README "shares 12463 of its 12713 words".

## 3. Live table
Fetched once with plain curl, 2026-12-10T11:12:05Z (my own fetch): HTTP 200, Last-Modified Tue, 08 Dec 2026 21:24:43 GMT, ETag "203e2-66225f8902585", Content-Length 132066, page sha256 de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973. This equals the sha256, Last-Modified and ETag in RECORD.md (fetched 11:07:27Z), so the page is unchanged.
Cell: in h3 "Values of A(n,6,6)" (line 1341), n header row lists 47..55, cell at line 1387:
`<td><a href="cwc/d6/a52.6.6.12712H">12712</a><sup>Sma</sup>-17680</td>`
Lower 12712 (Sma), upper 17680. Mirror A(52,6,46): grep for "A(52,6,46)" and "a52.6.46" finds nothing, i.e. the mirror cell is not listed (weights above n/2 are not tabulated); so only the A(52,6,6) cell can be compared. 12713 > 12712 and 12713 <= 17680.

## 4. arXiv values
Read abstract pages of arXiv:2608.13906 (Echols, 124 improved cells; abstract names only A(n,8,8) for n in 32,33,34,37) and arXiv:2607.19550 (Lysenstoen; A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)). Neither abstract names A(52,6,6). I could not read the full text or tables of 2608.13906 (no PDF text extractor available; PDF downloaded but not parsed), so a value for n=52 inside its tables is "could not check"; the bank's own pitfalls say these papers concern small n and the live cell (12712, label Sma, email 2026-11-24, after both papers) is the stronger comparison. Newer papers: one arXiv API query (constant-weight AND codes, newest first, 8 results, newest 2026-12-08) showed no new constant weight code lower-bound paper; "Bounds and extremal structure of codes with consecutive even distances in Hamming spaces" (2026-12-07) not opened. Coverage is partial, abstract-level only.

## 5. Statements in the package
- README "## What": every element checked: 12713 distinct words, length 52, weight 6, min distance 6, exceeds lower 12712, not above 17680, table fetch time 11:07:27Z matches RECORD.md. The sentence is exactly as strong as the evidence, with one nuance: "so also A(52,6,46) at least 12713 by complement" is a valid symmetry deduction, not a table cell. It does not claim an arXiv comparison; that gap is in the criterion (C7), see section 4.
- Margin 1, M 12713, sha256 prefix 8bda10e1: confirmed.
- "Compared to" table row "A(52,6,6) = A(52,6,46)" with 12712/17680: the table prints the value only for A(52,6,6); the mirror is identified by symmetry, not read from the page (minor wording, not an overstatement of numbers). The table lacks an arXiv row (C7 not addressed in README).
- Labels: Sma credit text matches page ("Basma Smart (Iraq), with Claude (Anthropic), email 2026-11-24 with 21 new codes").
- "Not claimed" list: accurate and conservative (not optimal, no symmetry claim, not in table yet; table has 12712).
- Checker description (sha256, length, alphabet, weight, distinctness, all 80,803,828 pairs with histogram, second route via 4-subsets, planted bugs): the pair count and histogram match my independent run; I did not run the Python checker, second route or planted bugs myself (RECEIPTS.md reports them), could not check.
- INDEX.csv: target_id constant-weight-codes, cell A(52;6;6), value 12713, table_value 12712, table_fetched_utc 2026-12-10T11:07:27Z, file path, sha256 full: all consistent with the object and RECORD.md.
- No overstatement found.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | object file lists 12713 words, one per line |
| C2 distinct | yes | own checker dup_pairs=0 |
| C3 length 52 | yes | bad=0 (every line 52 chars, 0/1 only) |
| C4 weight 6 | yes | bad=0 (every word popcount 6) |
| C5 distance >= 6, d even | yes | mindist=6 over all 80803828 pairs; histogram 6,8,10,12 |
| C6 M > live lower bound (cell and mirror) | yes | 12713 > 12712 in live cell (fetched 11:12:05Z); mirror A(52,6,46) not listed on page |
| C7 M > arXiv values | partly checked | abstracts of 2608.13906 and 2607.19550 name no A(52,6,6); full tables not read; no newer relevant paper seen in one API query |
| C8 M <= upper bound | yes | 12713 <= 17680 |

pass: true
