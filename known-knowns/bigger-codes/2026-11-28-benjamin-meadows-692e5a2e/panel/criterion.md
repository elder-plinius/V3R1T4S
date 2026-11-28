# CRITERION verdict: constant-weight-codes, cell A(31,10,14)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:51:04Z

## 1. Bank entry

One plain curl request to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-11-28T18:48:18Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2, 6427050 bytes.

Exactly one entry has id constant-weight-codes. A program compared its fields with the two `> ` quoted lines of my brief, string equality:

```
success_criterion identical: True len 582 582
verification_method identical: True len 413 413
```

So the criterion I judge against is the bank's own text, character for character.

## 2. My own all-pairs check

I wrote this check (my scratch folder, mycheck.py, Python standard library, words as Python ints, popcount by `bin(x).count('1')`, every pair) from the verification method before opening verify-it-yourself/. Output on object/A-31-10-14-1771words.txt:

```
sha256 692e5a2e405f25ebafdc6df0f360e4febff9d0228a7fa5639694f87f49252003
bad_lines 0
M 1771
all_weight_w True
distinct True
min_distance 10
pairs 1567335
d_even True
johnson_recursive(n,d,w) 38931 johnson_recursive(n,d,n-w) 67673
PASS
```

The sha256 matches the claim. Every line after the `#` header line is 31 characters of 0/1. My distance distribution (10:132433 12:264204 14:331975 16:455341 18:258381 20:104812 22:16355 24:3104 26:379 28:351) is identical to the one in RUN_IT_YOURSELF.md. Only after this did I read and run verify-it-yourself/run_checks.sh; its last line was PASS, and its three planted-bug cases were each rejected. It wrote nothing into the package (temporary directory, removed).

## 3. The live table cell

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html at 2026-11-28T18:48:19Z: HTTP 200, 130606 bytes, sha256 c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189. That hash is the same as the one recorded in the-record-we-beat/RECORD.md, so the page did not change between the claimant's fetch and mine.

Section "Bounds on A(n,10,w)". The column header runs w = 6..16, row n = 31 starts at w = 6, and the ninth cell (w = 14) is:

```
<td><a href="cwc/d10/a31.10.14.1539H">1539</a><sup>E</sup>-13519<sup>Po</sup></td>
```

- Lower bound 1539, label E = "William Echols, arXiv:2608.13906 (with 126 new codes)" in the page's legend.
- Upper bound 13519, label Po = Sven Polak, arXiv:1703.05171.
- 1771 > 1539 (strictly, margin 232). 1771 <= 13519. Not above the tabulated upper bound, so there is no sign of a bug. The d = 10 table prints an upper bound, so the Johnson bound is not needed. I computed it anyway (recursive Johnson bound 38931), and 1771 is below it too.
- d = 10 is even.
- Mirror cell: the table lists only w <= n/2, so A(31,10,17) has no separate entry. Its value is the same cell by complementation. The package states this, in README.md ("A(31,10,14) = A(31,10,17)" in the comparison table) and in RECORD.md.

## arXiv values for the cell (part of the criterion)

All one plain request each, all HTTP 200:
- https://arxiv.org/abs/2608.13906 and https://arxiv.org/html/2608.13906v1 (Echols, fetched 2026-11-28T18:49:18Z / 18:49:25Z). The improvements table has the row `31 10 14 1538 1539 +1`, so Echols' value for this cell is 1539. 1771 > 1539.
- https://arxiv.org/abs/2607.19550 (Lysenstøen): the abstract names only d = 6 cells (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)). It gives no value for A(31,10,14).
- Newer arXiv papers: one arXiv API query for the phrase "constant weight codes" / "constant-weight codes", sorted by submission date (the http URL answered 301, so I made one request to the https URL: 200, sha256 bd576102848acbc5c6f4cbea5ae291ae01284cd67b3e66540436e35297d963f7). Papers after 2608.13906 that give lower bounds:
  - 2610.24025: d = 6 cells only.
  - 2611.03682: weight 8, distance 8 codes.
  - 2611.24958: thirteen cells. I fetched its HTML once, and Table 1 lists only d = 4 and one d = 6 cell, none with d = 10.
  - 2611.00173: an upper bound for A(19,6,8).

  None gives a value for A(31,10,14). The live table (Last-Modified Fri, 27 Nov 2026 per RECORD.md) also shows 1539.

So 1771 is strictly greater than every value I could find for this cell.

## 4. Package statements checked

- Scope sentence (first paragraph under "## What"): it claims 1771 distinct words of length 31 and weight 14 with minimum distance 10, the complement statement for A(31,10,17), and a size above lower bound 1539 and not above upper bound 13519 in the table fetched at 2026-11-28T17:43:24Z. Each part matches my checks and the live page. It claims nothing more.
- Start code: one curl request to https://aeb.win.tue.nl/codes/cwc/d10/a30.10.14.1467H at 2026-11-28T18:50:22Z. HTTP 200, sha256 b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3 (same as RECORD.md and RUN_IT_YOURSELF.md). It holds 1467 words, all of weight 14. I read them as 30-bit big-endian words and appended a 0, and 1177 of them occur in the object. That matches "shares 1177 of its 1771 words with the start code".
- "232 chained runs", "1683 CPU seconds": how-we-built-it/logs/original-runs.tsv has 232 rows, all FOUND, sizes 1540 to 1771, and the cpu_s column sums to 1683.1. 1540 + 231 = 1771 agrees with "the first grew the start to 1540 words, each later run added one word". I did not run the rebuild myself; that is another role's check. The log how-we-built-it/logs/rebuild-run.log ends with a byte-for-byte match and PASS.
- Credits:
  - start code: Jordan Boisclair, label Bo, with emails 2026-08-22, 2026-08-30, 2026-11-20, as in the page legend.
  - table entry: William Echols.
  - methods: Christopher D. Rosin, arXiv:2603.00174 (legend R in the table confirms the arXiv number) for the bit-swap tabu search, and Echols, arXiv:2608.13906 for the seeded variant.
  - upper bound: Polak.
  - comparison: Lysenstøen.
- Words: a case-insensitive grep of the .md, .csv and .txt files for solved, first ever, breakthrough, world record, record-breaking and unprecedented found nothing. "Optimal" appears only in the negations "Not an optimal code" and "Not optimal".
- "## Not claimed" disclaims optimality, maximality, symmetry, other cells and a new method, and says the code is not yet in the table. All consistent with what I saw.
- "Echols ... lists 1539 for this cell": confirmed in the paper's HTML table. "Lysenstoen ... lists no value for it": consistent with the abstract (d = 6 only). I did not read that paper's full text.

## Problems found

None material. Two small points:
- HOW_WE_FOUND_IT.md refers to "the novelty review in panel/", which is not in the package as I received it. That file is labelled contributor text, unverified, and the reference does not affect the claim.
- README.md compares only against Echols and Lysenstøen, not against "any newer arXiv paper". My own search found no newer value for the cell, so the criterion still holds.

## Reasoning

The object is an explicit list of M = 1771 distinct binary vectors of length 31 and weight 14 with all pairwise distances >= 10, and d is even. M is strictly greater than the lower bound 1539 in the live (31,10,14) cell. The mirror cell is the same cell by complementation and was considered. M is strictly greater than Echols' 1539, Lysenstøen gives no value, and no newer arXiv paper I found gives one. M does not exceed the tabulated upper bound 13519. The package's checkable statements are true, and the scope sentence claims no more than that.

pass: true
