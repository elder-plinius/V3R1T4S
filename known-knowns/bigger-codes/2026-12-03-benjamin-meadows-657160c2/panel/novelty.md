# NOVELTY verdict: constant-weight-codes, cell A(30,10,10)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-03T23:13:01Z

## Claim under review

A(30,10,10) >= 377, object file object/A-30-10-10-377words.txt. Its sha256 by `shasum -a 256` is 657160c246348eb5b37b3c07fbac8636cfa5cd04c359dfdfbd5577233835a726, which matches the brief.

Before opening verify-it-yourself/, I checked the object with my own script written from the definition (my scratch folder, owncheck.py). I never read the claimant's checker. Output: `M 377 distinct 377 weight 10 all mindist 10`. All 377 rows are 30 characters long and use only 0 and 1.

## 1. Brouwer's live table

I fetched it with one plain curl request at 2026-12-03T23:08:54Z (from `date -u`).

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| HTTP status | 200 |
| Date | Thu, 03 Dec 2026 23:08:54 GMT |
| Last-Modified | Thu, 03 Dec 2026 01:01:20 GMT |
| ETag | "1ffbc-661b04c34d3ef" |
| Content-Length | 131004 (body is 131004 bytes) |
| sha256 of body | 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7 |

This is the same page the claimant fetched: the sha256, Last-Modified and ETag all match the-record-we-beat/RECORD.md.

The cell is in section "Bounds on A(n,10,w)", row n=30, column w=10:

```
<td><a href="cwc/d10/a30.10.10.373H">373</a><sup>Cha</sup>-1569</td>
```

- Lower bound 373. The label Cha is defined on the page as: "Cha: Jiang Chang, A new upper bound for A(19,6,8), arXiv:2611.00173. New upper bounds for A(18,6,7), A(19,6,7), A(19,6,8), email 2026-11-05. Several upper and lower bounds, including A(64,10,6) = 128, email 2026-11-10." The 373 is credited to Chang's email. The arXiv paper is about A(19,6,8) only; I read its abstract.
- Upper bound 1569, with no label. The page says: "For n > 28 unmarked upper bounds are from the Johnson bound."
- Mirror cell A(30,10,20): the d=10 table only has columns w = 6..16, so the mirror is not printed separately. The cell above covers it through A(n,d,w) = A(n,d,n-w).
- The page has no other note that names A(30,10,10).

M = 377 > 373 and 377 <= 1569.

## 2. arXiv

- **Echols, arXiv:2608.13906.** I read the HTML full text. Its Table 1 has 124 new cells. The only d=10 cells at n=30 are A(30,10,11) (504 -> 512) and A(30,12,10) (98 -> 101). There is no A(30,10,10) row. Table 2 is about kissing numbers. The paper's code repository is github.com/williamechols/cwc-seeded-tabu-search. One API tree request returned HTTP 200 with 140 paths, not truncated. The only file names containing both 30 and 10 are codes/30_10_11_512.txt, codes/30_12_10_101.txt and codes/32_10_9_305.txt. None is for this cell.
- **Lysenstoen, arXiv:2607.19550.** The abstract lists A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8), all with d=6. Nothing for this cell.
- **arXiv searches.** I ran two searches sorted by newest first, size 50: "constant weight codes" and "constant-weight code". Both returned the same set of IDs. The 2025-2026 papers that give A(n,d,w) values:
  - 2611.24958 (Iskandar, 13 codes): its table lists d=4 and d=6 cells only.
  - 2610.24025 (Dzoba): A(n,6,w) cells only.
  - 2611.03682 (Lin): weight 8, distance 8 codes for kissing numbers.
  - 2611.00173 (Chang): an upper bound for A(19,6,8).
  - 2603.00174 (Rosin): its HTML tables have no (30,10,10) row.

  The other hits are not tables of binary constant-weight lower bounds: generalized Steiner systems, the subfield metric, Johnson-type bounds, token graphs, Lee spheres, nonbinary envelopes, insertion-deletion codes and others.
- **Papers citing Echols** (Semantic Scholar API, HTTP 200): 2611.24958, 2611.03682, 2610.24025 and 2609.35051. The last is about kissing numbers, and its abstract lists no constant-weight cell values. None of them has a value for this cell.
- **Recent sources in the table's reference list** (Pl, Pil, Ra, Ra2, Riy, Rod, Di, Cha, and others): their contributions are already folded into the live cells. The only label on this cell is Cha. No other source on the page claims this cell.

## 3. The V3R1T4S repository (main branch, fetched 2026-12-03T23:11:37Z)

- TROPHY_CASE.md: HTTP 200, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113. A grep for A(30,10,10) or A(30,10,20) in any form found nothing.
- known-knowns/bigger-codes/INDEX.csv: HTTP 200, sha256 e7ed745ea3299877231732acb040b97d5e7953c04ef7a76f228856d3b92e2ff7. It has 30 cells and none has d=10. A(30,10,10) is not among them.
- Pull requests:
  - Three unauthenticated GitHub search-API requests got HTTP 403 (rate limit). I stopped using those URLs.
  - The plain pulls web page (HTTP 200) loads its results client-side and has no PR data in the HTML.
  - I then used the GitHub search through a read-only authenticated search tool:
    - `"30,10,10" in:title,body` returned 0 results. As a control, the same form for `"26,6,9"` found PR #352.
    - `"constant-weight-codes" in:title` returned all 65 matching PRs, open and closed. No title names A(30,10,10) or A(30,10,20). The d=10 claims at n=30-31 are A(30,10,13), A(31,10,14) and A(31,10,9).

  There is no existing or pending claim on this cell in that repository.

## 4. Codes derived from neighbouring hosted codes

I downloaded each file once from https://aeb.win.tue.nl/codes/cwc/d10/, and every request returned HTTP 200. The files list generator permutations and orbit representatives. I expanded the orbits with my own script (my scratch folder, derive.py and derive2.py). The correct reading turned out to be "character i is coordinate n-1-i". Read that way, every file reproduces its table size with weight and minimum distance 10. The direct reading gave minimum distance 6, so I rejected it.

| neighbour cell (table value, file) | expanded size, mindist | operation to (30,10,10) | best size |
|---|---|---|---|
| (29,10,10) = 266, i29.10 | 266, 10 | append a 0 column | 266 |
| (29,10,9) = 168, i29.9 | 168, 10 | append a 1 column | 168 |
| (31,10,10) = 465, i31.10 | 465, 10 | keep words with 0 at the best coordinate | 315 |
| (31,10,11) = 651 (label s, no file hosted) | rebuilt from i32.11 (992, mindist 10); one keep-0 shortening gives 651, matching the table | then keep 1 at the best coordinate (all ordered pairs) | 231 |
| (32,10,12) = 1395, i32.12 | 1395, 10 | keep 1, then keep 1 (all ordered pairs) | 187 |

sha256 of the downloaded files:

- i29.10: 9603d8ee21a11154aa8db937c55d64afc2d2fe2e1827a396c716f19f2ad3db8e
- i29.9: 9f4353c5b796d4abdcea7726a711f303e175fe52f0a316f86e8069dc679e3c99
- i31.10: b10414c7dba84dc41b1d172d6be6ab2b79cc077c53266d0069506da6b4f5f71a
- i32.11: c827557647d7caea77b9b2d487e3950e84f1f5109816c63ed49aeb3379ac5595
- i32.12: a103eb7aa941472905399441dd466f01390c0a082846cc0bbc5c0c2ff9d509dc

The largest derived value is 315, below both the table's 373 and the claimed 377. The cell's mirror is not tabulated separately, and the d=10 table lists w <= 16 only, so no further complement cases apply.

## Problems found

None that affect novelty. One procedural note: the unauthenticated GitHub search API refused with 403 (rate limit). The PR check was completed through an authenticated read-only GitHub search instead, with no retry of the refused URLs.

## Reasoning

M = 377 is above:

- the live table lower bound 373 (page sha256 6cc81705..., Last-Modified 03 Dec 2026 01:01:20 GMT)
- every value found in Echols, Lysenstoen and the newer arXiv papers (none lists this cell)
- every claim in V3R1T4S (none for this cell)
- every code derived from the neighbouring hosted codes (at most 315)

It does not exceed the Johnson upper bound 1569. The size is new as of this check.

pass: true
