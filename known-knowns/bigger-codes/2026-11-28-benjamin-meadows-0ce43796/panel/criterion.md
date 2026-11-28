# CRITERION verdict: constant-weight-codes, cell A(28,10,14)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:23:36Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-11-28T18:21:35Z, HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- One entry with id constant-weight-codes. A program in my scratch folder compared its fields with the brief's quoted text: `success_criterion identical 582 582`, `verification_method identical 413 413`. The criterion this review applies is the bank's live text.

## 2. Own all-pairs check (written from the verification method before I read verify-it-yourself/)

I wrote my own checker in my scratch folder (standard-library Python, run with `-I`). It reads each line as a Python int and asserts length 28, the 0/1 alphabet, popcount == 14 and distinctness, then computes popcount(x ^ y) for every pair. Output:

```
sha256 0ce43796a1f9b8f4d26fdbd9f9d5e59446efd4c958ee2de19a30030a59c69b46
M 828 pairs 342378 min distance 10 ok True
```

The sha256 matches the claim, INDEX.csv and README.md. M = 828 and the minimum distance is 10, which meets d = 10. After this I read verify-it-yourself/run_checks.sh. It passes 828, 817, 2628 and the same sha256 to its checker, which is consistent with my numbers. I did not rely on it.

## 3. Table cell

- Fetched https://aeb.win.tue.nl/codes/Andw.html once with curl at 2026-11-28T18:21:39Z, HTTP 200, Last-Modified Fri, 27 Nov 2026 22:15:29 GMT, ETag "1fe2e-6614965db526b", Content-Length 130606, sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189. This is the same page, byte for byte, as the one the-record-we-beat/RECORD.md records from 2026-11-28T17:43:24Z, so the table had not changed by the time I checked.
- Section "Bounds on A(n,10,w)", row `<th>28</th>`. The cells run w = 6, 7, ..., 14, and the ninth cell (w = 14) is `<td><a href="cwc/d10/a28.10.14.817H">817</a><sup>Ol</sup>-2628<sup>KKT</sup></td>`. Lower bound 817, upper bound 2628.
- Mirror cell: n - w = 14 = w, so A(28,10,n-w) is the same cell. The page lists w only up to n/2, so no second cell exists. I considered it, and it gives the same bound 817.
- d = 10 is even. 828 > 817, a strict improvement of 11 words. 828 <= 2628. As a further check, the recursive Johnson bound I computed is 10238, so 828 is under that too. The 4-only rule does not apply because d = 10 and the table prints an upper bound.
- Legend: `KKT: Byung Gyun Kang, Hyun Kwang Kim & Phan Thanh Toan`, citing arXiv:1108.5104v1. `Ol:` reads `Antoine Olivier, emails 2026-10-10/19/22, with 2+10+3 new codes.`

## 4. arXiv values for the cell

- arXiv:2608.13906 (Echols), abs page HTTP 200; HTML full text (https://arxiv.org/html/2608.13906, HTTP 200). Its table row for this cell reads `28 10 14 812 814 +2`. 828 > 814.
- arXiv:2607.19550 (Lysenstoen), abs page HTTP 200, HTML HTTP 200. The abstract names A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8). A text search for an A(28,10,...) cell found nothing, so the paper gives no value for this cell.
- Newer papers: one arXiv API query for "constant-weight codes" sorted by submission date (https, HTTP 200; the http form answered 301). Of the newer papers that report lower bounds, I read the full text of three. arXiv:2610.24025 covers only d = 6 cells and A(28,8,6) and A(29,8,8). arXiv:2611.03682 covers only A(32..39,8,8). arXiv:2611.24958 covers 13 cells with d in {4,6} and w <= 7. None gives a value for A(28,10,14). One limit applies here: the query covers papers whose metadata contains that phrase, as of this check.

## 5. Package text

- Scope sentence (first paragraph under "## What"): 828 distinct words, length 28, weight 14, minimum distance 10, above lower bound 817 and not above upper bound 2628, as recorded at the 17:43:24Z fetch. Every part of it matches my checks, and it claims nothing beyond them.
- Other facts I checked:
  - The 342378 pairs and the 11-word margin match my checks.
  - The start-code URL answered HTTP 200 with sha256 7d6670ee15184f18d8374e7d11c7fc92c0bc000c0501e0d259368f01f8e51db7, Last-Modified Mon, 19 Oct 2026 08:22:42 GMT and Content-Length 6545, all as in RECORD.md. It holds 817 distinct weight-14 words.
  - "shares 719 of its 828 words with the start code": my count, reading the hex words most significant bit first, is 719.
  - Echols lists 814 for the cell: confirmed.
  - Lysenstoen lists no value: confirmed.
  - The table credits 817 to Antoine Olivier: confirmed.
  - The KKT names and arXiv id: confirmed.
  - "907 CPU seconds": how-we-built-it/logs/original-runs.tsv sums to cpu_s 907.3 over 11 rows, which agrees with the package's own log. I did not re-run the search.
- Credits: the start code's author and the table entry's author (Antoine Olivier), the method's authors (Rosin, arXiv:2603.00174 and the CWBC repository; Echols, arXiv:2608.13906), the table (A. E. Brouwer) and the upper-bound authors (KKT) are all credited.
- A scan for overstated words ("solved", "first ever", "breakthrough", "world record", "unprecedented", "novel") found only "novelty review" in HOW_WE_FOUND_IT.md, which is not a claim. "## Not claimed" disclaims optimality, a new method, maximality and a symmetry group, and states that the code was not yet in Brouwer's table.

## Problems found

None material. Two cosmetic notes, neither of which affects the claim:
- README.md says "(so also A(28,10,14) at least 828 by complement)" and "its complement cell A(28,10,14)". The mirror cell is the same cell here because w = n/2, so these phrases are redundant but true.
- HOW_WE_FOUND_IT.md refers to "the novelty review in panel/", a folder the package does not contain.

## Reasoning

The object is an explicit list of M = 828 distinct length-28, weight-14 binary vectors with all pairwise distances >= 10 (d even). M is strictly greater than the lower bound 817 shown in the (28,10,14) cell of the live table, whose mirror is the same cell. M is also strictly greater than the only arXiv value found for the cell (Echols, 814), and it does not exceed the tabulated upper bound 2628. The package's scope sentence and its checkable statements agree with the object and the live pages, the required parties are credited, and no overstated wording is used.

pass: true
