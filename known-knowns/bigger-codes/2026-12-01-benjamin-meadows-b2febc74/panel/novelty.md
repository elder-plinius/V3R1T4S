# NOVELTY verdict: constant-weight-codes, cell A(31,14,14)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:40:28Z

## Claim under review

object/A-31-14-14-75words.txt, sha256 b2febc74f97e8de2741e56c428e7cff314a6418e41c623fe9c9c0ef4d274d302 (recomputed with `shasum -a 256`, matches). M = 75. My own script, written from the definition (I did not open verify-it-yourself/), reports for the object: `n 31 M 75 weights {14} mindist 14`.

## 1. Live table (Brouwer, Andw.html)

One plain curl request, fetch started 2026-12-01T03:35:43Z (`date -u`).

- HTTP status: 200
- Date: Tue, 01 Dec 2026 03:35:44 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- Content-Length: 130741 (file on disk 130741 bytes)
- ETag: "1feb5-6618154ef9d4e"
- sha256: eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef (same as the page recorded in the-record-we-beat/RECORD.md)

The cell sits in section "Bounds on A(n,14,w)", row n = 31, column w = 14:

```
<td><a href="cwc/d14/i31.14">66</a><sup>c</sup>-167<sup>L</sup></td>
```

Lower bound 66, label c ("c: circulant, or code with cyclic group." in the legend). Upper bound 167, label L ("L: Delsarte linear programming bound."). The mirror cell A(31,14,17) is not printed separately (the table lists w up to n/2). The only note below the d = 14 table is about bibd (A(31,14,10) = 31) and other cells; no note names A(31,14,14). The table's d = 14 section stops at n = 32.

Neighbouring cells on the live page: A(30,14,13) = 46 (E), A(30,14,14) = 58 (no file, no label), A(30,14,15) = 62 (c), A(31,14,13) = 60 (c), A(31,14,15) = 72 (c), A(32,14,13) = 70 (c), A(32,14,14) = 96 (g), A(32,14,15) = 96 (g), A(32,14,16) = 122 (g).

75 > 66 and 75 <= 167: holds.

## 2. arXiv papers named in the criterion

- arXiv:2608.13906 (Echols), Table 1 read from the HTML version: d = 14 rows are only A(29,14,13) 35 -> 38, A(30,14,13) 45 -> 46, A(34,14,14) 131 -> 132, A(38,14,14) 342 -> 343. No value for A(31,14,14) or A(31,14,17). Its repository (github.com/williamechols/cwc-seeded-tabu-search, tree listed via the GitHub API, HTTP 200) has d = 14 files 29_14_13_38, 30_14_13_46, 34_14_14_132, 38_14_14_343 only.
- arXiv:2607.19550 (Lysenstoen): abstract lists A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) only (all d = 6). No value for this cell.

## 3. Newer arXiv papers

arXiv search for "constant weight codes" and "constant-weight code", sorted newest first, plus "Brouwer's table", and the Semantic Scholar citation list of arXiv:2608.13906 (HTTP 200; four citing papers). Papers from 2025-2026 that could carry lower bounds, each opened:

- arXiv:2611.24958 (thirteen improved codes, cyclic orbit certificates): ancillary codes are A(16,4,7), A(20,4,5), A(25,4,6), A(29,4,5), A(29,6,5), A(36..62,4,5). No d = 14.
- arXiv:2610.24025 (prescribed-automorphism search): eight A(n,6,w) cells only.
- arXiv:2611.03682 and arXiv:2609.35051 (kissing numbers): weight-8, distance-8 codes and lattice configurations; no A(31,14,14).
- arXiv:2611.00173: an upper bound for A(19,6,8).
- arXiv:2603.00174 (Rosin): Table 1 has 24 cells, none with d = 14 (closest d = 16 rows at n = 31, 32). The CWBC repository listing via the GitHub API returned 403 (API rate limit exceeded); per the review rules I did not retry. The paper's own table lists its results, and none is for this cell.
- The other 2025-2026 hits (Steiner systems, subfield metric, Johnson-type bounds for joint error correction, token graphs, Lee spheres, G-invariant Erdős-Hanani, nonbinary envelopes, semilattice designs, insertion-deletion bounds, B_2 codes, tilings, polar codes) are not lower-bound tables for binary A(n,d,w) cells.

No paper found gives a value for A(31,14,14).

## 4. Other tables

Smith, Hughes and Perkins, "A new table of constant weight codes of length greater than 28" (E-JC 13, 2006), the [SHP] source the live table cites: PDF downloaded (HTTP 200, 10 pages). Its tables cover d = 4..14 for w <= 8 only (Table 12: d = 14, w = 8). Nothing for w = 14.

## 5. V3R1T4S repository

- TROPHY_CASE.md on main (raw.githubusercontent.com, HTTP 200): constant-weight rows are d = 6, 8, 10 codes and Delsarte upper bounds (for example A(31,12,10) <= 197); no A(31,14,14) or A(31,14,17).
- known-knowns/bigger-codes/INDEX.csv on main (HTTP 200, 30 data rows): no row with d = 14 and no row with n = 31.
- Pull requests, searched through the GitHub search API (read-only): `"A(31,14,14)"` 0 results; `"A(31,14,17)"` 0; titles with `"14,14)"` 0; `"14,17)"` 0; titles with `"A(31"` give only #1278 (A(31,10,14) >= 1771) and #351 (A(31,10,7) <= 106); `"31, 14"` gives only #1278. A broader search for "constant-weight 31 14" returned 7 PRs, none for this cell (#455 is an upper bound for A(35,14,14)). No existing or pending claim on this cell.

## 6. Derived codes from hosted neighbouring codes

Files downloaded once each from aeb.win.tue.nl/codes/cwc/d14/ (all HTTP 200): i32.14 (sha256 eb2717b0...80cf), i32.15 (5982c5d3...7a4b), i31.14, i30.15, a30.14.13.46 (892ec731...6722). My script expands the `$EXEC orbit` files (generators acting on coordinates numbered from the rightmost bit; with leftmost numbering the expansion gives minimum distance 10, so that convention is wrong) and checks every expanded code:

```
i32.14 n 32 size 96 weights {14} min dist 14
  shorten keep 0 -> (31,14,14): best 54 at coord 0
  check derived: 54 ({14}, 14)
i32.15 n 32 size 96 weights {15} min dist 14
  shorten keep 1 -> (31,14,14): best 45 at coord 0
  check derived: 45 ({14}, 14)
```

- Shortening (32,14,14), 96 words, keeping zeros: at most 54 at the best coordinate.
- Shortening (32,14,15), 96 words, keeping ones: at most 45.
- Complement routes (A(32,14,17), A(32,14,18) to A(31,14,17)) are the complements of these two, so they give the same 54 and 45.
- Lengthening (30,14,13) (hosted 46-word code, appending a 1): 46. Lengthening (30,14,14) by appending a 0: the table gives 58 and hosts no file, so at most 58 by the table value.
- Multi-step shortening of Echols' longer d = 14 codes (repository files, checked: 132 words and 343 words, weight 14, minimum distance 14). An exhaustive search over all coordinate sets (branch and bound, pruning only branches that cannot beat the best found):
  - (34,14,14), 132 words, zero slice on 3 coordinates gives (31,14,14): best 50.
  - (38,14,14), 343 words, zero slice on 7 coordinates: best 19; even 4 coordinates gives only 58.
- The d = 14 table has no rows above n = 32, so no other hosted code can be shortened into this cell in one or two steps.

Largest derived value: 58 (lengthening the table's A(30,14,14) = 58), then 54 (shortened i32.14). The live lower bound is 66. All are below 75.

## 7. Extra scrutiny (margin 9)

- Hadamard-type: the table's H entry for d = 14 is A(28,14,14) = 54. Shortening or lengthening it three times cannot give more than 54 words.
- Designs: the bibd note covers A(31,14,10) = 31 only.
- Group codes: the g-labelled codes at n = 32 are the ones in section 6; their best derivation gives 54.
- The source of the 66 bound is the hosted cyclic file i31.14 (label c).
- Rosin's paper says its tabu search ran on every open instance of the main tables with codes under 3000 words. This cell was open at 66, and the paper reports no improvement for it. That is consistent with 75 being new and does not compete with it.

No source or derivation I found reaches 75. The best is 66 (the table itself).

## Problems found

None that affect novelty. One note: the GitHub API listing of the CWBC repository returned 403 (rate limit) and was not retried. The CWBC paper's results table, which lists that repository's improved cells, has no d = 14 entry, so this does not leave a gap for this cell.

## Reasoning

M = 75 is strictly greater than the live table's lower bound 66 (the page is byte-identical to the claimant's fetch) and at most the upper bound 167. Echols, Lysenstoen and every newer arXiv paper I found list nothing for this cell. The V3R1T4S repository has no claim on it. The best code derivable from hosted neighbouring codes, including multi-step shortenings of Echols' longer d = 14 codes, has 58 words. The size is new.

pass: true
