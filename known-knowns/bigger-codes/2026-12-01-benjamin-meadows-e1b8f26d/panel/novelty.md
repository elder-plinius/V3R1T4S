# NOVELTY verdict: constant-weight-codes, cell A(22,10,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:38:52Z

## Object size (own check, written from the definition before any look at verify-it-yourself/, which I did not open)

- `shasum -a 256 object/A-22-10-11-48words.txt`: `e1b8f26d923bae44c0bf9bc01e32358d08549185a8928520fa950a0fd732cad4` (matches the claim).
- My stdlib script (my scratch folder, mycheck.py) output: `M 48 distinct 48 weights [11]` and `mindist 10`. So M = 48 for (22,10,11).

## 1. Brouwer's live table

One curl of https://aeb.win.tue.nl/codes/Andw.html, started at `2026-12-01T03:35:46Z` (from `date -u`):

- HTTP status `200`
- Date: `Tue, 01 Dec 2026 03:35:47 GMT`
- Last-Modified: `Mon, 30 Nov 2026 16:59:23 GMT`
- Content-Length: `130741`
- sha256 of the body: `eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef` (same bytes as the claimant's RECORD.md fetch; the ETag `"1feb5-6618154ef9d4e"` is also the same)

Cell, section "Bounds on A(n,10,w)", row 22, column 11:

```
<td><a href="cwc/d10/i22.11">46</a><sup>c</sup>-79<sup>Po</sup></td>
```

Lower bound 46 (label c: "circulant, or code with cyclic group."), upper bound 79 (label Po: Sven Polak, arXiv:1703.05171). The mirror cell A(22,10,22-11) is this same cell (w = n/2). No note on the page names A(22,10,11): a grep for `(22,10` finds only the Nu reference line "A(22,10,10) ≥ 46, ...", and the notes under the d=10 table do not mention n=22. The hosted code i22.11 (HTTP 200, Last-Modified `Mon, 29 Mar 2010 10:34:29 GMT`, 81 bytes) is a `$EXEC cycle` generator file, consistent with the c label.

48 > 46 and 48 <= 79.

## 2. Published papers

- arXiv:2608.13906 (Echols), abs and HTML both HTTP 200. I parsed Table 1 and got 124 rows (the abstract says 124). The only n=22 row is (22,6,8). Of the d=10 rows, none has n=22 or w=11 except (30,10,11). The code repository it names (github.com/williamechols/cwc-seeded-tabu-search, tree API HTTP 200, 140 paths, not truncated) has no file for 22/10/11.
- arXiv:2607.19550 (Lysenstøen), abs and HTML HTTP 200. Its abstract covers d=6 cells only. The HTML text contains no A(n,10,w).
- arXiv API searches (both HTTP 200), sorted by submission date, for abstracts containing "constant weight codes" and "constant-weight code", 2025 onward. The relevant recent papers are 2611.24958 (Adel, 13 cyclic codes), 2610.24025 (prescribed-automorphism search), 2603.00174 (Rosin) and the kissing-number papers 2609.35051 and 2611.03682. I fetched each HTML version (all HTTP 200) and searched it for `22,10,11` and `A(22,10`: no hits in any. Rosin's tables include (22,10,8) and (22,10,9) and no (22,10,11).
- Papers citing Echols (Semantic Scholar API, HTTP 200): 2611.24958, 2611.03682, 2610.24025 and 2609.35051. All four are checked above, and none lists a value for this cell.
- The table's own reference list: the cell's label is c, with no author. The other recent entries (Di, Ad, E, L, R and others) are emails or papers whose values the table already shows.

## 3. V3R1T4S repository

- raw TROPHY_CASE.md (HTTP 200, 100 lines) and known-knowns/bigger-codes/INDEX.csv (HTTP 200, 31 lines) on main: no `22,10,11`, `A(22,10` or `(22,` entry.
- Pull request list API, state=all, per_page=100: pages 1-10 returned HTTP 200 with 1000 PRs (#258-#1307, created from 2026-10-16 on). None has a title naming (22,10,10/11/12), and none names any (21-23,10,w) cell. Page 11 returned HTTP 403 "API rate limit exceeded", so I stopped for that URL. That leaves PRs below #258 unlisted by this route.
- GitHub search, `repo:elder-plinius/V3R1T4S is:pr "22,10,11"`: HTTP 200, total_count `0`. This covers all PRs, old ones included. A control search for `"25,6,11"` (HTTP 200) found 3 known claim PRs, so the search does match cell strings. A second search, for `"A-22-10-11"`, returned HTTP 403 and was not retried.

No existing or pending claim on this cell was found in the repository.

## 4. Derived codes from neighbouring hosted codes

- Shortening (23,10,11): the hosted a23.10.11.66H (HTTP 200, Last-Modified `Thu, 26 Nov 2026 20:15:24 GMT`, 471 bytes, sha256 `5ed642b52723c707be288351b660ed899d1ebb6a0917b74e087d066589dfadc7`). My script (derive.py) checked it: `words 66 distinct 66 weights [11]`, `min distance 10`. Zero counts per coordinate run from 32 to 40. Best: `shorten A(23,10,11) keep 0s -> A(22,10,11): best (40, 17)`, which is 40 words. This is the claimant's start coordinate (bit 17 from the right = position 5 from the left).
- Shortening (23,10,12), which is the mirror of (23,10,11), keeping the 1s: `best (40, 17)`, again 40 words.
- Lengthening (21,10,11) = (21,10,10) or (21,10,10): the table cell is `38-42` with no hosted file, so lengthening gives 38.
- Largest derived value: 40, below 48.

## Problems found

None that affect novelty. The only gap in coverage is the two HTTP 403 responses (PR list page 11 and the second search). The phrase search that did succeed covers every PR, so neither gap leaves the result open.

## Reasoning

M = 48 is greater than the live table's lower bound of 46 and no greater than its upper bound of 79. No value for A(22,10,11) appears in Echols, Lysenstøen, any newer arXiv paper found, any paper citing Echols, or the V3R1T4S trophy case, index or PRs. The best code derived from neighbouring hosted codes has 40 words. The size is new.

pass: true
