# NOVELTY verdict: constant-weight-codes, cell A(21,6,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:40:36Z

## Claim under review

A(21,6,7) >= 571, object file object/A-21-6-7-571words.txt. sha256 measured by me: `405745e9256ffb24d9660c3a50529c1b4775f96b671c349d13a27e42aa66d43c` (matches the claim).

I confirmed the size with my own checker, written from the definition before I opened anything in verify-it-yourself/ (I did not use the claimant's checker at all). My checker reads the word list as Python ints and checks length 21, the 0/1 alphabet, weight 7 for every word, distinctness, and the minimum distance over all pairs. Output: `M 571 mindist 6`.

## 1. Brouwer's live table

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, run at 2026-12-01T03:35:43Z (from `date -u`):

- HTTP status: 200
- Date: Tue, 01 Dec 2026 03:35:42 GMT
- Last-Modified: Mon, 30 Nov 2026 16:59:23 GMT
- Content-Length: 130741 (bytes on disk: 130741)
- ETag: "1feb5-6618154ef9d4e"
- sha256: eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef (identical to the page the claimant fetched, as listed in the-record-we-beat/RECORD.md)

The cell in the "Bounds on A(n,6,w)" table, row n = 21, column w = 7, page line 1013:

```
<td><a href="cwc/d6/i21.7">570</a><sup>sb</sup>-828</td>
```

Lower bound 570, upper bound 828. The table prints only w <= n/2, so the mirror cell A(21,6,14) is the same cell. Legend for the label: "sb: shortened code (from code of length n+1 and weight w), using explicit inspection." No author is named.

Notes on the page: no text names A(21,6,7) or A(21,6,14). I searched for `21,6,` and `(21,6`; the only hits are about A(21,6,5). The nearest recent note is "Mi: ... Email 2026-11-19 with five more codes with d=6, n=21,22." Those codes appear in the table under label Mi (for example A(21,6,8) 791 Mi and A(21,6,10) 1478 Mi). The (21,6,7) cell still carries sb 570, so none of them is for this cell.

571 > 570, and 571 <= 828.

## 2. Published papers

- arXiv:2608.13906 (Echols). I read the full HTML (v1). Table 1 lists 124 improved cells. The d=6 rows are (21,6,5), (43..59,6,5), (30/34/35,6,6), (20,6,8) and (22,6,8). There is no (21,6,7) row. The code repository it names (github.com/williamechols/cwc-seeded-tabu-search, tree read with one API request, HTTP 200, 140 paths) holds only `codes/21_6_5_109.txt` and `codes/54_6_5_2157.txt` among file names containing 21 and 6. It has no 21_6_7 file.
- arXiv:2607.19550 (Lysenstoen). I read the full HTML. Its four cells are A(23,6,10), A(23,6,11), A(24,6,8) and A(24,6,10), plus A(32,8,8) in the table's reference note. No value for (21,6,7).
- Newer arXiv papers. The arXiv search for "constant weight codes" and for "constant-weight code", sorted newest first, returned the same 92-result list. A third search, "constant weight binary codes lower bounds", returned 31 results. I checked every 2025–2026 hit that could hold lower bounds for this cell:
  - arXiv:2611.24958 (Iskandar): 13 cells. The only d=6 cell is (29,6,5). No (21,6,7).
  - arXiv:2610.24025 (Dzoba): round-1 and round-2 cells and the "not improved" table are all codes of 1060 words or more, for large n. No (21,6,7).
  - arXiv:2603.00174 (Rosin): 24 cells. The only d=6 cell is (18,6,6). No (21,6,7).
  - arXiv:2611.00173 (Chang): upper bounds for A(19,6,8) only.
  - The other recent hits are not lower-bound tables for binary constant-weight codes: Steiner systems, subfield metric, Lee spheres, nonbinary envelopes, insertion-deletion codes and similar.
- Papers citing Echols (Semantic Scholar API, HTTP 200): 2611.24958, 2611.03682, 2610.24025 and 2609.35051. 2611.03682 and 2609.35051 are kissing-number papers. The abstract of 2611.03682 says it uses weight-8, distance-8 codes, so neither covers a d=6, w=7 cell.
- Recent sources in the table's reference list: the Zenodo records (Gippini, Race) and the e-mail contributions. All are tied to other cells, and the (21,6,7) cell itself still carries sb with no author.

No published value for this cell is 571 or more.

## 3. V3R1T4S repository

- TROPHY_CASE.md on main (raw.githubusercontent.com, HTTP 200, 31306 bytes): no mention of A(21,6,7) or A(21,6,14), and no A(21, entry at all.
- known-knowns/bigger-codes/INDEX.csv on main (HTTP 200, 7579 bytes): no A(20,..), A(21,..) or A(22,..) row.
- Pull requests. The REST API pulls listing answered HTTP 403 with "API rate limit exceeded" (my /rate_limit read showed core remaining 0 of 60). I stopped using that URL and did not retry it. I used the repository's pulls web search pages instead, one request each, all HTTP 200:
  - `is:pr "21,6,7"`: 0 results.
  - `is:pr "A(21,6,7)"`: 0 results.
  - `is:pr "21,6,14"`: 0 results.
  - `is:pr constant-weight-codes in:title`: totalCount 53, all three pages read, 53 distinct titles. None names A(21,6,7) or A(21,6,14), and none names any n = 20, 21 or 22 cell.
  - `is:pr "constant weight" -constant-weight-codes`: no title for this cell.
  - `is:pr 21-6-7` (unquoted, loose match): 82 results. None of the 25 titles on the first page names this cell.
- No existing or pending claim for this cell in that repository was found.

## 4. Codes derived from neighbouring cells

I downloaded each hosted file once from https://aeb.win.tue.nl/codes/cwc/d6/ (all HTTP 200) and decoded it with my own parser.

Two file formats needed care:
- The `$EXEC orbit` files hold generators in 0-based cycle notation, then `..`, then orbit representatives. The codes only come out right when character i of a representative is read as coordinate n-1-i. With that reading, i21.7 gives 570 words and i20.6 gives 232 words, both with weight and distance as tabulated. Reading left to right gives distance 2, which is wrong.
- The `$BASE=16` files are concatenated hex words, 5 digits each for n=20 and 6 digits each for n=22.

Each decoded code checked out, as (size, distinct, weights, min distance):

| file | cell | size, distinct, weights, min distance |
|---|---|---|
| a20.6.7.462H | (20,6,7) | 462, 462, {7}, 6 |
| i20.6 | (20,6,6) | 232, 232, {6}, 6 |
| a22.6.7.759 | (22,6,7) | 759, 759, {7}, 6 |
| a22.6.8.1145H | (22,6,8) | 1145, 1145, {8}, 6 |
| i21.7 | (21,6,7), the record itself | 570, 570, {7}, 6 |

Derived sizes for A(21,6,7):
- Lengthen (20,6,7) by appending a 0: 462.
- Lengthen (20,6,6) by appending a 1: 232.
- Shorten (22,6,7), keeping the words with 0, at the best coordinate: 570. The best coordinate is bit 19 from the right, which is position 2 from the left, the same coordinate the claim names for its start code.
- Shorten (22,6,8), keeping the words with 1, at the best coordinate: 428.
- Complements: the mirror cell (21,6,14) has neighbours (20,6,13)/(20,6,14) = complements of (20,6,7)/(20,6,6), and (22,6,14)/(22,6,15) = complements of (22,6,8)/(22,6,7). So the mirror gives the same four values.

The largest derived value is 570, below M = 571.

## Problems found

None that affect novelty. One limit: the GitHub REST pulls listing was rate-limited (HTTP 403). The pulls web search pages covered the cell name, the mirror cell name and every constant-weight-codes PR title (53 of 53), so the check is complete without the API.

## Reasoning

Several sources are tied at 570 and none goes higher: the live table lower bound (570, sb, unchanged since the claimant's fetch, same page sha256), the best code derivable from hosted neighbouring codes (570), and the published papers and V3R1T4S claims (no value found). M = 571 is strictly greater than all of them and below the upper bound 828. The size is new.

pass: true
