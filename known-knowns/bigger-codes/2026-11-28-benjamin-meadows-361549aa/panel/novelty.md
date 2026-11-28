# NOVELTY verdict: constant-weight-codes, cell A(29,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:21:10Z

## Claim under review

A(29,4,5) >= 4539, object/A-29-4-5-4539words.txt. My own script (my scratch folder, derive.py, written from the definition; I did not open verify-it-yourself/ at any point) printed:

```
object sha256 361549aae402910f2436949c8df2bbd647b677cffe25382c673efa40aef5dfb6
object words 4539 distinct 4539 all weight 5 True mindist>=4 True
```

So M = 4539 for this review.

## 1. Brouwer's table (live fetch)

One plain curl request at 2026-11-28T17:55:12Z (UTC, from `date -u`):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Sat, 28 Nov 2026 17:55:13 GMT |
| Last-Modified | Fri, 27 Nov 2026 22:15:29 GMT |
| ETag | "1fe2e-6614965db526b" |
| Content-Length | 130606 (body 130606 bytes) |
| sha256 of body | c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189 |

This is the same page (same Last-Modified, ETag and sha256) that the claimant recorded in the-record-we-beat/RECORD.md.

The cell, section "Bounds on A(n,4,w)", row 29, column w=5:

```
<td><a href="cwc/d4/a29.4.5.4491H">4491</a><sup>Ad</sup></td>
```

The separate "Bounds on A(n,4,5)" table on the same page also lists `4491<sup>Ad</sup>` for n=29. The table prints w <= n/2 only, so the mirror cell A(29,4,24) is not printed separately; it equals A(29,4,5) by complement. Label Ad: "Peter Adel, email 2026-11-09 with 13 new codes." The d=4 section says "For now, lower bounds only. Optimum values are indicated by a dot" (no dot on this cell), and the page states "For n > 28 unmarked upper bounds are from the Johnson bound": floor(29 * A(28,4,4) / 5) = floor(29 * 819 / 5) = 4750 (computed). 4539 > 4491 (margin 48) and 4539 <= 4750.

I downloaded the hosted record code cwc/d4/a29.4.5.4491H (HTTP 200, Last-Modified Mon, 09 Nov 2026 17:58:39 GMT, sha256 ae35b8a3219274eed98a896adbc7eb7aa5b7e7005294c33446eb2003a0727b44): 4491 distinct words of weight 5, length 29, minimum distance >= 4 by my check. 168 words of it appear literally in the claimed object.

## 2. Literature

- arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search", abs HTTP 200, HTML HTTP 200). I parsed Table 1 from the HTML version: 124 rows, none with d = 4. The rows with n = 29 are (29,8,7), (29,10,8), (29,12,10), (29,12,13), (29,12,14), (29,14,13). No value for A(29,4,5).
- arXiv:2607.19550 (Lysenstøen, abs HTTP 200): the abstract and the table's note cover d = 6 cells (A(23,6,10), A(23,6,11), A(24,6,8), A(24,6,10)) and A(32,8,8). No value for A(29,4,5).
- arXiv search (export API, abstracts containing "constant weight codes" and "constant-weight code", sorted by submission date, both HTTP 200). Entries from 2025 and 2026 that report constant-weight lower bounds and that I checked:
  - arXiv:2611.24958 (Peter Rafat Adel Iskandar, "Thirteen Improved Binary Constant-Weight Codes with Explicit Cyclic Orbit Certificates", HTML HTTP 200). Its Table 1 row for this cell is `29 4 5 4,466 4,491 3^9,1^2 1,503 4,750`, so this paper is the source of the table's 4491 (label Ad). Its value is 4491 < 4539.
  - arXiv:2610.24025 (Dzoba): A(n,6,w) cells only, per its abstract.
  - arXiv:2611.03682 (Lin): weight-8, distance-8 codes for kissing numbers, per its abstract.
  - arXiv:2611.00173 (Chang): an upper bound for A(19,6,8).
  The other hits (Steiner systems, subfield metric, insertion-deletion, B_2 codes, nonbinary envelopes and so on) do not tabulate binary A(n,4,w) lower bounds.
- Casey Race, zenodo record 24544651 (the table's Ra reference links straight to it, so I read it through the zenodo API, HTTP 200): title "Thirty-Six Improved Lower Bounds for Binary Constant-Weight Codes A(n, 4, w) (24 ≤ n ≤ 30) ...", 2026-11-25. Its description gives the range as "24 ≤ n ≤ 30 and 7 ≤ w ≤ 15", which does not include w = 5. In the live table no Ra label appears on the w = 5 column.
- Classical constructions: the table's own n = 29, w = 5 history is the Ad entry (4466 before it, per Adel's Table 1). Graham-Sloane partition count for n = 29 prime: C(29,5)/29 = 4095. The lengthened and shortened neighbours are in section 4. None reaches 4539.

## 3. Repository elder-plinius/V3R1T4S

- TROPHY_CASE.md on main (raw, HTTP 200): no A(29,4,5) or A(29,4,24) entry. Its constant-weight rows are d >= 6.
- known-knowns/bigger-codes/INDEX.csv on main (raw, HTTP 200, 31 lines): no row with d = 4.
- GitHub issue/PR search API, query "A(29,4,5)" in the repository: total_count 0. A control query "A(29,10,8)" found PR #1264, so the search does work on titles of this form. A second query "29,4,5" also gave total_count 0.
- Pull list API (state=all, 100 per page): pages 1-9 returned HTTP 200 and covered PRs #325 to #1271. No title names A(29,4,5). Page 10 answered 403 (rate limit), and I stopped there as the rules require. PRs #1-#324 were therefore covered only by the search API (count 0 above), not by the list scan.

## 4. Derived codes from neighbouring cells

Files downloaded once each from aeb.win.tue.nl/codes/cwc/d4/:

| cell | table value | hosted file | result for (29,4,5) |
|---|---|---|---|
| (28,4,5), lengthen with a 0 column | 3822 Can | a28.4.5.3822H (HTTP 200, sha256 dd5d12e6...9735; 3822 words, w=5, d>=4 checked) | 3822 |
| (28,4,4), lengthen with a 1 column | 819 (exact, w=4 values all known) | none needed | 819 |
| (30,4,5), shorten keeping 0 | 5148 s | no file linked | see the next row |
| (31,4,5) i31.5 (orbit file, two steps) | 6138 g | i31.5 (HTTP 200, sha256 55598e08...3b0e) | expanded to 6138 words, w=5, d>=4. The best single coordinate gives 5148, exactly the table's (30,4,5) value. The best pair of zero coordinates gives **4290** |
| (30,4,6), shorten keeping 1 | 21931 p | no file linked | not computable from a hosted file. The averaging bound is floor(21931*6/30) = 4386 |
| mirrors (complements) | the table prints w <= n/2 only | | complement cells reduce to the same rows above |

Largest derived value found from hosted files: 4290 (the table's own 4491 code is larger still). Both are below 4539.

## Problems found

None that affect novelty. Limits of the check: (a) the (30,4,6) = 21931 partition code and the (30,4,5) = 5148 code have no hosted file, so the shortening of 21931 at its best coordinate could not be computed (its averaging value is 4386). (b) The PR list scan stopped at a 403 rate limit, so the oldest 324 PRs were checked only through the search API. That search returned 0 and its control query found the expected PR.

## Reasoning

The live table (identical bytes to the claimant's snapshot) gives 4491 with Johnson upper bound 4750. The source behind 4491 (Adel, arXiv:2611.24958) gives 4491. Echols, Lysenstøen, Race's zenodo record and the other recent arXiv papers give no value for this cell. The repository holds no equal or larger claim. No derived code from the hosted neighbouring files reaches 4539. M = 4539 is strictly greater than every published value I found and does not exceed 4750.

pass: true
