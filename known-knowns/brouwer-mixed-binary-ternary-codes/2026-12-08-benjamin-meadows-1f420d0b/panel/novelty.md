# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(3,10,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:08:11Z

## What I checked

1. The live table, one curl request.
2. Every one-step derived lower bound for N(3,10,5) from the neighbouring cells printed on the page.
3. Forum posts linked from notes naming this cell, and arXiv searches (sorted by submission date) for 2025-2026 work on mixed binary/ternary codes, football-pool codes, the Quiniela and mixed Hamming packings, plus arXiv:2310.01883.
4. The V3R1T4S repository: TROPHY_CASE.md, the known-knowns folder for this target, all pull requests (open and closed), and an issue/PR search for the cell.

I also counted the object's size and minimum distance myself, with a script written from the definition before opening anything in verify-it-yourself/ (I did not open that folder at all).

## 1. Live table

`curl -s -D page.headers -o page.html -w 'http_code=%{http_code} size=%{size_download}'`, started at 2026-12-08T16:05:50Z (`date -u`):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Tue, 08 Dec 2026 16:05:50 GMT |
| Last-Modified | Tue, 08 Dec 2026 13:14:42 GMT |
| ETag | "cb61-6621f2015b144" |
| Content-Length | 52065 (52065 bytes received) |
| sha256 | 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7 |

This is the same page (same sha256, ETag and Last-Modified) as the one recorded in the-record-we-beat/RECORD.md.

The cell: section "d = 5", second table, whose header row reads `m\n | 8 9 10 11 12 13 14`. Row m = 3 reads `216 | 486-601 | 736-1519 | 1944-3964`, so the column n = 10 holds `<td>736-<font color="purple">1519</font></td>`. **Lower bound 736, upper bound 1519.** My parser of all tables (my scratch folder, parse_table.py) gives the same cell: `target N(3,10,5): (736, 1519, '736-1519')`.

Notes on the page that name this cell: only one, in the d = 5 notes: "The bounds N(7,4,5) ≥ 45, N(8,4,5) ≥ 85, N(9,4,5) ≥ 144, N(10,4,5) ≥ 235, N(7,5,5) ≥ 104, N(5,8,5) ≥ 513, N(3,10,5) ≥ 736 are due to Oscar Sanchez." It has no link and no construction. No other note and no HTML comment on the page mentions N(3,10,5). The HTML comments near the d = 5 tables are forum attributions ("Pucho, Jue Feb 24, 2011 3:51 am" on N(7,7,5), N(4,10,5), N(5,9,5), N(6,8,5)) and a contact comment, none about this cell. The newest d = 5 note is "The bound N(8,5,5) ≥ 192 is due to Warren Smith (email, 2026-12-07)", which shows the page is being kept current.

What the introduction says matters here:
- Tables cover m > 0, n > 0, extended to m + n ≤ 14 (this cell has m + n = 13).
- Improvements are in red, the semidefinite upper bounds are in purple (Litjens, arXiv:1606.06930).
- Upper bounds that follow from N(m+1,n,d) ≤ 2N(m,n,d) and N(m,n+1,d) ≤ 3N(m,n,d) carry no reference.
- HTML comments elsewhere name the relations N(b+2,t-1,d) ≥ N(b,t,d), "2/3 of N(...)" and "(u,u+v)".

## 2. Derived bounds (one standard step, from the printed lower bounds)

Output of parse_table.py (my scratch folder), which reads the cells off the live page:

| relation | source cell (printed lower bound) | gives N(3,10,5) ≥ |
|---|---|---|
| lengthening, binary: N(m,n,d) ≥ N(m-1,n,d) | N(2,10,5) = 729 | 729 |
| lengthening, ternary: N(m,n,d) ≥ N(m,n-1,d) | N(3,9,5) = 486 | 486 |
| shortening, binary: ⌈N(m+1,n,d)/2⌉ | N(4,10,5) = 1458 | 729 |
| shortening, ternary: ⌈N(m,n+1,d)/3⌉ | N(3,11,5) = 1944 | 648 |
| puncturing, binary: N(m+1,n,d+1) | N(4,10,6) = 729 | 729 |
| puncturing, ternary: N(m,n+1,d+1) | N(3,11,6) = 729 | 729 |
| ternary place as two binary places: N(3,10,5) ≥ N(1,11,5) | N(1,11,5) = 729 | 729 |
| binary place replaced by ternary: N(3,10,5) ≥ N(4,9,5) | N(4,9,5) = 729 | 729 |
| ternary restricted to two symbols: ⌈2/3 N(2,11,5)⌉ | N(2,11,5) = 972 | 648 |

All source cells are inside the page's tables (I read the d = 5 and d = 6 cells by eye as well, and they match). The page's (u,u+v) relation does not apply to an odd distance 5 at this length in any way that gives a value for this cell, and the upper-bound relations give no lower bound.

**Largest derived value: 729.** Printed value: 736. M = 767 is greater than both: 767 > 736 ≥ 729. It is also below the upper bound 1519.

## 3. Literature

- **Forum posts linked from notes that name this cell:** none exist. The only note naming N(3,10,5) carries no link, so there was nothing to open.
- **arXiv API** (export.arxiv.org, one request per query, sortBy=submittedDate descending; all HTTP 200). Queries and their relevant hits:
  - `"mixed binary" AND ternary AND codes`: 2 results. Only arXiv:1606.06930 (2016, semidefinite upper bounds) is about these codes.
  - `"football pool"`: 2 results, arXiv:2504.01932 (2025, semidefinite lower bounds for covering codes; covering, not packing) and arXiv:2210.00531 (2022). Neither gives a packing bound for N(3,10,5).
  - `quiniela`: 0 results.
  - `"mixed binary/ternary"`: 4 results. Only arXiv:1606.06930 is relevant.
  - `"binary/ternary" AND code`: 21 results. None of the 2025-2026 entries concerns mixed binary/ternary packings.
  - `"mixed hamming"`: 4 results, including arXiv:2310.01883v1 and arXiv:2611.27637v1 (2026-11-20, a QUBO benchmark from mixed Hamming packings).
  - `"mixed alphabet" AND codes` and title `"mixed codes"`: these hits are about ring-linear, LCD, quantum and perfect codes. No bound for this cell.
- **arXiv:2310.01883** (Naszvadi, Koniorczyk; named in an HTML comment on the page). The API and abs page (HTTP 200) show only v1 (2023-10-03): "Reduction and efficient solution of MILP models of mixed Hamming packings yielding improved upper bounds". It gives upper bounds only. The page credits it with N(7,1,3), N(4,3,3), N(6,2,3), N(3,4,3), N(2,5,3) upper bounds. Nothing for N(3,10,5).
- **arXiv:2611.27637v1** (the newest relevant preprint). I fetched the full HTML (HTTP 200, 485357 bytes) and searched it for "3,10,5", "736" and "767": no match. Its instances are ones whose optima are certified exactly by MILP, so they are small instances, not this cell.
- **arXiv:1606.06930** (Litjens, named on the page): upper bounds only. It is the source of the purple upper bound 1519.

No source I opened gives a lower bound for N(3,10,5) above 736.

## 4. V3R1T4S repository

All of these used plain curl, one request per URL:

- `raw.githubusercontent.com/.../main/TROPHY_CASE.md`: HTTP 200, 31306 bytes. Searching for `23codes|binary-ternary|binary/ternary|N\(3, ?10` gives no match. There is no mixed binary/ternary entry at all.
- `api.github.com/.../contents/known-knowns/brouwer-mixed-binary-ternary-codes?ref=main`: HTTP 404 (the folder does not exist on main), so there is no merged claim.
- Search `repo:elder-plinius/V3R1T4S "N(3,10,5)"` (issues and PRs): HTTP 200, total_count 0.
- Search `"brouwer-mixed" is:pr`: HTTP 200, 4 results, all open claims on other cells:
  - #1312: N(3,11,3) ≥ 40824
  - #1365: N(5,9,7) ≥ 78
  - #1366: N(10,4,5) ≥ 244
  - #1367: N(4,10,7) ≥ 89
- All pull requests, state=all, pages 1 to 15 at 100 per page (every page HTTP 200; 1324 PRs, numbers 1 to 1384). I searched titles and bodies for this target or the cell. The hits are the same four open PRs plus #1202 (closed, a different target). No PR mentions N(3,10,5).
- None of the four pending cells gives N(3,10,5) more than 729 by one standard step. For example, N(10,4,5) and the d = 7 cells are far from this cell or at a larger distance.

## Size of the object (my own check)

- `shasum -a 256 object/N-3-10-5-767words.txt` gives 1f420d0bde06f16f6d5838cf90d1c11b84e8aee82bb080a9cbc832241ab42d78, matching the claim.
- My script (mycheck.py in my scratch folder) was written from the definition before I looked at the claimant's checker. It outputs: `words 767 distinct 767`, `pairs 293761 min distance 5 distribution {5: 25810, 6: 37752, 7: 25261, 8: 80641, 9: 65557, 10: 34847, 11: 18214, 12: 5144, 13: 535}`.
- Alphabet checks passed: 0/1 in the first 3 places, 0/1/2 in the last 10.

So M = 767 is the real size of a valid code.

## Problems found

None for novelty. Two side notes, neither affecting the verdict:

- The journal search in the success criterion was covered here only through arXiv and the sources the page names. I did not query journal databases.
- The page's "Constructions are given here" link in the d = 5 notes belongs to the N(7,6,5)/N(5,9,5) note, not to this cell, so I did not open it.

## Reasoning

- The live table (fetched today, unchanged since the claimant's fetch) gives 736 as the lower bound.
- Every one-step derived value from the printed neighbouring cells is at most 729.
- No arXiv source from 2025-2026, and no source the page names, gives a lower bound for this cell.
- The V3R1T4S repository has no merged or pending claim on N(3,10,5).
- M = 767 is strictly greater than all of these and does not exceed the upper bound 1519. The size is new.

pass: true
