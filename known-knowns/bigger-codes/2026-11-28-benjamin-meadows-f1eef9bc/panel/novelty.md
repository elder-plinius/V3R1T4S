# NOVELTY verdict: constant-weight-codes, cell A(28,4,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:23:27Z

## Claim under review

A(28,4,6) >= 15985, object file object/A-28-4-6-15985words.txt. My own `shasum -a 256` of the file: `f1eef9bc0ac1fbd84cbe49a5821fb9091430be5dcddd0a7deb8ca56991a83fd9` (matches the claim).

Size check, written by me from the definition before reading anything in verify-it-yourself/ (I did not read the claimant's checker at all): every line is 28 characters of 0/1, weight 6, all distinct, and no weight-5 subword is shared by two words (for weight-6 words, distance 2 is exactly "share five ones", so this is equivalent to all pairwise distances >= 4). Output: `M = 15985 n=28 w=6 distinct, min distance >= 4: OK`. A planted copy with one word moved to distance 2 of another was rejected (`distance-2 pair found`, exit 1).

## 1. Brouwer's table (live fetch)

One curl request to https://aeb.win.tue.nl/codes/Andw.html, started 2026-11-28T17:55:14Z.

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Sat, 28 Nov 2026 17:55:15 GMT |
| Last-Modified | Fri, 27 Nov 2026 22:15:29 GMT |
| Content-Length | 130606 |
| ETag | "1fe2e-6614965db526b" |
| sha256 of body | c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189 |

The page is byte-identical (same sha256) to the copy recorded in the-record-we-beat/RECORD.md.

Cell, section "Bounds on A(n,4,w)", row 28, column w=6, page source: `<td><a href="cwc/d4/i28.6">15288</a><sup>g</sup></td>`. The section says "For now, lower bounds only. Optimum values are indicated by a dot."; this cell has no dot. Label g = "code with specified group of automorphisms" (Constructions list). The d=4 table lists w up to n/2, so the mirror A(28,4,22) is not printed separately; it equals this cell. No note on the page names A(28,4,6) or A(28,4,22).

Upper bound: not printed for d=4. Johnson bound computed by my script: A(28,4,6) <= 16380 (both parts of the first Johnson bound give 16380). M = 15985 <= 16380.

Neighbouring cells in the same table: A(27,4,5) = 3456 BHLÖ (hosted i27.5), A(27,4,6) = 12580 Ha (hosted a27.4.6.12580H), A(28,4,5) = 3822 Can, A(28,4,7) = 44929 Ra, A(29,4,6) = 17710 p (no file), A(29,4,7) = 57943 p (no file), A(30,4,6) = 21931 p (no file).

Margin over the table: 15985 - 15288 = 697.

## 2. Papers

- arXiv:2608.13906 (Echols), HTML full text, HTTP 200. Table 1 parsed: 124 rows; distances present are 6, 8, 10, 12, 14; no d=4 row; rows with n=28 are (28,8,6), (28,8,7), (28,10,8), (28,10,14), (28,8,9), (28,8,10). No value for A(28,4,6). Its repository listing via api.github.com returned HTTP 403 (rate limit); not retried. The paper's table lists every new code, so the repository is not needed for this cell.
- arXiv:2607.19550 (Lysenstøen), HTML full text, HTTP 200. Cells named are all d=6 (A(18,6,*), A(23..28,6,*)). No value for this cell.
- arXiv API search (title/abstract "constant weight code(s)" / "constant-weight code(s)", sorted by submission date), HTTP 200. Entries since 2025-01-01 that concern binary constant-weight lower bounds, full text fetched and scanned for "(28,4,6)"/"(28,4,22)" and for d=4 cells:
  - 2611.24958 (Thirteen Improved Binary Constant-Weight Codes, cyclic orbits): d=4 cells only (36,4,5), (54,4,4), (55,4,5), (62,4,5).
  - 2610.24025 (prescribed-automorphism search): no d=4 cell.
  - 2610.10973 (G-invariant Erdős-Hanani): no d=4 cell, no value for this cell.
  - 2603.00174 (Rosin): no d=4 cell.
  - 2609.35051 (kissing numbers, linked from the table): no value for this cell.
  None gives a value for A(28,4,6).
- Casey Race, zenodo record 24544651 (one zenodo search request, HTTP 200; the table links the same record). Record description: bounds for 24 <= n <= 30 and 7 <= w <= 15. Preprint PDF (HTTP 200) table rows for n=28 are w = 7, 10, 11, 12 only. No value for A(28,4,6).
- Brouwer and Etzion 2011 preprint (cw4p.pdf, HTTP 200): Table 1 row 28 gives `15288g` for w=6, credited to the group code from BSSS; their partition constructions do not exceed it. Their companion page (https://aeb.win.tue.nl/codes/andw.html, HTTP 200, sha256 7d5225f78fc853047fec2a60340e1fa8620067455d2d662425c463a620d85a8b) lists improvements for n=28 at w=7..14 and leaves w=6 blank; for n=29 it gives 17710 (w=6) and 57943 (w=7).
- Other online tables named on the page (AVZ/Chalmers upper bounds, SHP and Montemanni-Smith for n > 28 with d >= 6) do not cover d=4 at n=28; not opened beyond that.

## 3. V3R1T4S repository

- TROPHY_CASE.md (raw, main): HTTP 200; no mention of A(28,4,6), 28,4,22 or any (n,4,w) cell.
- known-knowns/bigger-codes/INDEX.csv (raw, main): HTTP 200, 31 lines; no d=4 cell.
- Pull requests: the REST API answered 403 (rate limit, remaining 0); not retried. GitHub web search pages: `is:pr A(28,4,6)` and `is:pr 28,4,6` returned no results; `is:pr "A(28,4"` returned no results; `is:pr constant-weight` returned 48 PRs over two pages, all titles read: none names A(28,4,6) or any d=4 cell.

No existing or pending claim on this cell there.

## 4. Derived codes from hosted files

I downloaded each file once and expanded it with my own script (orbit format: generators applied to base words until closed, string position 0 = least significant bit, which is the reading that reproduces the tabulated sizes; hex format read directly), then checked weight, distinctness and all pairwise distances.

| file | cell | expanded size | check | derived for A(28,4,6) |
|---|---|---|---|---|
| cwc/d4/i28.6 | A(28,4,6) | 15288 | OK | the table value itself |
| cwc/d4/a27.4.6.12580H | A(27,4,6) | 12580 | OK | lengthen with 0: 12580 |
| cwc/d4/i27.5 | A(27,4,5) | 3456 | OK | lengthen with 1: 3456 |

The union of the two lengthened codes (12580 + 3456 = 16036) is not a code as hosted: 2936 of the 3456 lengthened weight-5 words are at distance 2 from a lengthened weight-6 word, so at most 12580 + 520 = 13100 survive that union.

Shortening needs a code for (29,4,6) or (29,4,7); the table lists 17710 p and 57943 p with no hosted file, so I could not compute the best coordinate. Averages: 17710 x 23/29 = 14045.5 words with a 0 at a coordinate, 57943 x 7/29 = 13986.3 words with a 1. A best coordinate of at least 15985 would need a coordinate covered by at most 1725 of the 17710 words (average 3664). The authors of the 17710 code (the Brouwer-Etzion page above) list A(29,4,6) >= 17710 next to an n=28 row that leaves w=6 at 15288, and the table marks shortened codes with s; no shortening above 15288 is recorded anywhere. Two-step derivations from n=30 (21931 p, 74077 Ra, no files) average about 13900 and are likewise not recorded above 15288. Complement: the mirror cell is the same cell.

Largest value from derived codes I could compute: 15288 (the hosted i28.6 code); from lengthening: 12580. All below M = 15985.

## Problems found

- Two GitHub API requests answered 403 (rate limit); not retried. Both were covered by other sources (Echols' printed Table 1; the GitHub web PR search pages).
- The best-coordinate shortening of the unhosted 17710 p and 57943 p codes could not be computed. No published or recorded value derived from them exceeds 15288; I count this as a stated limit, not as a published value at or above M.

## Reasoning

M = 15985 is strictly greater than the live table's lower bound 15288 (same page bytes as the claimant's fetch), and not above the Johnson upper bound 16380. Echols, Lysenstøen, Race and the newer arXiv papers I found give no value for this cell. V3R1T4S has no claim on it. No hosted neighbouring code derives to 15985 or more. The size is new.

pass: true
