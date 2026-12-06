# NOVELTY verdict: constant-weight-codes, cell A(29,12,12)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-06T21:05:39Z

## Claim under review

A(29,12,12) >= 129, object/A-29-12-12-129words.txt, sha256 `adb95fad2437ee653c9543063d421589f9c63c6ae6cfd40dcccad688d7108183` (recomputed with `shasum -a 256`, matches).

My own checks (scripts derive.py, far.py and far2.py in my scratch folder, standard-library Python, run with `-I`) were written from the definition. I did not read the claimant's checker in verify-it-yourself/ at any point. My script reads the object as one word per line, bit j = character j, and reports:

```
object: 129 words, all weight 12, distinct, min distance 12
object canonical hash: ee3153a9fbaa40fd50bf86209af3e39d7f7e62efb3166aed160163384c91e6a5
```

## 1. Brouwer's table (live)

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html (started 2026-12-06T20:59:11Z by `date -u`):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Sun, 06 Dec 2026 20:59:12 GMT |
| Last-Modified | Sun, 06 Dec 2026 17:29:09 GMT |
| Content-Length | 131483 |
| ETag | "2019b-661fa72655af7" |
| sha256 of body | 3498f4ebe00a576d43050589e170c5b41da78186c8607ab6d3b09bca16d8722c |

This is the same page (same sha256 and Last-Modified) as recorded in the-record-we-beat/RECORD.md.

Cell, section "Bounds on A(n,12,w)", row 29, column w=12:

```
<td><a href="cwc/d12/a29.12.12.124">124</a><sup>Mur</sup>-298<sup>L</sup></td>
```

Lower bound 124, upper bound 298. The d=12 table lists w up to n/2 only, so the mirror A(29,12,17) is this same cell; no separate entry exists. The only note on the page naming the cell is the reference for label Mur: "Rusty McMurray, email 2026-12-06, shows A(29,12,11) ≥ 88 and A(29,12,12) ≥ 124." Label L = Delsarte linear programming bound. 129 > 124 and 129 <= 298.

## 2. Literature

| source | what it gives for A(29,12,12) / A(29,12,17) |
|---|---|
| arXiv:2608.13906 (Echols), HTML version, HTTP 200 | Table 1 parsed to 124 rows (n d w old new +gain). Its n=29, d=12 rows are w=10 (70), w=13 (153), w=14 (174). No row for w=12 or w=17. |
| Echols' code repository (GitHub contents API listing of codes/, HTTP 200, 126 files) | files for n=29, d=12: 29_12_10_70, 29_12_13_153, 29_12_14_174. None for w=12 or 17. |
| arXiv:2607.19550 (Lysenstoen), HTML, HTTP 200 | only d=6 cells (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) and others); no d=12 cell. |
| arXiv:2611.24958 (Thirteen improved binary constant-weight codes, 2026-11-10), HTML, HTTP 200 | Table 1 has d=4 and d=6 rows only. |
| arXiv:2610.24025 (prescribed-automorphism search, 2026-10-16), HTML, HTTP 200 | d=6 cells only (e.g. A(29,6,9..12)); no d=12 cell. |
| arXiv:2603.00174 (Rosin), HTML, HTTP 200 | only d=12 row is (30,12,9) 42 -> 43. |
| arXiv:1008.1610 (Chee, Xing, Yeo; found by web search for "A(29,12,12)") | A(29,12,12) >= 114 (shortened cosets of a length-31 code). |

arXiv API searches (HTTP 200 each): all:"constant weight codes" and all:"constant-weight code" sorted by submission date (60 results each), and a title search for constant/weight/codes. Every 2025-2026 result that is about binary constant-weight lower bounds is in the table above. Papers citing Echols (Semantic Scholar citations API, HTTP 200): 2611.24958 and 2610.24025 (checked above) and two kissing-number papers (2611.03682, 2609.35051), which do not tabulate constant-weight cells.

Other online tables: codes.se/bounds/cw.html (HTTP 200) covers n up to 28 only, so it has no n=29 cell. cairn-commons.com/problems/constant-weight-codes (HTTP 200) shows 0 claims and points to Brouwer's table. A web search for "A(29,12,17)" returned nothing for that cell.

## 3. V3R1T4S repository

- TROPHY_CASE.md on main (raw, HTTP 200): no entry for A(29,12,12) or A(29,12,17).
- known-knowns/bigger-codes/INDEX.csv on main (raw, HTTP 200, 31 lines): no row for either cell.
- Pull requests: GitHub pulls API, state=all, 100 per page, pages 1 to 15 (all HTTP 200), 1301 pull requests numbered 1 to 1360. Titles naming n=29, d=12: only #1279 "[claim] constant-weight-codes: A(29,12,13) >= 154 (table 153)" (closed), a different cell.
- GitHub issue search for "29,12,12" and "29,12,17" in the repository: total_count 0 for both.

No existing or pending claim with 129 or more words for this cell.

## 4. Derived codes

### The provided list (claimant's side, unverified)

- fetch/bars/known_bars.tsv, rows for 29-12-12: `121` (a29.12.12.121H itself, read 2026-11-26) and `124` (a29.12.12.124 itself, read 2026-12-06). derived_bars.tsv: `124` (itself). No rows for 29-12-17 in any of the three files.
- known_hashes.tsv: 154 rows for 29-12-12, largest 124 (the hosted code itself). The object's canonical hash `ee3153a9...e6a5`, computed by my script with the stated canonical form, does not appear anywhere in the file (`grep -c` = 0 over 139235 lines).
- Spot-check of the best row: I downloaded a29.12.12.124 (HTTP 200, 1125 bytes, sha256 d858bb1e1f63242313626cf7b5e94d4d5d461666b45ef417869700ca7c579a66, as in RECORD.md); it is a valid 124-word code, and its canonical hash with the most significant hex digit read as character 0 is `fb0405cb4042a6d54abc404d880ddbece94992077e7eebb32fd020f3332bd9b6`, identical to the listed row. With that reading the object shares 69 words with it, matching the claimant's statement. A second spot-check: the list's best one-coordinate shortening of a30.12.13.239H (coordinate 15, ones, 110 words) matches my own result below.
- Gap in the list: the 2026-12-06 build has no rows from the hosted length-32 d=12 codes and no three-step derivations. My computation below covers those.

### My own derivation from hosted codes

Each file downloaded once from https://aeb.win.tue.nl/codes/cwc/d12/ (all HTTP 200 except as noted), checked for weight, distinctness and minimum distance 12, then the best coordinates found by exhaustive search (derive.py output):

```
    119  i28.12  lengthen by a 0 column
    114  a32.12.12.496H  shorten 3 step(s): 1 at (), 0 at (0, 1, 2)
    110  a30.12.13.239H  shorten 1 step(s): 1 at (15,), 0 at ()
    109  a32.12.14.900H  shorten 3 step(s): 1 at (1, 8), 0 at (23,)
    109  a31.12.14.510H  shorten 2 step(s): 1 at (21, 30), 0 at ()
    109  a31.12.13.400H  shorten 2 step(s): 1 at (20,), 0 at (12,)
    107  a32.12.13.439H  shorten 3 step(s): 1 at (3,), 0 at (8, 19)
     73  a32.12.15.646H  shorten 3 step(s): 1 at (2, 5, 27), 0 at ()
     72  a29.12.13.154H  keep words with 1 at (18,), set it to 0
     72  a29.12.13.153  keep words with 1 at (12,), set it to 0
     65  i28.11  lengthen by a 1 column
     57  a29.12.11.88  keep words with 0 at (24,), set it to 1
largest derived: 119 vs object 129
```

Notes:
- i28.12 and i28.11 are orbit files (permutation generators plus representatives); expanded with the strings read right to left they give 119 and 65 words with distance 12 (read left to right they give invalid codes, so that reading was discarded).
- The table cells (30,12,12) = 190, (31,12,12) = 310, (30,12,11) = 120 and (31,12,11) = 186 carry label s (shortened code) and have no hosted file; all four are shortenings of the hosted a32.12.12.496H, so the exhaustive three-coordinate search over that file (all 4960 triples) covers every one- and two-step derivation from them. Its exact maximum is 114, far below the 190 x 18/30 average one might read off the table.
- The table links the (29,12,13) code as cwc/d12/a29.12.13.154, which answered HTTP 404; the file a29.12.13.154H answered 200 and was used. Echols' a29.12.13.153 was also used.
- Complements: the mirror cells of every neighbour are the same table entries, and a shortening of a complemented code is the complement of the opposite shortening, so they add nothing.
- Further out (more than three steps, for completeness): the hosted weight-12 codes a33.12.12.497H, a34.12.12.552H, a35.12.12.665H and a36.12.12.840H, zero-shortened at the best 4, 5, 6 and 7 coordinates (exact branch-and-bound search, far2.py), each give at most 114 words.
- The d=14 cell A(29,14,12) has upper bound 47, so no code of larger distance can reach 129.

Largest value obtainable by a trivial derivation (shortening, lengthening, complement, one to three steps, plus the far shortenings above) of any hosted code: 119. The largest code for the cell itself on the site is 124. Both are below 129.

## 5. Extra scrutiny (margin 5 words)

- Published constructions for these parameters: Chee-Xing-Yeo give 114; the hosted codes for the cell are 121H, 124 (and older 120 and 92 files listed in the provided hash file); the BCH-derived chain gives 114; none reaches 129.
- Recent arXiv papers (2025-2026), Echols' Table 1 and repository: no value for this cell.
- Other online tables: none lists more than Brouwer's 124 for n=29, d=12, w=12.
- Derived-code closure: at most 119 (section 4).

## Problems found

None that affect novelty. Minor, informational: the table's link for the (29,12,13) code currently returns 404 under the linked file name; the provided precomputed list omits the length-32 hosted codes in its latest build (covered by my own computation).

## Reasoning

M = 129 is strictly greater than the live table's lower bound 124 (page Last-Modified Sun, 06 Dec 2026 17:29:09 GMT, fetched at 20:59:12 GMT), strictly greater than every value I found in the literature (largest 114) and in the derived-code closure of the hosted codes (largest 119), no claim for this cell exists in the V3R1T4S repository or its pull requests, and 129 does not exceed the upper bound 298.

pass: true
