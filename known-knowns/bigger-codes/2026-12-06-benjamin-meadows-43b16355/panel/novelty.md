# NOVELTY verdict: constant-weight-codes, cell A(22,4,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package, public pages and the provided list of derived bounds; no access to other reviewers' files)
verdict_utc: 2026-12-06T14:20:28Z

## Claim under review

A(22,4,7) >= 8356, object file object/A-22-4-7-8356words.txt. `shasum -a 256` of the object: `43b16355438e74b63a1de5327498da7ab7be6bcce55e3ff0933288cf9da55cd3` (matches the claimed hash).

I wrote my own scripts from the definitions (in my scratch folder: derive.py, derive2.py, johnson.py). I did not open the claimant's checker in verify-it-yourself/ at any point.

## 1. Live Brouwer table

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, started at 2026-12-06T14:16:46Z (`date -u`):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Sun, 06 Dec 2026 14:16:47 GMT |
| Last-Modified | Sun, 06 Dec 2026 10:58:03 GMT |
| ETag | "20135-661f4fbb96d13" |
| Content-Length | 131381 (body 131381 bytes) |
| sha256 of body | 400c51a900910af97204f5a9042e5bb5f7f2ab4cec8c6ad40a542d477c18ef7d |

This is byte-identical (same sha256, Last-Modified and ETag) to the page recorded in the-record-we-beat/RECORD.md.

Cell: section "Bounds on A(n,4,w)", row n = 22, column w = 7: `<td>8338<sup>p</sup></td>` (page line 627). The d = 4 section prints only lower bounds ("For now, lower bounds only") and columns w <= n/2, so the mirror cell A(22,4,15) is the same entry; no separate mirror cell is printed. Label p = "using partitions" (Constructions list); unmarked/partition bounds for d = 4 are sourced to [BSSS] (Brouwer, Shearer, Sloane, Smith 1990) and Brouwer and Etzion (2011). The cell has no link to a code file.

Notes on the page naming this cell: the only other occurrence is inside an HTML comment citing Etzion and Ostergard (IEEE Trans. Inform. Theory 44 (1998)) with A(22,4,7) >= 8252, below 8338. No lost-code, erratum or recent-contributor note names A(22,4,7) or A(22,4,15).

Upper bound: none printed. My own Johnson-bound computation (johnson.py, both recursions) gives A(22,4,7) <= 10032. 8356 <= 10032.

## 2. arXiv

- arXiv:2608.13906 (Echols), HTML v1, Table 1: parsed every row; distances present are 6, 8, 10, 12 only; zero rows with d = 4; the only n = 22 row is A(22,6,8). No value for this cell. Because the paper's table lists no d = 4 cell, its code repository was not needed for this cell.
- arXiv:2607.19550 (Lysenstoen): abstract and HTML cover A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) only (d = 6). No value for this cell.
- arXiv:2603.00174 (Rosin, cited in the table's reference list): abstract states 24 cells with 6 <= d <= 18. Cannot cover d = 4.
- arXiv:2611.24958 (Iskandar): Table lists 13 cells; d = 4 rows are (16,4,7), (20,4,5), (25,4,6), and n >= 29 with w = 5. No (22,4,7).
- arXiv:2610.24025 (prescribed-automorphism search): abstract lists d = 6 cells only.
- arXiv search listings (`"constant weight codes"` and `"constant-weight code"`, sorted newest first, 50 per page, one request each): every 2025 and 2026 hit was read by title; the ones about binary constant-weight code bounds are 2611.24958, 2611.00173 (upper bound for A(19,6,8)), 2611.03682 (kissing numbers, weight-8 distance-8 codes), 2610.24025, 2608.13906, 2607.19550, 2606.03299 (signed Johnson graphs / kissing arrangements). None gives a value for A(22,4,7).
- Papers citing Echols (Semantic Scholar API, HTTP 200): 2611.24958, 2611.03682, 2610.24025, 2609.35051 (kissing-number constructions, d = 8 codes). None covers this cell.

## 3. V3R1T4S repository

- raw TROPHY_CASE.md on main: HTTP 200, 31306 bytes; no occurrence of A(22,4,7), A(22,4,15), 22-4-7 or 22-4-15, and no A(21|22|23,4,·) row at all.
- raw known-knowns/bigger-codes/INDEX.csv on main: HTTP 200, 7579 bytes; no row for this cell or its mirror.
- GitHub issue search API, repository-scoped, PRs of any state, one request each (all HTTP 200): `"A(22,4,7)"` total_count 1; `"A(22,4,15)"` total_count 1; `in:title "22,4,7"` total_count 1. The single hit each time is #1349, open, "[claim] constant-weight-codes: A(22,4,7) >= 8348 (table 8338)", which the package states it supersedes (same contributor, 8348 < 8356). No equal or larger claim exists there.

## 4. Derived codes

Provided list (claimant's side, treated as unverified): known_bars.tsv has one row for 22-4-7: `8096`, "derived: cwc/d4/i24.8 shortened at 0,1 (10)"; no row for 22-4-15. known_hashes.tsv has 0 rows for 22-4-7 or 22-4-15.

Object canonical hash (my code: word to int with bit j = character j, no complement since weight 7 <= 11, sorted, little-endian uint64, sha256): `90684e613b04ff13f69218cfd77ed93ae4c3d0a8d3d2819f764b798e8a605eed`. Not present anywhere in known_hashes.tsv.

My own validity read of the object (side check): 8356 lines, 8356 distinct, all length 22 over {0,1}, every word weight 7, and no pair at distance 2 (checked by testing every one-swap neighbour of every word against the set), so minimum distance >= 4.

Neighbouring cells in the live table, with hosted files:
- (21,4,7) 6161 p: no file. (21,4,6) 2880: file cwc/d4/i21.6.
- (23,4,7) 11696 p: no file. (23,4,8) 23467 p: no file.
- Nearest hosted file that shortens to this cell: cwc/d4/i24.8 (24,4,8), the source of the provided row.

Downloads (one request each, both HTTP 200): i24.8, 526 bytes, sha256 b701e02df490a199b190d9505cb86d0f86b418dc768ec889cda47901262ce719; i21.6, 885 bytes, sha256 9f5ff501f379d01c9e14c0b5078b49062e1bd51c6bbcaaef7b6c7d6207ea60e1. Both are in orbit format (generators plus orbit representatives). Expansion conventions settled by checking size and validity: i24.8 expands to 34914 words, valid (24,4,8) code, when string position j is read as point n-1-j (the direct reading gave 63756 words and failed the distance check); i21.6 expands to 2877 words plus 3 literal extra words after the second separator = 2880, valid (21,4,6).

Results (derive2.py output):
- i24.8 shortened at one coordinate, keep ones: (23,4,7) code of 11638; keep zeros: (23,4,8) code of 23276.
- i24.8 shortened at two coordinates keeping pattern (1,0), best over all ordered pairs: 8096 words for (22,4,7). The two-step route through the (23,4,7) and (23,4,8) codes, over all coordinate choices: max 8096. This confirms the provided row's value.
- i21.6 lengthened by a column of ones: 2880 words for (22,4,7).
- Complements: the table lists only w <= n/2 in this section, so mirror-cell routes give the same codes up to complement.

Largest derived value found: 8096, below both the table's 8338 and the claimed 8356.

## Problems found

none

## Reasoning

M = 8356 is strictly greater than the live table's lower bound 8338 (page fetched at 2026-12-06T14:16:46Z, unchanged from the claimant's fetch), than every value found in Echols, Lysenstoen, Rosin, Iskandar and the other recent arXiv papers (none lists this cell), than the commented Etzion and Ostergard value 8252, than the open prior claim #1349 (8348) in the repository, and than the best code derivable from hosted neighbouring files (8096). It does not exceed the Johnson bound 10032 (no upper bound is printed in the table). The object's canonical hash does not appear in the provided list of hosted codes and shortenings.

pass: true
