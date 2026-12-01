# NOVELTY verdict: constant-weight-codes, cell A(24,10,10)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:40:47Z

## Claim under review

A(24,10,10) >= 76, object object/A-24-10-10-76words.txt. `shasum -a 256` of the object: `9cdd0ee33957f43a3a0de83a0ba7dfc12f80900e283d3154575e4a9caa0c2be9` (matches the claim). I wrote my own check from the definition before opening anything in verify-it-yourself/ (I did not open the claimant's checker at all): Python ints, weight, distinctness, all pairs. Output: `M 76 mindist 10 pairs 2850`.

## 1. Brouwer's table (live fetch)

One plain curl request, started 2026-12-01T03:35:43Z (from `date -u`).

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Tue, 01 Dec 2026 03:35:44 GMT |
| Last-Modified | Mon, 30 Nov 2026 16:59:23 GMT |
| ETag | "1feb5-6618154ef9d4e" |
| Content-Length | 130741 (file size 130741 bytes) |
| sha256 | eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef |

This is byte-identical to the page recorded in the-record-we-beat/RECORD.md (same sha256, ETag and Last-Modified).

Cell, section "Bounds on A(n,10,w)", row n = 24, column w = 10 (page line 2229):

```
<td><a href="cwc/d10/i24.10">72</a><sup>c</sup>-170<sup>KKT</sup></td>
```

Lower bound 72, label c ("c: circulant, or code with cyclic group." under Constructions; no author or reference attached). Upper bound 170, KKT (Kang, Kim and Toan, arXiv:1108.5104). The mirror cell A(24,10,14) is not printed separately: the d=10 table stops at w = 12 for n = 24 (columns w <= n/2), so the w=10 cell covers both. No note on the page names A(24,10,10) or A(24,10,14): `grep '24,10,1[04]'` finds nothing; the d=10 notes after the table (polished group codes, A(21,10,8), A(25,10,8)) do not touch this cell, and the Nu note lists A(24,10,11) and A(24,10,12) but not w=10.

76 > 72 and 76 <= 170.

## 2. arXiv papers

- arXiv:2608.13906 (Echols), PDF fetched (200). Table 1 (124 rows) has for d=10, n=24 only (24,10,8) 38 -> 39; no (24,10,10) and no (24,10,14). Its repository (github.com/williamechols/cwc-seeded-tabu-search, tree via the GitHub API, 200) has codes/24_10_8_39.txt and no 24_10_10 or 24_10_14 file (the only `_10_14_` files are 28_10_14_814 and 31_10_14_1539).
- arXiv:2607.19550 (Lysenstoen), PDF fetched (200): every A(n,d,w) it names has d = 6. Nothing for this cell.
- arXiv API listings (abstract search "constant weight codes" and "constant-weight code", sorted by submission date, both 200). The 2025-2026 items about constant-weight code lower bounds, each opened as PDF:
  - arXiv:2611.24958 (Iskandar, thirteen cyclic orbit codes): all rows d = 4 or 6. Nothing for this cell.
  - arXiv:2610.24025 (Dzoba, prescribed-automorphism search): every cell named has d = 6 or 8. Nothing for this cell.
  - arXiv:2611.03682 (Lin, kissing numbers, uses A(n,8,8)): no d=10 cell.
  - arXiv:2603.00174 (Rosin, the tabu method): its d=10 rows are (22,10,8) and (25,10,8) only.
  - The rest of the listing (generalized Steiner systems, subfield metric, joint error correction bounds, token graphs, A(19,6,8) upper bound, Lee spheres, G-invariant Erdos-Hanani, nonbinary envelopes, insertion-deletion, B2 codes, tilings, polar codes) is not about lower bounds for this cell.
- Papers citing Echols (Semantic Scholar API, 200): 2611.24958, 2611.03682, 2610.24025 (all above) and 2609.35051 (kissing-number constructions; PDF opened, zero A(n,10,w) mentions).

## 3. V3R1T4S repository

- TROPHY_CASE.md (raw, main, 200) and known-knowns/bigger-codes/INDEX.csv (raw, main, 200): 30 code rows, all with d = 6 or 8; no d=10 row, no A(24,10,10) or A(24,10,14).
- GitHub search API, PRs in the repository with the phrase "24,10,10": HTTP 200, `"total_count": 0`. The follow-up searches for "24-10-10" and "24,10,14" answered 403 (unauthenticated rate limit); per the rules I did not retry them.
- Pulls list API (state=all, 100 per page): pages 1-8 answered 200 (800 PRs, numbers 461-1307, created 2026-10-18T19:50:56Z to 2026-11-30T22:31:00Z); page 9 answered 403 (rate limit), so pages 9-13 (the oldest PRs, before 2026-10-18) were not listed. No title or body in the 800 read matches A(24,10,10)/A(24,10,14) in any separator form. The d=10 claim PRs present concern A(31,10,14), A(30,10,13), A(28,10,14), A(27,10,13), A(29,10,8), A(26,10,12), A(25,10,12), none of this cell. The older unread PRs are covered for the cell name "24,10,10" by the repository-wide search above, which returned 0.

## 4. Derived codes from Brouwer's hosted files

Each file downloaded once (all HTTP 200), expanded (`$EXEC cycle` = all cyclic shifts of the word; `cycle k` on a word with a tail = shift the first k coordinates, tail fixed; for i26.11, `cycle 24 2`, the reading with the tail fixed gave minimum distance 8, so I used the reading where the 2-coordinate tail is shifted by s mod 2 together with the 24-cycle, which gives 168 words of weight 11 at minimum distance 10, matching the table), and checked for weight and distance. Script: derive.py and alt26.py in my scratch folder.

| hosted file | (n,w) | size, min distance | operation to (24,10,10) | best size |
|---|---|---|---|---|
| i24.10 | (24,10) | 72, 10 | the table's code itself | 72 |
| a23.10.10.56H | (23,10) | 56, 10 | append 0 | 56 |
| i23.9 | (23,9) | 45, 10 | append 1 | 45 |
| i25.10 | (25,10) | 100, 10 | keep 0 at best coordinate | 60 |
| i25.11 | (25,11) | 125, 10 | keep 1 at best coordinate | 55 |
| i26.10 | (26,10) | 130, 10 | keep 0,0 at best pair | 50 |
| i26.11 | (26,11) | 168, 10 | keep one 1 and one 0 at best pair | 48 |
| a26.10.12.214H | (26,12) | 214, 10 | keep 1,1 at best pair | 47 |
| a24.10.11.95 | (24,11) | 95, 10 | keep 1 at a coordinate, set it to 0 | 50 |
| i24.9 | (24,9) | 56, 10 | keep 0 at a coordinate, set it to 1 | 35 |

Complements add nothing: shortening the complement of a code with the complementary bit selects the same words. Largest derived value: 72 (the hosted code itself), below 76.

## 5. Extra scrutiny (margin 4)

- (a) Published constructions: the table's 72 is the label-c cyclic code i24.10 (3 orbits of 24 under the 24-cycle; expanded and checked above). The neighbouring bounds' sources (Di for 23/10, Nu for 24/11, San/c for 25) were covered by their hosted codes in section 4. The page's d=10 notes on polished group codes list no n=24, w=10 code.
- (b) Recent arXiv papers: section 2; none lists this cell.
- (c) Other online tables: codes.se/bounds/cw.html (Agrell-Vardy-Zeger tables, lower bounds copied from Rains-Sloane in 1999, fetched once, 200) gives 72-171 for A(24,10,10). Web search (`seek`) for "A(24,10,10)" constant weight code: no results.
- (d) Derived-code closure using table values as upper limits: the only cells within one or two shorten/lengthen/complement steps of (24,10,10) with a table value of at least 76 are (25,10,10)=100, (25,10,11)=125, (26,10,10)=130, (26,10,11)=168, (26,10,12)=214 and (24,10,11)=95. I evaluated the actual hosted code for each (table above); none gives more than 60. Cells (23,·), (22,·) and (24,10,9) have table values below 76 and cannot give 76. Length-25 cells with w=12 and length-26 cells with w=13 cannot reach weight 10 at length 24 in two steps.

## Problems found

None for novelty. Limits of this review: two GitHub search queries and pulls pages 9-13 hit the unauthenticated rate limit (403, not retried); the repository-wide search for "24,10,10" (200, zero results) and the main-branch INDEX.csv/TROPHY_CASE.md cover that gap for this cell. This repository check is not part of the success criterion's published-value test.

## Reasoning

The live table (unchanged since the claimant's fetch) gives 72 for A(24,10,10), with the mirror cell not listed separately. Echols, Lysenstoen and every 2025-2026 arXiv paper on constant-weight lower bounds I found list no value for this cell. No hosted neighbouring code gives more than 72 by shortening, lengthening or complement in one or two steps, and no other table or V3R1T4S entry gives 76 or more. 76 is strictly greater than every value found and does not exceed the upper bound 170.

pass: true
