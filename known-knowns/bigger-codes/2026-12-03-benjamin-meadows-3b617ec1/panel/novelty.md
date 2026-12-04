# NOVELTY verdict: constant-weight-codes, cell A(28,8,10)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-04T03:18:10Z

## Claim under review

A(28,8,10) >= 2175, object file object/A-28-8-10-2175words.txt. Its sha256 as I computed it:

```
3b617ec16b94f84e38dcde9cda6f25ced95fd47fda3e1db0f9736dd8534cc6e0  object/A-28-8-10-2175words.txt
```

This matches the hash in the brief and in the package name.

## 1. Brouwer's live table

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, made at 2026-12-04T03:15:37Z (from `date -u`). I saved the headers and body in my scratch folder.

```
HTTP status: 200
date: Fri, 04 Dec 2026 03:15:38 GMT
last-modified: Thu, 03 Dec 2026 01:01:20 GMT
content-length: 131004
etag: "1ffbc-661b04c34d3ef"
sha256: 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7
```

The page is byte-identical to the claimant's fetch: the sha256, ETag and Last-Modified all match the-record-we-beat/RECORD.md.

The cell is in section "Bounds on A(n,8,w)", row n = 28 (page line 1584):

```
<td><a href="cwc/d8/a28.8.10.2167H">2167</a><sup>Sma</sup>-7016<sup>S</sup></td>
```

- The lower bound is 2167, with label Sma: Basma Smart, email 2026-11-24 "with 21 new codes".
- The upper bound is 7016, with label S: Alexander Schrijver, "New code upper bounds from the Terwilliger algebra and semidefinite programming", IEEE Trans. Inform. Theory 51 (2005) 2859-2866.
- The mirror cell A(28,8,18) is not printed separately. The row stops at w = 14 = n/2.

Every mention of the cell on the page (`grep -n '28,8,10\|28,8,18'`):

- line 414: a 1997 reference shows A(28,8,10) >= 1820.
- line 1615, inside an HTML comment: BSSS has A(28,8,10) >= 1806.
- lines 1631-1634: A(28,8,10) >= 2067 came from polishing the 2028 code found by [R].

All of these are below 2167. None of the page's notes names a value for A(28,8,18).

## 2. arXiv papers

- **Echols, arXiv:2608.13906.** I fetched the abstract and the HTML full text (HTTP 200). The Table 1 row reads `28 8 10 2067 2103 +36`, so the paper's value for the cell is 2103. The paper's data repository is github.com/williamechols/cwc-seeded-tabu-search. One GitHub API tree request (HTTP 200, not truncated, 140 entries) lists exactly one file for the cell: `codes/28_8_10_2103.txt`. The repository's value is therefore also 2103.
- **Lysenstoen, arXiv:2607.19550.** I fetched the abstract and the HTML full text (HTTP 200). The paper covers d = 6 cells (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)). A search of its text for A(28,8,10), A(28,8,18) or "28 8 10" found nothing. It gives no value for this cell.
- **Newer papers.** I ran two arXiv searches sorted by announcement date: "constant weight codes" and "constant-weight code", search type all, size 50. Both returned HTTP 200. The first was sent with a redundant path segment (`/a/../search/`) and returned the normal search page. Both lists end with 2611.26226 (19 November 2026) as the newest entry. The relevant newer papers, each fetched as abstract plus HTML full text (all HTTP 200) and searched for the cell:
  - 2611.24958 (thirteen improved codes with cyclic orbit certificates): no value for this cell.
  - 2610.24025 (prescribed-automorphism search): no value for this cell. Its tables cover d = 6 cells and A(28,8,6).
  - 2611.03682 (kissing numbers in dimensions 32-39): only A(n,8,8) values. No value for this cell.
  - 2603.00174 (Rosin, Table 1): the row `28 8 10 1867 2028` gives 2028.
- **Papers citing Echols.** I queried the Semantic Scholar citations API for arXiv:2608.13906 once. It returned HTTP 429, so I stopped for that URL. The date-sorted arXiv searches above are what covered newer papers.
- **Recent sources named by the live table.** The only recent label on this cell is Sma, which is the current lower bound of 2167 itself. No other reference entry on the page mentions A(28,8,10) or A(28,8,18) (grep above).

The largest published value I found anywhere is 2167, from the live table.

## 3. V3R1T4S repository

- TROPHY_CASE.md (raw.githubusercontent.com, main, HTTP 200, 31306 bytes): grep for 28,8,10 / 28,8,18 / 28-8-10 / 28_8_10 / 28.8.10 / "(28, 8" finds only rows 17-20. Those rows are A(28,8,9), A(28,8,11), A(28,8,12) and A(28,8,14).
- known-knowns/bigger-codes/INDEX.csv (main, HTTP 200, 7579 bytes): the same grep finds only A(28,8,9), A(28,8,11), A(28,8,12) and A(28,8,14). There is no row for A(28,8,10).
- Pull requests, via the GitHub search API, one request per query, both HTTP 200:
  - `repo:elder-plinius/V3R1T4S is:pr "28,8,10"` returned total_count 0.
  - `repo:elder-plinius/V3R1T4S is:pr constant-weight` returned total_count 74 (incomplete_results false, all 74 listed). I read every title. None names A(28,8,10) or A(28,8,18), with or without spaces. The nearest titles are A(27,8,10) (#57, #438) and A(28,8,11) (#440).

No equal or larger claim on this cell exists in the repository.

## 4. Codes derived from neighbouring hosted cells

I wrote my own checker (cw.py in my scratch folder) from the definition before looking at verify-it-yourself/. I never read the claimant's checker. My checker tests weight, distinctness and every pairwise distance. Three planted bugs each made it report `valid=False`:

- one bit flipped: wrong weight 1
- one word duplicated: distinct False
- one word inserted at distance 2: min_distance 2

Hosted neighbours, each downloaded once from https://aeb.win.tue.nl/codes/cwc/d8/:

| source cell (table entry) | file | HTTP | sha256 | derivation | result for (28,8,10) |
|---|---|---|---|---|---|
| A(27,8,10) = 1765 (Sma) | a27.8.10.1765H | 200 | 5fbcf9c68aa850c490cfdfa09bc06b304a84bd1bbf372b87c12aa0dc664a7c77 | append a 0 column | 1765, checked valid |
| A(27,8,9) = 1054 (Ha) | a27.8.9.1054H | 200 | 19d7ca767f40e0327815b3174cb75326de68bec3b4888447a6b3d120bb568811 | append a 1 column | 1054, checked valid |
| A(29,8,10), A(29,8,11) | none | - | - | shorten | not available |

My checker's output for the two derived codes:

```
n=27 d=8 w=10 M=1765 wrong_weight=0 distinct=True min_distance=8 valid=True
n=28 d=8 w=10 M=1765 wrong_weight=0 distinct=True min_distance=8 valid=True
n=27 d=8 w=9 M=1054 wrong_weight=0 distinct=True min_distance=8 valid=True
n=28 d=8 w=10 M=1054 wrong_weight=0 distinct=True min_distance=8 valid=True
```

Lengthening does not depend on the coordinate chosen, so the "best coordinate" is moot.

The shortening sources do not exist on the page. The d = 8 grid "Bounds on A(n,8,w)" ends at row n = 28. For n >= 29 the page has separate tables only for w = 5, 6, 7 and 8 (hosted a29.8.5.36, a29.8.6.137H, a29.8.7.352H, a29.8.8.1069H). No hosted code exists for (29,8,10) or (29,8,11), or for their complements (29,8,19) and (29,8,18).

The complement mirrors (27,8,17) = (27,8,10) and (27,8,18) = (27,8,9) give the same sizes. The largest derived value is 1765, below 2167 and below M = 2175.

## The object's size and validity (cross-check)

My checker on object/A-28-8-10-2175words.txt:

```
n=28 d=8 w=10 M=2175 wrong_weight=0 distinct=True min_distance=8 valid=True
```

M = 2175 is not above the upper bound 7016.

## Problems found

None that affect novelty. One supplementary lookup failed: the Semantic Scholar list of papers citing Echols returned HTTP 429, and I did not retry it. The date-sorted arXiv searches above covered newer papers.

## Reasoning

M = 2175 is strictly greater than every value I found for this cell:

| source | value for A(28,8,10) |
|---|---|
| Live table lower bound (Sma) | 2167 |
| Echols paper and repository | 2103 |
| Polished value in the table notes | 2067 |
| Rosin | 2028 |
| Older page notes | 1820, 1806 |
| Best derived code from hosted neighbours | 1765 |
| Lysenstoen and the newer arXiv papers checked | none |
| V3R1T4S repository | none |

M is also at or below the upper bound 7016, and the object is a valid code under my own check. The margin over the live table is 8 words.

pass: true
