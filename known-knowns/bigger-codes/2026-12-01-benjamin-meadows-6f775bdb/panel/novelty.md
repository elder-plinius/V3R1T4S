# NOVELTY verdict: constant-weight-codes, cell A(31,10,9)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:39:22Z

## Claim under review

object/A-31-10-9-234words.txt, sha256 6f775bdb817db7f45517cab36885fc91ef1a57e21349daf23793a90975fc64ca (re-hashed with `shasum -a 256`, matches), M = 234.

My own check of the object, written from the definition before reading anything in verify-it-yourself/ (which I did not use): `M 234 distinct 234 weights {9} mind 10`.

## 1. Brouwer's table (live fetch)

One plain curl request, started at 2026-12-01T03:35:44Z (from `date -u`):

- HTTP status 200
- Date: Tue, 01 Dec 2026 03:35:45 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- ETag: "1feb5-6618154ef9d4e"
- Content-Length: 130741 (130741 bytes downloaded)
- sha256 of body: eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef (same as the page snapshot in the-record-we-beat/RECORD.md)

The cell, section "Bounds on A(n,10,w)", row 31, column w = 9:

```
<td><a href="cwc/d10/i31.9">232</a><sup>c</sup>-822<sup>Po</sup></td>
```

Lower bound 232, label c ("c: circulant, or code with cyclic group."); upper bound 822, label Po (Sven Polak, arXiv:1703.05171). The table prints only w up to n/2, so the mirror cell A(31,10,22) is the same printed entry. No note on the page names A(31,10,9) or A(31,10,22). The only notes that name A(31,10,·) concern w = 6, 12 and 15. I also downloaded the hosted code cwc/d10/i31.9 ($EXEC cycle 1 1 29, 8 orbit representatives). Expanded, it has 232 words, weight 9, minimum distance 10, which matches the printed bound.

234 > 232 and 234 <= 822.

## 2. arXiv

- arXiv:2608.13906 (Echols): I parsed Table 1 from the arXiv HTML and got 124 rows. The only (n,10,9) row is (32,10,9) 304 -> 305. No row exists for (31,10,9) or (31,10,22). The paper's repository (github.com/williamechols/cwc-seeded-tabu-search, tree via the GitHub API, HTTP 200, 126 code files) has codes for n = 31 only at 31_10_14, 31_12_10, 31_8_7 and 31_8_8, and none for (31,10,9) or (31,10,22).
- arXiv:2607.19550 (Lysenstoen): the abstract and the table entry for label L on Brouwer's page cover only d = 6 cells, plus an emailed A(32,8,8). No d = 10 value.
- Newer papers: I ran arXiv API searches (abs:"constant weight codes", abs:"constant-weight code", all:"constant weight" AND all:"lower bounds", sorted by date, all HTTP 200). They returned these 2026 lower-bound papers, each of which I read in HTML:
  - 2611.24958 (Adel, 13 codes): d = 4 and 6 only.
  - 2610.24025 (prescribed-automorphism search): d = 6 and 8 cells only.
  - 2611.03682 (kissing numbers): A(n,8,8) only.
  - 2603.00174 (Rosin): the CWBC repository lists 24 code files, none for (31,10,9).
  - 2609.35051 (kissing numbers, listed in the table's references): no (31,10,·) cell mentioned.
  None gives a value for this cell.
- Papers citing Echols: Semantic Scholar's citations API answered HTTP 429. Per the rules I stopped for that URL. The arXiv date-sorted searches above cover the constant-weight papers posted since Echols.
- Recent references on the live table: most are e-mails whose values are already folded into the table. The ones with papers or Zenodo records (Ra, Gi, Cha, YZW, E, L, R) concern other cells.

## 3. V3R1T4S repository

- TROPHY_CASE.md on main (raw.githubusercontent.com, HTTP 200, 100 lines): no entry for A(31,10,9) or A(31,10,22). Its only A(31,·) entries are the upper bounds A(31,12,10) and A(31,12,11).
- known-knowns/bigger-codes/INDEX.csv on main (HTTP 200): 30 cells, none with d = 10.
- Pull requests:
  - GitHub REST pulls API with state=all, 100 per page. Pages 1 to 9 returned HTTP 200 and covered PRs #359 to #1307 (900 PRs). Page 10 returned HTTP 403 (rate limit), so I stopped there.
  - In those 900 titles, the only A(31,10,·) claim is #1278 (open), A(31,10,14) >= 1771, which is a different cell.
  - To cover the older PRs I used GitHub search, scoped to the repository with is:pr. Searches for "A(31,10,9)" and "A(31,10,22)" returned 0 results. A title search for constant-weight 31 10 returned only #1278 and #351, the latter an upper-bound claim A(31,10,7) <= 106.
  - No existing or pending claim on this cell.

## 4. Derived codes from hosted neighbours

I downloaded each file once from aeb.win.tue.nl/codes/cwc/d10/ (all HTTP 200). My script (derive.py in my scratch folder) expands orbit files, verifies every code (weight, distinct, minimum distance 10), and computes the following:

```
a30.10.9.203H: n=30 w=9 M=203 min distance=10 OK
i30.8: n=30 w=8 M=108 min distance=10 OK
a32.10.9.307H: n=32 w=9 M=307 min distance=10 OK
a32.10.10.558H: n=32 w=10 M=558 min distance=10 OK
i31.9: n=31 w=9 M=232 min distance=10 OK
shortened (32,10,9) at coord 15, kept 0: n=31 w=9 M=222 min distance=10 OK
shortened (32,10,10) at coord 1, kept 1: n=31 w=9 M=175 min distance=10 OK
lengthen (30,10,9) append 0: 203
lengthen (30,10,8) append 1: 108
shorten (32,10,9) keep 0 at best coord 15: 222
shorten (32,10,10) keep 1 at best coord 1: 175
hosted code for the cell itself (i31.9): 232
largest derived: 232
```

Complements add nothing new:
- The mirror routes into A(31,10,22) shorten (32,10,22) or (32,10,23), or lengthen (30,10,21) or (30,10,22).
- Each of these is the complement of one of the four computations above, so it gives the same counts.

The largest value derivable from the hosted neighbours is 232, below 234.

## Problems found

None that affect the verdict. Limitations:
- The Semantic Scholar citation lookup was refused (HTTP 429).
- The REST pull-request listing stopped at page 10 (HTTP 403). GitHub search covered the remaining older PRs.

## Reasoning

M = 234 is strictly greater than:
- the live table's lower bound 232 (Last-Modified 30 Nov 2026);
- every value I found in Echols, Lysenstoen and the newer arXiv papers (none list this cell);
- every claim in the V3R1T4S repository (none for this cell);
- the best code derivable from hosted neighbour codes (232).

It does not exceed the upper bound 822.

pass: true
