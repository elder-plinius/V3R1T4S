# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:33:30Z

## 1. Criterion clauses
Quote: "an explicit list of M distinct binary vectors of length n, each with Hamming weight exactly w, with all pairwise distances >= d (d even), where M is STRICTLY GREATER than the lower bound shown at verification time in the (n,d,w) cell of Andw.html (also checking the mirror cell A(n,d,n-w)), and also strictly greater than any value for that cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper. M must not exceed the tabulated upper bound."
C1 explicit list; C2 distinct; C3 length n=26; C4 weight exactly 11; C5 all pairwise distances >= 6, d even; C6 M > live lower bound (cell and mirror); C7 M > any arXiv value for the cell; C8 M <= tabulated upper bound.

## 2. Own checker output
Own script (python3 -I, shared-ones count via popcount of AND, distance = 22 - 2*shared, all pairs, no early exit):
- sha256 73e320703328c24c5874fcf83349fc2b36fd7dad8ac17f5c64dafbf2f9315cb7
- M 12544, distinct 12544, all lines length 26 over {0,1}, weights {11: 12544}
- pairs 78669696, min distance 6, pairs at distance exactly 6: 963134
- histogram: 6:963134, 8:4467473, 10:14307353, 12:23750031, 14:21337471, 16:10782034, 18:2715879, 20:333209, 22:13112
- Also (own script) read the hosted start code a26.6.11.12504H: 12504 words, weight 11 each; object shares 11817 words with it (727 new, 687 dropped); word 0x001F003F is not in the start code, has weight 11, and is at distance >= 6 from every start word (min 6).

## 3. Live table
Plain curl 2026-12-07 20:32:45 GMT, Last-Modified Mon, 07 Dec 2026 13:02:33 GMT, length 131721, sha256 60020fb9...1d14 (same as the package's record). Row n=26 (th 26), line 1091: <a href="cwc/d6/a26.6.11.12504H">12504</a><sup>Mea</sup>-42017<sup>Mo</sup>. Lower 12504, upper 42017 confirmed. The row's columns (52,260,910,2600,3603,5997,9025,12504) are w=4..11, consistent with the file name a26.6.11. grep for "26,6,15" gives 0 hits and no a26.6.15 link: no separate mirror cell (table lists w<=n/2). Labels: Mea = "Benjamin Meadows ... (emails, 2026-11-26,27,28, 2026-12-01)"; Mo upper bound label present.

## 4. arXiv values
2608.13906 abstract page (Echols, 124 new constructions, tabu search): no mention of A(26,6,11) or A(26,6,15). 2607.19550 abstract page (Lysenstoen): only A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8); no A(26,6,*). Only abstract pages read, not the full PDFs or a search for newer papers, so full-text and "newer arXiv paper" coverage is "could not check"; no value >= 12544 found, and both papers' known cells are other n.

## 5. Statements in the package
- margin 40: 12544-12504 = 40. Confirmed.
- 11817 shared words: confirmed (own comparison with the live hosted file).
- Maximality ("no weight-11 word can be added"): NOT independently checked by me; the README presents it as a fact of the final code. Not needed for the criterion. Flag: unverified by this reviewer (the package's own tooling may check it).
- sha256 prefix 73e32070: confirmed.
- upper bound label Mo (Mounits, Etzion, Litsyn): confirmed in page cell; lower label Mea: confirmed.
- 001F003F addable to start code: confirmed (bit i = coordinate i; ones at 0-5, 16-20 = 11 ones).
- "also A(26,6,15) at least 12544 by complement": mathematically valid, no separate cell exists.
- INDEX.csv: cell A(26;6;11), value 12544, table_value 12504, fetched 2026-12-07T20:27:55Z, file path, sha256 all match the object and RECORD.md; table fetch time precedes my own fetch by 5 min, same page hash.
- "Not claimed" section: wording is modest (not optimal, not a new method, not reproducible byte for byte, not yet in the table). No overstatement found. The "What" confirmed-scope sentence (exceeds 12504, does not exceed 42017, per the table fetched at 20:27:55Z) is exactly as strong as the evidence. The claim that arXiv papers have no larger value rests on abstract pages only (README does not assert it).
- Minor: README lists a TROPHY_CASE.md earlier value 12222 (repo-internal, not checkable by me); the PRs #1276/#1316 history is not verifiable from public pages.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 12544 lines in object file |
| C2 distinct | yes | set size 12544 |
| C3 length 26 | yes | assert on all lines |
| C4 weight 11 | yes | Counter {11: 12544} |
| C5 distance >= 6, d even | yes | min 6 over 78669696 pairs; all distances even |
| C6 > live lower bound, mirror | yes | 12544 > 12504; no separate A(26,6,15) cell |
| C7 > arXiv values | yes (abstract-level) | no A(26,6,*) value in either abstract; full text not checked |
| C8 <= upper bound | yes | 12544 <= 42017 |

pass: true
