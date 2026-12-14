# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(10,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:55:50Z

## Claim under review

N(10,4,5) >= 244, object object/N-10-4-5-244words.txt. Before reading verify-it-yourself/ (which I did not run or read), I wrote my own check from the definition (my scratch folder, mycheck.py: length 14, first 10 places in {0,1}, last 4 in {0,1,2}, distinct, all-pairs Hamming distance by direct comparison). Output:

```
26101e5b061edde27dd0c54797b233f71381010f1ffc0714b58d81840184fcc6  object/N-10-4-5-244words.txt
words 244 min distance 5 pairs 29646
```

So M = 244 as stated, and the sha256 matches the brief.

## 1. Live table

One plain curl request, started 2026-12-07T20:52:39Z (date -u).

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/23codes.html |
| HTTP status | 200 |
| Date | Mon, 07 Dec 2026 20:52:40 GMT |
| Last-Modified | Tue, 01 Dec 2026 17:15:54 GMT |
| ETag | "cb12-66195adca8180" |
| Content-Length | 51986 (body 51986 bytes) |
| sha256 of body | c3cf993df260096b9e5babe9615460b6b58dbc8b82f66f24eaebe13a3518cdb1 |

This is the same page (same sha256, Last-Modified and ETag) as recorded in the-record-we-beat/RECORD.md.

Axes: the d = 5 tables have header cell "m\n"; rows are m (the page's introduction defines N(m,n,d) with m binary and n ternary coordinates), columns are n. Row 10, column 4 of the first d = 5 table reads `<td>235-<font color="purple">390</font></td>`: lower bound 235, upper bound 390 (purple = semidefinite bound from Litjens 2018, per the page).

Notes naming the cell: only one, "The bounds N(7,4,5) ≥ 45, N(8,4,5) ≥ 85, N(9,4,5) ≥ 144, N(10,4,5) ≥ 235, N(7,5,5) ≥ 104, N(5,8,5) ≥ 513, N(3,10,5) ≥ 736 are due to Oscar Sanchez." It carries no link and no date.

HTML comments near the d = 5 tables and notes: four comments `<!--Pucho, Jue Feb 24, 2011 3:51 am-->` (on N(7,7,5), N(4,10,5), N(5,9,5), N(6,8,5)) and one comment holding an e-mail address after the PacoHH note. None names N(10,4,5).

Introduction: tables cover m > 0, n > 0, extended to m + n <= 14; d <= 2 and d >= m+n-1 settled. Stated relations: upper bounds N(m+1,n,d) <= 2N(m,n,d) and N(m,n+1,d) <= 3N(m,n,d); in table comments (d = 3) "N(b+2,t-1,d) >= N(b,t,d)" and "2/3 of N(...)".

## 2. Derived lower bounds

Computed by my script (my scratch folder, parse.py) from the lower bounds parsed out of the fetched page, with HTML comments stripped. Cells with m + n = 15 are outside the page's tables.

| relation | source cell | table entry | gives |
|---|---|---|---|
| lengthening, binary: N(m-1,n,d) | N(9,4,5) | 144-216 | 144 |
| lengthening, ternary: N(m,n-1,d) | N(10,3,5) | 128-158 | 128 |
| shortening, binary: ceil N(m+1,n,d)/2 | N(11,4,5) | outside the tables | - |
| shortening, ternary: ceil N(m,n+1,d)/3 | N(10,5,5) | outside the tables | - |
| puncturing, binary: N(m+1,n,d+1) | N(11,4,6) | outside the tables | - |
| puncturing, ternary: N(m,n+1,d+1) | N(10,5,6) | outside the tables | - |
| page relation N(m+2,n-1,d) >= N(m,n,d), as N(10,4,5) >= N(8,5,5) | N(8,5,5) | 180-288 | 180 |
| ternary place restricted to two symbols: ceil 2/3 N(9,5,5) | N(9,5,5) | 318-534 | 212 |
| a binary place read as ternary: N(m+1,n-1,d) | N(11,3,5) | 192-292 | 192 |
| larger distance: N(m,n,d+1) | N(10,4,6) | 96-144 | 96 |
| puncture ternary, lengthen binary: N(m-1,n+1,d+1) | N(9,5,6) | 112-192 | 112 |
| puncture binary, lengthen ternary: N(m+1,n-1,d+1) | N(11,3,6) | 88-107 | 88 |
| two binary places as ternary: N(12,2,5) | N(12,2,5) | 192-213 | 192 |
| N(13,1,5) | N(13,1,5) | 128-156 | 128 |
| N(14,0,5) (binary) | N(14,0,5) | 128 | 128 |
| restrict twice: ceil 4/9 N(8,6,5) | N(8,6,5) | 453-755 | 202 |
| page relation twice: N(6,6,5) | N(6,6,5) | 144-216 | 144 |

Largest derived value: 212 (from N(9,5,5) >= 318). The table entry 235 is above every derived value, and 244 > 235 > 212.

Upper side: 244 <= 390 (table). The page's upper relations give 2 x 216 = 432 (from N(9,4,5)) and 3 x 158 = 474 (from N(10,3,5)), both above 244.

## 3. Literature

Forum posts: the only note naming N(10,4,5) (the Oscar Sanchez note) links no forum post, so there was no forum post to open for this cell.

Blog pages the page links for d = 5 (one curl request each, both HTTP 200):
- http://quinielandia.blogspot.com/2011/02/todas-las-combinaciones-distancia-5.html (fetched 2026-12-07T20:53:28Z, sha256 c735cfbb1566950f67c69dd8696b3ed30b6d1407dd52cbd2e02a17dbd416e4bc): record table for distance 5, codes in a ZIP; names no 10-binary, 4-ternary code in the text.
- http://quinielandia.blogspot.nl/2011/11/mejoras-en-distancia-5.html (redirected to .com; fetched 2026-12-07T20:53:29Z, sha256 aebae875de63956354982cdecd4b60e10852d00c43517d1aa4da6e172c54a9b0): lists 10 improvements in the blog's "xxTyyD" naming (T = ternary, D = binary), none of them 04T10D. Its updated record-table image (d5.JPG, s1600 version, one request, HTTP 200) reads 234 at row D = 10, column T = 04, i.e. N(10,4,5) >= 234 in Nov 2011, below the table's 235 and below 244.

arXiv (one search request each, sorted newest first, all HTTP 200, 2026-12-07T20:53:57Z to 20:54:24Z): "mixed binary ternary codes", "football pool", "quiniela" (no results), "mixed binary/ternary", "mixed Hamming packings".
- arXiv:2310.01883 (Naszvadi, Koniorczyk, Oct 2023; abstract page HTTP 200): MILP upper bounds for mixed Hamming packings; the page's commented-out note lists its bounds as N(7,1,3), N(4,3,3), N(6,2,3), N(3,4,3), N(2,5,3) upper bounds. Nothing for N(10,4,5), and nothing on the lower side.
- arXiv:2611.27637 (Naszvadi, Tukora, Kužel, Koniorczyk, 20 Nov 2026): QUBO benchmarks from mixed Hamming packing; I fetched the PDF once (HTTP 200) and searched its text: its 133 instances have certified optima of at most a few dozen words; no N(10,4,5) value appears (the only "235" in the text is an instance size in a QUBO table, unrelated).
- arXiv:1606.06930 (Litjens): source of the purple upper bounds, already in the table.
- arXiv:2504.01932 (covering codes, semidefinite lower bounds on K_q(n,r)), arXiv:2210.00531 (second-order football pool covering), arXiv:2611.19255 (integer semidefinite programming): no packing lower bound for mixed binary/ternary codes.
No 2025 or 2026 source found gives N(10,4,5) >= 244 or more.

## 4. Repository check

- TROPHY_CASE.md on main (raw.githubusercontent.com, HTTP 200, 31306 bytes): no entry for mixed binary/ternary codes; the matches for "Brouwer" are constant-weight codes only.
- known-knowns/brouwer-mixed-binary-ternary-codes/ on main (GitHub contents API): HTTP 404, no such folder on main.
- Pull requests, state=all, 15 pages of the GitHub API (14 non-empty, 1304 PRs, numbers 1 to 1364): titles and bodies scanned for "brouwer-mixed", "23codes", "binary/ternary", "mixed binary", "N(10,4,5)", "10,4,5". The only claim on this target is PR 1312 (open, 2026-12-01), for N(3,11,3) >= 40824, a different cell. PR 1202 matched on body text and is a q-ary target, unrelated.
- GitHub issue/PR search: "N(10,4,5)" in the repository: total_count 0; "brouwer-mixed": total_count 1 (PR 1312).
No equal or larger claim on N(10,4,5) exists in the repository.

## Problems found

none. Notes: the Oscar Sanchez source for 235 is unlinked and undated, so its construction could not be opened; the table entry itself is the published value it supports. The neighbouring cells with m + n = 15 are outside the page's tables, so shortening and puncturing from them cannot be computed from the page.

## Reasoning

M = 244 is strictly greater than the live table's lower bound 235, than every value derived by one standard step (largest 212) or the two-step chains I tried, than the 2011 forum record 234, and than anything in the arXiv papers found; no claim in the repository covers this cell; and 244 does not exceed the upper bound 390.

pass: true
