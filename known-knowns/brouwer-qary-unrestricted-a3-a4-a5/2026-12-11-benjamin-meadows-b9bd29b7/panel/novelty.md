# NOVELTY verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(12,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T04:17:53Z

## Claim judged

object/A3-12-5-756words.txt, claimed A3(12,5) >= 756 against the table lower bound 729.

My own stdlib script (written from the definition, in my scratch folder; I did not read verify-it-yourself/ at any point) gave for the object: `M 756 distinct 756 lengths {12} alphabet {'1', '0', '2'}`, `min distance 5` (all 285,390 pairs), sha256 `b9bd29b7f6c2f020ff80a8071da74089fe1011661b381b706bae14dd2d73204c` (matches the brief). I did not use the Linux x86-64 machine; nothing in this role needed numpy or a compiler.

## 1. Live table

One plain curl of https://aeb.win.tue.nl/codes/ternary-1.html, fetch time from `date -u`: 2026-12-12T04:10:45Z. HTTP 200; Date `Sat, 12 Dec 2026 04:10:45 GMT`; Last-Modified `Fri, 04 Dec 2026 09:52:01 GMT`; Content-Length 10352; ETag `"2870-661cbd3eb07b7"`; sha256 `2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef`. This is byte-identical to the page recorded in the-record-we-beat/RECORD.md (same sha256, same Last-Modified).

Cell, read from the source: header row columns d = 3..15; row `12ub` = 19683, 6839, **1557**, 729, 108, 36, 9, 4, 3; row `12lb` = `=`, 4374, **729**, `=`, 60, `=`, ... So A3(12,5) lies between 729 and 1557. It is not an `=` entry.

Notes under the table: I read all of them. The only note naming A3(12,5) is the upper bound "A3(12,5) ≤ 1557" credited to Gijswijt, Schrijver and Tanaka (JCT A 113 (2006)). No note gives a lower bound for A3(12,5). The notes that raise lower bounds touch A3(8,3), A3(12,7), A3(13,4), A3(13,7), A3(13,8), A3(14,4), A3(14,8), A3(14,9), A3(15,5) (7812 and then 7929), A3(15,6), A3(15,10), A3(16,7), A3(16,8) and A3(16,11). None of them is A3(12,5). The page source has no HTML comments. The introduction gives only the trivial cases and the `=` convention. The contents page https://aeb.win.tue.nl/codes/ternary.html (HTTP 200) says "v1.9, 2017-09-07" and gives no further data.

## 2. Bounds derived from the page by one standard step (and a few two-step ones)

| relation | source cell (table lower bound) | value for A3(12,5) |
|---|---|---|
| lengthening A3(n,d) >= A3(n-1,d) | A3(11,5) = 729 (exact) | 729 |
| shortening A3(n,d) >= ceil(A3(n+1,d)/3) | A3(13,5) >= 2187 | 729 |
| puncturing A3(n,d) >= A3(n+1,d+1) | A3(13,6) >= 729 | 729 |
| distance A3(n,d) >= A3(n,d+1) | A3(12,6) = 729 (exact) | 729 |
| two shortenings | A3(14,5) >= 6561 | 729 |
| puncture and shorten | A3(14,6) >= 2187 | 729 |
| three shortenings | A3(15,5) >= 7929 | 294 |
| from A3(16,7) >= 1458 (puncture twice, shorten twice) | | 162 |

There is no even/odd relation for q = 3 in general, and the page states none. The page states no other relation that applies here. The largest derived value is **729**, and 756 > 729.

## 3. Literature and other public sources (all opened on the day)

- codetables.de (linear codes over GF(3)), all HTTP 200: [12,6] gives lower 6 and upper 6; [12,7] gives lower 4 and upper 4; [13,7] gives lower 5 and upper 5; [13,8] gives lower 4 and upper 4. So the largest linear code with d >= 5 has k = 6 at n = 12 (729 words) and k = 7 at n = 13 (2187 words, which shortens to 729). Any coset of a linear code, or shortening of one, with d >= 5 at length 12 has at most 3^6 words because [12,7,5] does not exist (Ub(12,7) = 4). No linear-code record in any source can reach 756.
- Laaksonen's results page https://www.cs.helsinki.fi/u/ahslaaks/codes/ (HTTP 200) lists the ICMCTA 2017 ternary results: A3(13,4), A3(14,4), A3(15,4), A3(15,5), A3(15,6), A3(16,7), A3(16,8). None is A3(12,5). The paper's results also appear in the table note.
- Laaksonen and Östergård, Cryptography and Communications 11 (2019) 881-889, open copy from aaltodoc (HTTP 200, PDF sha256 `2caa0e5af323b88ead187cbaef24004346a93776a7ca75895e74fc347fd7ea29`). Its Table 1 row n = 12, d = 5 reads upper 1557 (j, Gijswijt et al.) and lower 729 (unmarked, meaning from the 1998 table).
- Hashimoto, Zenodo record 24912280 (API HTTP 200, published 2026-12-07; PDF HTTP 200, sha256 `19278cde7c8782d8892728e30fb89f2c97e64c1422bcc145f94b489424bd395c`). Its Table 2 row for A3(12,5) gives "Known LB 729, Prev. UB 1,557, New UB 1,556". Lower bound 729, upper bound 1556, and 756 <= 1556.
- Zenodo REST API searches (all HTTP 200, page size 25, newest first). My first batch with size=50 was refused with HTTP 400 "Page size cannot be greater than 25"; that is a parameter error, not a block. I sent the queries `"A_3(12,5)"`, `"A3(12,5)"`, `"ternary code" lower bound`, `"ternary codes" "minimum distance 5"`, `ternary error-correcting codes lower bounds` and `ternary linear codes records`. The only relevant hit for the two cell queries is the Hashimoto record. The other coding hits are linear or constant-composition work: a non-binary linear code record (25084522), four ternary LCD code records, ternary Reed-Muller weight spectra, and a length-6 edit-code result. The linear ones are bounded by the codetables argument above, and none is about unrestricted ternary codes at n = 12, d = 5.
- arXiv API (https, sorted by submission date; I looked at entries from 2019 onward): `"ternary codes" AND "lower bounds"`, `"A_3(12,5)"`, `ternary AND "error-correcting codes" AND "lower bound"`, `"football pool"`, `quiniela`, `"ternary code" AND "minimum distance 5"`, `"q-ary codes" AND "lower bounds"`, `"A_3(n,d)"`, `"A_q(n,d)" AND ternary`, `"error-correcting codes" AND "new lower bounds" AND nonbinary`, `"(12,M,5)"`, `ternary AND codes AND "tabu search"`. The hits were trifferent codes, covering codes, the second-order football-pool problem, b-symbol and box codes, and a coding-theory thesis on upper bounds. None gives a lower bound on A3(12,5).
- General web search: `"A3(12,5)"` and `"A_3(12,5)"` returned no results. The broader queries returned the ternary Golay code (729 words) and Brouwer's page. Searches for Bogdanova and Östergård found only quaternary, quinary and ternary constant-weight or constant-composition work, with nothing on unrestricted A3(12,5).
- Football-pool sources: the quinielandia blog post "Todas las combinaciones a distancia 5" (records table updated 2023-10-17), whose distance-5 record image I downloaded (HTTP 200). Row 0 doubles, column 12 triples reads **729**; column 11 is 729, 13 is 2187 and 14 is 6561. The football-pool record for 12 ternary matches at distance 5 is 729.
- Brouwer's mixed binary/ternary page https://aeb.win.tue.nl/codes/23codes.html (HTTP 200, Last-Modified Tue, 08 Dec 2026 13:14:42 GMT). Read as ternary codes, the d = 5 entries with m+n = 12 are N(1,11) 729, N(2,10) 729, N(3,9) 486 and N(4,8) 324, all <= 729. From m+n = 13: N(1,12,5) 1458 with the binary place shortened gives 729, and N(2,11,5) 972 gives 243. From d = 6, m+n = 13: N(1,12,6) 729 and N(2,11,6) 729, punctured on a binary place, give <= 729. From m+n = 14: N(1,13,5) 4374 and N(2,12,5) 2916 reduce to 729. Nothing exceeds 729.
- GitHub repository improved-code-bounds (the one named in the brief): the README and the full file tree (gh api, 146 paths) hold no A3(12,5) entry. Its ternary items are A_3(15,5) >= 8748, which shortens to 324; N(2,12,7) >= 171, which punctures to 171; N(3,11,7) >= 116; and constant-weight codes.
- GitHub repository code-table-improvements (the one named in the brief): the README and the tree hold no A3(12,5) entry. Its ternary items are A_3(15,5) >= 7929 and A_3(14,8) >= 123, plus mixed codes, all below 729 after the standard steps.
- GitHub code search for `"A3(12,5)"` and `"A_3(12,5)"` returned nothing. `A3_12_5` hit only unrelated files (one checked: an unrelated design-notes README). `A3-12-5` hit only unrelated files and the claimant's own search-job repository, which holds pilot work units, not a published value.

No published or derivable value at or above 756 was found.

## 4. V3R1T4S repository

- TROPHY_CASE.md (main) holds no entry for any q-ary unrestricted cell. A grep for "brouwer-qary", "15,5", "ternary" and "q-ary" found none.
- known-knowns/brouwer-qary-unrestricted-a3-a4-a5/ on main holds one package, A3(15,5) >= 10206 (merged PR #1402). Shortened three times it gives ceil(10206/27) = 378 for A3(12,5), which is below 756.
- The bank page known-unknowns/record-tables/brouwer-qary-unrestricted-a3-a4-a5.md mentions A3(12,5) nowhere.
- Pull requests, from searches `"A3(12,5)"`, `"(12,5)"`, `"A3-12-5"`, `"A3(12"`, `"A_3(12,5)"`, `brouwer-qary`, `brouwer-qary-unrestricted-a3-a4-a5`, `ternary`, `A3` and `756 ternary`, plus a listing of the 60 newest pull requests (newest #1437, 2026-12-11) to catch unindexed ones. Every brouwer-qary pull request:
  - #1403 open, A3(16,5) >= 23328; four shortenings give 288
  - #1402 merged, A3(15,5) >= 10206; gives 378
  - #1202 closed, A3(15,10) >= 31
  - #1203 closed, A4(12,7) >= 320
  - #1204 closed, A4(12,8) >= 145
  - #1205 closed, A4(11,7) >= 145
  The `(12,5)` hits are other targets (covering designs C(41,12,5), and others). None claims A3(12,5).
- Related mixed-code pull requests: #1385 open, N(3,10,5) >= 767, a length-13 code that gives 384 after shortening a binary place; #1392 closed, N(2,12,7) >= 171; #1386 open, N(2,12,8) >= 76. All are below 756 for this cell.
- An issue search for `"A3(12,5)"` returned nothing.

## 5. Neighbouring cells

My script gives a largest shortening of `(378, 9, '0')`: 378 words with symbol 0 in place 9. Puncturing at every place keeps all 756 words distinct.

| step | cell | from this code | table lower bound | improved? |
|---|---|---|---|---|
| shortening | A3(11,5) | 378 | 729 (exact) | no |
| puncturing | A3(11,4) | 756 | 1458 | no |
| lengthening | A3(13,5) | 756 | 2187 | no |
| distance reduction | A3(12,4) | 756 | 4374 | no |

These match the README's "Neighbouring cells" section exactly (378 at place 9, symbol 0; 756; 756; 756) and its table bounds. The README claims none of them, which is correct.

## Problems found

None.

## Reasoning

M = 756 is strictly greater than the live table lower bound 729 and greater than every value I derived from neighbouring cells (largest 729). It is also greater than every published value I found: the 2019 Laaksonen-Östergård table (729), the Hashimoto preprint (729), the football-pool distance-5 records (729), the mixed binary/ternary table (at most 729 after standard steps), the public improvement repositories and the merged or open claims in V3R1T4S (at most 378). No linear construction can reach it, because a ternary [12,7,5] code does not exist. M does not exceed the upper bounds 1557 (table) and 1556 (Hashimoto). The live page is byte-identical to the claimant's snapshot. The cell is new.

pass: true
