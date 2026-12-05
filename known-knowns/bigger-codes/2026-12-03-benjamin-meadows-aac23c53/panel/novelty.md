# NOVELTY verdict: constant-weight-codes, cell A(29,10,10)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-03T23:13:08Z

## Claim under review

object/A-29-10-10-272words.txt, sha256 aac23c53181aafce4fb14915f2fa47988cc16dd82f598d8f40c00c7d40b5919d (re-hashed by me, matches). Claimed: A(29,10,10) >= 272 against a table lower bound of 266.

My own check, written from the definition before I opened verify-it-yourself/ (which I did not need and did not use): words parsed as Python ints from the 0/1 lines after the `#` header.

```
M 272 distinct 272 weights [10] mindist 10 pairs 36856
```

## 1. Brouwer's live table

One plain curl request, fetched 2026-12-03T23:08:55Z (from `date -u` just before the request).

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| HTTP status | 200 |
| Date | Thu, 03 Dec 2026 23:08:55 GMT |
| Last-Modified | Thu, 03 Dec 2026 01:01:20 GMT |
| Content-Length | 131004 (body 131004 bytes) |
| sha256 | 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7 |

This is the same page version the claimant recorded (same Last-Modified, ETag "1ffbc-661b04c34d3ef" and sha256 as the-record-we-beat/RECORD.md).

Cell, section "Bounds on A(n,10,w)", row 29, column 10, page source:

```
<td><a href="cwc/d10/i29.10">266</a><sup>g</sup>-1090</td>
```

Lower bound 266, label g = "code with specified group of automorphisms" (no author reference). Upper bound 1090, no label. The d=10 table only prints w up to 16 (w <= n/2 region for n=29), so the mirror cell A(29,10,19) is not printed separately; it is equal by complementation. No note on the page names A(29,10,10) or A(29,10,19): the d=10 notes after the table mention only A(21,10,8), A(25,10,8) and the "polished group codes" A(29,10,12), A(30,10,9), A(30,10,12), A(31,10,15), A(32,10,8), A(32,10,16).

Neighbouring cells on the same page: A(28,10,9) 140g, A(28,10,10) 225Smi, A(30,10,10) 373Cha, A(30,10,11) 514Ol, A(31,10,10) 465g, A(31,10,11) 651s, A(31,10,12) 1015San, A(32,10,10) 558San, A(32,10,11) 992g, A(32,10,12) 1395g.

## 2. arXiv papers

- arXiv:2608.13906 (Echols), HTML v1 (HTTP 200): I parsed all 124 rows of Table 1. d=10 rows: (34..63,10,7), (24,26,27,28,29,36,43,47..52,10,8), (32,10,9), (30,10,11), (25,10,12), (26,10,13), (27,10,13), (28,10,14), (31,10,14). No (29,10,10) or (29,10,19). Its repository (github.com/williamechols/cwc-seeded-tabu-search, tree via the GitHub API, HTTP 200, 140 paths, not truncated) has no file for 29/10/10 or 29/10/19.
- arXiv:2607.19550 (Lysenstoen), abstract page (HTTP 200): d=6 cells only (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)). Nothing for this cell.
- arXiv API searches sorted by date (abstract phrase "constant weight codes"; title "constant-weight"), both HTTP 200. The 2025-2026 papers on lower bounds for binary constant-weight codes, each opened as HTML v1 (HTTP 200) and searched for the cell:
  - arXiv:2611.24958 (Adel, thirteen cyclic codes): cells are d=4 and d=6 only.
  - arXiv:2610.24025 (Dzoba, prescribed automorphisms): d=6 cells plus a mention of (29,8,8); no d=10.
  - arXiv:2603.00174 (Rosin): Table 1 d=10 rows are (22,10,8), (25,10,8), (28,10,7) only.
  - arXiv:2611.03682 (kissing numbers 32-39) and arXiv:2610.10973 (G-invariant Erdős-Hanani): no (n,10,w) cell mentioned.
  - arXiv:2611.00173 (Chang, cited by the table for label Cha): an upper bound for A(19,6,8); not this cell.
- Papers citing Echols (Semantic Scholar API, HTTP 200, 4 results): 2611.24958, 2611.03682, 2610.24025 (all checked above) and 2609.35051 (Large-Scale Autonomous Discovery of Kissing Number Constructions, HTML HTTP 200): no (n,10,w) cell and no match for 29,10,10 or 29,10,19.
- Other tables: the 1990 Brouwer-Shearer-Sloane-Smith tables are superseded by and folded into Brouwer's live table; I found no other maintained online table of binary constant-weight code lower bounds.

## 3. The V3R1T4S repository

- TROPHY_CASE.md on main (raw.githubusercontent.com, HTTP 200): no A(29,10,10) or A(29,10,19).
- known-knowns/bigger-codes/INDEX.csv on main (HTTP 200, 30 data rows): cells with d = 6 or 8 only, none for this cell.
- Pull requests, all states, GitHub API pages 1-14 at 100 per page (all HTTP 200): 1283 PRs, numbers 1 to 1340. No title names A(29,10,10) or A(29,10,19). The d=10 claim titles are for A(22,10,9), A(22,10,11), A(24,10,10), A(25,10,12), A(26,10,12), A(27,10,13), A(28,10,14), A(29,10,8), A(30,10,13), A(31,10,9), A(31,10,14) (two), plus LP upper bounds for (31..34,10,7/8). GitHub issue search for "29,10,10" in the repo: total_count 0.

## 4. and 5. Derived codes from the hosted files

Each file was downloaded once from https://aeb.win.tue.nl/codes/cwc/d10/ (all HTTP 200), expanded by my own script (derive.py in my scratch folder), and each expanded code and each derived code was checked for weight and minimum distance. Orbit files index coordinates from the right-hand end of each base-word string: reading them left to right gives minimum distance 6, reading them right to left gives the table's sizes with distance 10.

| file | sha256 (first 16 hex) | M | derivation to (29,10,10) | best derived size |
|---|---|---|---|---|
| i29.10 (the cell's own code) | 9603d8ee21a11154 | 266 | none | 266 |
| a28.10.10.225H | d2ac5a4055f13fb2 | 225 | lengthen, append 0 | 225 |
| i28.9 | e675f093217eba87 | 140 | lengthen, append 1 | 140 |
| a30.10.10.373H | b07c8820b52f482f | 373 | shorten, keep 0 at best coordinate (coordinate 1 from the left) | 252 |
| a30.10.11.514H | d97b0e1d08666559 | 514 | shorten, keep 1 at best coordinate | 194 |
| i31.10 | b10414c7dba84dc4 | 465 | shorten twice (0,0), best pair | 210 |
| a31.10.12.1015H | fcca6afb3f8fb527 | 1015 | shorten twice (1,1), best pair | 203 |
| i32.11 | c827557647d7caea | 992 | shorten three times (0,0,1), best triple | 154 |
| i32.12 | a103eb7aa9414729 | 1395 | shorten three times (1,1,0), best triple | 132 |

Script output (verbatim, abridged to the result columns):

```
i29.10: M=266 mindist=10 (the table code for this cell)
a28.10.10.225H: M=225 mindist=10 -> lengthen (append 0) gives A(29,10,10) >= 225
i28.9: M=140 mindist=10 -> lengthen (append 1) gives A(29,10,10) >= 140
a30.10.10.373H: M=373 mindist=10 -> shorten 1 step(s), best coords (1,) bits (0,): 252 words, derived mindist=10
a30.10.11.514H: M=514 mindist=10 -> shorten 1 step(s), best coords (4,) bits (1,): 194 words, derived mindist=10
i31.10: M=465 mindist=10 -> shorten 2 step(s), best coords (0, 1) bits (0, 0): 210 words, derived mindist=10
a31.10.12.1015H: M=1015 mindist=10 -> shorten 2 step(s), best coords (29, 30) bits (1, 1): 203 words, derived mindist=10
i32.11: M=992 mindist=10 -> shorten 3 step(s), best coords (0, 1, 2) bits (0, 0, 1): 154 words, derived mindist=10
i32.12: M=1395 mindist=10 -> shorten 3 step(s), best coords (0, 1, 31) bits (1, 1, 0): 132 words, derived mindist=10
```

Complements add nothing: the mirror cells (n,10,n-w) are the same codes complemented, and shortening a complement on a 0 equals shortening the original on a 1, which is covered above. A(31,10,11) = 651 (label s, a shortened code from length 32) has no hosted file; its own source codes i32.11 and i32.12 were expanded and taken three steps down above (best 154 and 132). For the unhosted 651-word code, a two-step derivation keeps on average 651 x (11 x 20)/(31 x 30) = 154 words, far below 272. Lengthening from n=27 (A(27,10,9) 118, A(27,10,10) 162) cannot reach 272 by table values alone.

Largest value found from any derivation: 252 (from Chang's 373-word A(30,10,10) code, shortened at the same coordinate the claimant used). The largest value found anywhere is the table's own 266.

## Problems found

none

## Reasoning

M = 272 is strictly greater than the live table's lower bound 266 (same page version as the claimant's fetch), is not above the upper bound 1090, and is strictly greater than every other value I found: Echols' Table 1 and repository (no entry), Lysenstoen (no entry), every 2025-2026 arXiv paper on constant-weight lower bounds I could find including all papers citing Echols (no entry), the V3R1T4S trophy case, index and all 1283 pull requests (no claim on this cell), and every derived code from the hosted neighbouring files at one, two and three steps (at most 252). Nothing I found reaches 272 words.

pass: true
