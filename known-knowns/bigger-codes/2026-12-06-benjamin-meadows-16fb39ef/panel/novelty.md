# NOVELTY verdict: constant-weight-codes, cell A(24,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package, public pages and the provided list of derived bounds; no access to other reviewers' files)
verdict_utc: 2026-12-06T14:21:58Z

## Claim under review

A(24,4,5) >= 1928, object/A-24-4-5-1928words.txt. `shasum -a 256` of the object gave `16fb39ef26b09b6d40c243dfbc0db9cfdad4089a5a9cbff8c755b284b4cbc88a`, which matches the brief.

I wrote my own checks (derive.py, orbit_rev.py, hashprobe.py in my scratch folder) from the definitions before looking at the claimant's checker, and I did not use verify-it-yourself/ for any result below. My script's sanity check of the object gave: `object: M=1928 len_ok=True alpha_ok=True weight_ok=True distinct=True min_distance=4`.

## 1. Live table (Brouwer, Andw.html)

One plain curl at 2026-12-06T14:16:52Z (from `date -u`):

- HTTP status 200
- `date: Sun, 06 Dec 2026 14:16:53 GMT`
- `last-modified: Sun, 06 Dec 2026 10:58:03 GMT`
- `content-length: 131381`, `etag: "20135-661f4fbb96d13"`
- sha256 of the body: `400c51a900910af97204f5a9042e5bb5f7f2ab4cec8c6ad40a542d477c18ef7d`. This is byte-identical to the snapshot in the-record-we-beat/RECORD.md.

The cell is in the section "Bounds on A(n,4,w)", row 24, column w=5:

```
<td><a href="cwc/d4/a24.4.5.1926H">1926</a><sup>Mea</sup></td>
```

- **Lower bound: 1926.** The label Mea is "Benjamin Meadows, A(30,12,9) ≥ 45 and much more (emails, 2026-11-26,27,28, 2026-12-01)".
- **Mirror cell:** the d=4 table prints only w <= n/2, so A(24,4,19) is this same entry. No separate cell is printed.
- **Upper bound:** the d=4 section says "For now, lower bounds only". No upper bound is printed. The Johnson bound from the table's own values: floor(24·A(23,4,4)/5) = floor(24·419/5) = **2011** (A(23,4,4) = 419 is marked optimal), and floor(24·1771/19) = 2237. M = 1928 is below 2011.
- **Notes:** no note on the page names A(24,4,5) or A(24,4,19). A grep for `24,4,5`, `24,4,19` and `24.4.5` found only the cell itself. The separate "Bounds on A(n,4,5)" table starts at n = 29.

## 2. Literature

**arXiv:2608.13906 (Echols).** Abstract page HTTP 200 and PDF HTTP 200, v1 dated 14 Aug 2026. Table 1 (124 cells) has entries only for d = 6, 8, 10, 12 and 14. It has no d = 4 entry, so no value for (24,4,5).

**arXiv:2607.19550 (Lysenstoen).** HTTP 200, v1 dated 21 Jul 2026. Every cell it names has d = 6: (23,6,10), (24,6,10), (23,6,11), (24,6,8) and others. No value for this cell.

**Newer arXiv papers.** I ran three arXiv API searches, sorted by date and limited to 60 results each, all HTTP 200: "constant weight codes", "constant-weight code" and "constant weight code". From 2025 onward, these papers state lower-bound values:

- arXiv:2611.24958 (Adel, 13 codes). Its table lists (16,4,7), (20,4,5), (25,4,6) = 7,800, (29,4,5), (29,6,5), and (36..62,4,5). It has no (24,4,5).
- arXiv:2610.24025 (Dzoba). d = 6 only.

I also grepped arXiv:2610.10973, 2611.26226 and 2611.00173 (the last is an upper bound for A(19,6,8)). None has a value for this cell.

**Papers citing Echols.** One Semantic Scholar request (HTTP 200) returned four citing papers: 2611.24958, 2611.03682, 2610.24025 and 2609.35051. Greps of the PDFs of 2611.03682 and 2609.35051 found no (24,4,5) value.

**Recent sources in the table's reference list:**

- arXiv:2603.00174 (Rosin): no (24,4,5) match in its text.
- Race's Zenodo record 24544651 (label Ra) covers A(n,4,w) for 24 <= n <= 30. The record metadata (HTTP 200) restricts it to "7 ≤ w ≤ 15", so it does not cover w = 5 or its mirror w = 19.

The other recent labels are email submissions, and the live cell already reflects them.

No published value of 1928 or more was found for this cell.

## 3. The repository (V3R1T4S, main branch and pull requests)

**Main branch files** (fetched from raw.githubusercontent.com, both HTTP 200):

- TROPHY_CASE.md (sha256 `83af764f…6113`): no row for A(24,4,5) or A(24,4,19).
- known-knowns/bigger-codes/INDEX.csv (sha256 `e7ed745e…2ff7`): no row for A(24,4,5) or A(24,4,19).

**Pull requests:**

- Three GitHub searches (HTTP 200), for "A(24,4,5)", "24,4,5" in the title and "24,4,19", each returned the same single PR: #1280, closed, "[claim] constant-weight-codes: A(24,4,5) >= 1926 (table 1923)".
- The full pull list (state=all, 13 pages of 100, every page HTTP 200; 1295 PRs, highest number 1354) has only PR #1280 for this cell. It is closed and not merged, and its value 1926 is smaller than 1928. It equals the table's current value, which came from the same contributor.
- PR #1348 (merged) is A(25,4,6) >= 7891, the stage-1 code the claim starts from. I fetched its object from main (HTTP 200, sha256 `644da944…340d`, 7891 words, all of length 25 and weight 6, distinct). Its keep-ones shortenings give at most **1900** words, at coordinate 18. This matches the claimant's account and is below 1928.

No existing or pending claim in the repository has 1928 or more for this cell.

## 4. Derived codes

### The provided list (fetch/bars, made by the claimant's side, treated as unverified)

**known_bars.tsv** has one row for this cell and none for 24-4-19:

```
24-4-5	1926	derived: https://aeb.win.tue.nl/codes/cwc/d4/a24.4.5.1926H (itself)
```

**known_hashes.tsv** has 53 rows for 24-4-5 and none for 24-4-19:

- 25 rows of 1872 (the 7800 code shortened, keeping ones)
- 25 rows of 1904 (i25.5 shortened, keeping zeros)
- 1920 (i24.5 itself)
- 1923 (a24.4.5.1923H itself)
- 1926 (a24.4.5.1926H itself)

**Canonical hash of the object**, computed by me with bit j = character j, sorted, packed little-endian uint64 (no complement, since w = 5 <= 12):

- `34239973b4ae92b898f85c4867c395c91263c160b4f280b90a7e97cbfaf47e87`
- With reversed bit order, as a robustness check: `f03fbf4a004698ea22a0cf023c6f6559c3c38a72be0580cf0bd6f321a8c36098`

`grep` for both in known_hashes.tsv found nothing (exit 1). The object is not in the list.

**Spot-check of the best row (1926).** I downloaded the hosted a24.4.5.1926H once (HTTP 200, `last-modified: Sat, 28 Nov 2026 21:54:52 GMT`, sha256 `d98acf1f…656a`, identical to RECORD.md). It has 1926 words, all distinct, all of weight 5, with minimum distance 4. So the size in the row is correct.

The list's hash for this row, `8670044453e9…262c`, is reproduced exactly when each hexadecimal value is written as a 24-character string with the most significant bit first. Decoding with bit i = coordinate i gives `076f651e…6b80` instead. The list's decoding convention is consistent, so this is not an error. The object shares 66 words with the hosted 1926 code.

I also reproduced two rows of the 7800 shortenings exactly: coordinates 0 and 18 (ones) give 1872 words, with hashes `255c95f2…571d` and `3d086226…c06c`.

### Independent computation from hosted neighbour files (each downloaded once)

| neighbour cell (table value) | hosted file | operation onto (24,4,5) | best size |
|---|---|---|---|
| A(25,4,6) = 7800 (Ad) | cwc/d4/a25.4.6.7800H (HTTP 200, sha256 b5884b82…7a9e; checked: 7800 words, weight 6, distance 4) | shorten, keep words with 1 at a coordinate | 1872 (every coordinate) |
| A(25,4,5) = 2380 (BHLÖ) | cwc/d4/i25.5 (HTTP 200, sha256 1eccab7a…17ab; orbit file expanded under its 3 generators: 2380 words, weight 5, distance 4 when character j is read as coordinate n-1-j) | shorten, keep words with 0 | 1904 (every coordinate) |
| A(23,4,5) = 1771 (optimal, no file linked) | none | lengthen by a 0 column | 1771 |
| A(23,4,4) = 419 (optimal, no file linked) | none | lengthen by a 1 column | 419 |

On the i25.5 orbit file: reading character j as coordinate j also gives 2380 words, but with minimum distance 2. The shortening sizes are 1904 at every coordinate under either reading.

Complements: the d=4 table prints only w <= n/2. The mirror cells (25,4,19), (25,4,20), (23,4,18) and (23,4,19) are therefore the same entries as above and add nothing.

Repository code: the merged A(25,4,6) 7891-word code gives at most 1900, as shown in section 3.

The largest derived value I found is 1904, from the hosted codes of neighbouring cells. The largest value of any kind is 1926, the hosted code of this cell itself. Both are below M = 1928.

## Problems found

None that affect novelty. Three points for transparency:

- The table's lower bound 1926 (label Mea) is the claimant's own earlier code. The margin of 2 words is over his own record.
- The d = 4 section prints no upper bound, so the upper-bound test rests on the Johnson bound, 2011, computed from the table's value A(23,4,4) = 419.
- The provided known_hashes.tsv decodes hosted hexadecimal files with the most significant bit as character 0. This differs from the bit-i convention stated in the package README. My membership check covered both bit orders.

## Reasoning

- M = 1928 is strictly greater than the live table's lower bound of 1926 for A(24,4,5) and its mirror A(24,4,19).
- It is strictly greater than every value for this cell in Echols, Lysenstoen and the newer papers checked (none list the cell).
- It is strictly greater than every claim in the repository (largest 1926, PR #1280, closed).
- It is strictly greater than every derived value from hosted neighbour codes (largest 1904) and from the merged 7891 code (1900).
- It does not exceed the Johnson bound 2011.
- The object's canonical hash is not in the provided list of known codes.

pass: true
