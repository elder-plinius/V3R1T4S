# CRITERION verdict: constant-weight-codes, cell A(19,4,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-27T19:39:29Z

## 1. Bank entry (fetched 2026-12-27T19:36Z, raw.githubusercontent.com, HTTP 200)

success_criterion (verbatim):

> Success means an explicit list of M distinct binary vectors of length n, each with Hamming weight exactly w, with all pairwise distances >= d (d even), where M is STRICTLY GREATER (direction: max) than the lower bound shown at verification time in the (n,d,w) cell of https://aeb.win.tue.nl/codes/Andw.html (also checking the mirror cell A(n,d,n-w)), and also strictly greater than any value for that cell in arXiv:2608.13906 (Echols, 124 improved cells), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper. M must not exceed the tabulated upper bound; exceeding it means a bug.

verification_method (verbatim):

> Use an independent script. Store the words as Python ints and assert popcount == w for each, all distinct, and popcount(x ^ y) >= d for all pairs: M^2/2 popcounts, vectorized in numpy (uint64) or with bitset blocks. Re-fetch aeb.win.tue.nl/codes/Andw.html at check time and read the cell. Also check the equivalent cell under complement symmetry, A(n,d,w) = A(n,d,n-w). Claim only if the strict improvement holds.

## 2. Independent check (scratch/mycheck.py, written before reading verify-it-yourself/)

```
$ shasum -a 256 object/A-19-4-7-3327words.txt
85dfb651932b647b45e9a6155d8cee6536d33d7ab9d71e40b40ca88232d9e47d  object/A-19-4-7-3327words.txt
$ python3 -I mycheck.py ../pkg/object/A-19-4-7-3327words.txt
n=19 w=7 M=3327 distinct=3327 min_pairwise_distance=4 pairs=5532801 ok=True
```

Mutation check of my checker (object plus one extra word at distance 2 from word 1): `M=3328 ... min_pairwise_distance=2 ... ok=False` (goes red).

Distance distribution, my own count: `[(4, 180894), (6, 803141), (8, 1945302), (10, 1797727), (12, 719405), (14, 86332)]` (matches the package checker's output). d = 4 is even.

## 3. Brouwer's table (one plain curl, default User-Agent)

```
status=200 size=134062
date: Sun, 27 Dec 2026 19:36:44 GMT
last-modified: Sun, 27 Dec 2026 17:55:02 GMT
46334a0c8d9c17beb9a6aa587c0fefa4d794090b2bb1becccc5122ca12eeee71  andw.html
```

Same Last-Modified and sha256 as the package's RECORD.md fetch of 18:28:40Z.

A(19,4,7) cell (section "Bounds on A(n,4,w)", row 19):

```
<td><a href="cwc/d4/a19.4.7.3317H">3317</a><sup>Ata</sup></td>
```

Label line 239: `Ata: Yair Nik Atala Ríos, email 2026-12-27 with 12 new codes.`

Mirror cell A(19,4,12): the d=4 table has columns w = 3..15 but row 19 has only seven cells (w = 3..9, i.e. w <= n/2); there is no separate w = 12 entry, so the mirror is the same cell, 3317.

Upper bound: the d=4 section header reads "For now, lower bounds only." No upper bound is shown. My packing (first Johnson) bound: each 6-subset lies in at most one codeword, C(19,6)//7 = 3876. 3327 <= 3876.

## 4. arXiv (each PDF fetched once from arxiv.org, all HTTP 200)

- arXiv:2608.13906 (Echols), Table 1: rows have d in {6, 8, 10, 12, 14}; no d = 4 row, so no value for A(19,4,7).
- arXiv:2607.19550 (Lysenstøen): title "A(23,6,10) >= 2979 and A(24,6,10) >= 4214"; no A(n,4,w) mention found in pdftotext output.
- Newer papers from export.arxiv.org API (search "constant weight codes", sorted by submission date, HTTP 200): arXiv:2610.24025 (prescribed-automorphism search), arXiv:2611.24958 (thirteen improved codes, cyclic orbits; its d=4 rows are n = 16, 20, 25, 29, 36..62, none n = 19), arXiv:2612.10234. None contains A(19,4,7) or A(19,4,12) (grep for `(19,4,7)`, `(19,4,12)`, `19 4 7`, and n = 19 table rows).

## 5. Clause by clause

| clause | result |
|---|---|
| explicit list, length 19, weight exactly 7, distinct | yes (3327 distinct, all weight 7) |
| all pairwise distances >= 4, d even | yes (min 4 over 5532801 pairs) |
| M > live lower bound 3317 (A(19,4,7)) | 3327 > 3317, margin 10 |
| mirror A(19,4,12) | same cell (table lists w <= n/2); 3327 > 3317 |
| > any value in arXiv:2608.13906 | no value for the cell |
| > any value in arXiv:2607.19550 | no value for the cell |
| > any value in newer arXiv papers | none found for the cell |
| <= upper bound | none tabulated; 3327 <= 3876 (packing bound) |

## 6. Package's own checks

```
$ PATH=/opt/homebrew/bin:$PATH sh verify-it-yourself/run_checks.sh
...
minimum distance: 4
table lower bound 3317, upper bound 3876, size 3327: margin over the lower bound 10
PASS
== planted bugs (each must be rejected)
... (three planted bugs, each rejected)
PASS
PASS
real 1.158 s; exit=0
```

## 7. Package vs kit/SUBMIT.md section 1 and kit/RULES.md

- README sections What / Check it yourself / Compared to / Not claimed / Credits: present. Check command, expected last line (PASS) and laptop time (about 1 s; measured 1.16 s) present.
- Scope sentence under "## What": says only what is checked (3327 words, length 19, weight 7, min distance 4, above 3317 as fetched, complement corollary, no upper bound shown, Johnson 3876, repo search result). No wider claim.
- INDEX.csv: header `target_id,cell,value,table_value,table_fetched_utc,file,sha256` and one row; cell written `A(19;4;7)`, the same convention as the merged package 2026-12-08-benjamin-meadows-9d56aa59 (`A(75;14;8)`). sha256 in the row matches the object.
- the-record-we-beat/RECORD.md: URL, UTC fetch time, status 200, Date, Last-Modified, ETag, Content-Length, page sha256, extracted cell; no copy of the page. Its sha256 matches my fetch.
- No third-party files: no copy of Porto's or Atala Ríos's code; rebuild downloads the start code. No file over 1 MB. No absolute paths, usernames or emails (grep for `/Users/`, the username, `@host.tld`, `token`, `ghp_`: no hits).
- Rule 4: grep for solved / first ever / breakthrough / world record / cracked / record: one hit, the paper title "Record breaking optimization results..." in Credits (a citation, not a claim). The folder name the-record-we-beat is the kit's own name.
- TROPHY_CASE.md on main: 0 lines naming A(19,4,7) / A(19,4,12).
- Rule 13: see Problems.

## Problems found

1. Rule 13 (credit with links): three Credits lines have no link. Replace them with:
   - `- Denys Piven, pull request #1364 of this repository (https://github.com/elder-plinius/V3R1T4S/pull/1364): ruin and recreate for constant-weight codes (removing the code words that match a random coordinate pattern and re-solving the region as a maximum independent set problem). The program here follows that method in its own implementation.`
   - `- G. Schrimpf, J. Schneider, H. Stamm-Wilbrandt and G. Dueck, Record breaking optimization results using the ruin and recreate principle, J. Comput. Phys. 159 (2000) 139-171, https://doi.org/10.1006/jcph.1999.6413: the ruin-and-recreate principle.`
   - `- D. V. Andrade, M. G. C. Resende and R. F. Werneck, Fast local search for the maximum independent set problem, J. Heuristics 18 (2012), https://doi.org/10.1007/s10732-012-9196-4: the swap moves and perturbation of the independent-set search (the code here is a separate implementation).`
   (Both DOIs resolved at doi.org with HTTP 302 to Elsevier and Springer respectively; PR #1364 read through the API: "[claim] constant-weight-codes: A(26,6,11) >= 12544 (table 12504)", author DenysPiven.) Also in "How it was made", `pull request #1568 of this repository` -> `pull request #1568 of this repository (https://github.com/elder-plinius/V3R1T4S/pull/1568)`, and in "Compared to" the newer papers -> `(arXiv:2610.24025, https://arxiv.org/abs/2610.24025; arXiv:2611.24958, https://arxiv.org/abs/2611.24958; arXiv:2612.10234, https://arxiv.org/abs/2612.10234)`.
2. SUBMIT.md section 1 lists `how-we-built-it/` "plus the run's PREREG.md"; the package has none (also no panel/ and SHA256SUMS, which are added after the gate). Add the run's PREREG.md if one was frozen before the search; if none was, do not write one after the fact; say so in the gate notes. (10 of the 39 merged packages in this family carry a PREREG.md.)

Neither problem touches the criterion.

## Reasoning

The object meets every clause of the frozen success criterion read literally: an explicit list of 3327 distinct weight-7 words of length 19 with all pairwise distances >= 4 (d even), checked by my own script over all 5532801 pairs; 3327 is strictly greater than the live table value 3317 read at 19:36:44 GMT today (the mirror cell is the same table cell); none of arXiv:2608.13906, arXiv:2607.19550 or the three newer constant-weight-code papers gives any value for A(19,4,7) or A(19,4,12); no upper bound is tabulated and 3327 is below the packing bound 3876. The table value moved twice today (3172 -> 3312 -> 3317), so the margin of 10 holds only for the 17:55:02 GMT version, which was still live at my fetch; whoever opens the PR re-reads the cell. The package's wording claims no more than this. The two problems are credit links and a missing optional-in-practice PREREG.md, fixable without changing the claim.

pass: true
