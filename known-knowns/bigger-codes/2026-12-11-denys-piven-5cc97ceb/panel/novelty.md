# NOVELTY verdict: constant-weight-codes, cell A(51,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Fri Dec 11 21:24:00 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Fetched once with plain curl at 2026-12-11T21:13:20Z (date -u before and after).
- HTTP/2 200; Last-Modified: Fri, 11 Dec 2026 12:42:13 GMT; ETag "20654-6625b0571a7a5"; content-length 132692 (file size 132692 bytes).
- sha256: 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb.
- Compared with RECORD.md (fetched 21:11:47Z): Last-Modified, ETag, length and sha256 are identical. The live page matches RECORD.md.
- Cell, in the list "Bounds on A(n,4,5)" ("Lower bounds only"), n = 51: `<td><a href="cwc/d4/a51.4.5.47460H">47460</a><sup>Can</sup></td>`. Live lower bound 47460 < M = 47797. No upper bound is printed; the Johnson bound 49980 (derived in RECORD.md) is above M.
- The mirror cell A(51,4,46) is not listed on the page (the list for A(n,4,5) is the only place; no A(n,4,46) list exists).
- Same list, neighbours: n=50: 43960 (Di), n=52: 51572 (Ra2), n=53: 56431 (Ra2). The running text under the list also gives A(50,4,5) >= 42924 (group code, [MS2]); no sentence gives a value for n=51.

## 2. Papers
- arXiv listing (export.arxiv.org, sorted by submission date, 30 results, newest 2026-12-07) read by title and abstract. Papers on d=4 weight 5: 2611.24958 (thirteen codes, including A(55,4,5) >= 66144 and A(62,4,5) >= 107360; abstract names no n=51 value); 2610.24025 (d=6 cells only); 2607.19550 (A(23,6,10) etc.; not this cell); 2608.13906 ("124 new constructions", seeded bit-swap tabu search): I searched its HTML version for "51 4 5" patterns and for numbers 47xxx and found no occurrence for this cell. 2612.10234 and the others in the listing concern other topics (by title); not read in full.
- The full PDFs could not be converted to text here (no pdftotext), so only the HTML text of 2608.13906 and 2607.19550 was searched, and the other papers only by abstract.
- Web search for the cell: could not check (no web search run).
- No value for A(51,4,5) above 47460 found in any paper checked.

## 3. V3R1T4S
- `gh pr list ... --search "A(51,4,5)"` returned no PRs. General list (`--search constant-weight-codes`, 126 PRs fetched, json): no PR with a title naming A(51,4,..) or A(50,4,..) (regex over titles); no PR by another author for the cell or its mirror A(51,4,46). Other-author claims seen concern other cells (e.g. A(22,4,8), A(8x,7) cells).
- TROPHY_CASE.md (31306 bytes): no line for A(51,4,5) or 47797 (A(51,6,5) and A(51,6,6) are other cells).
- known-knowns/bigger-codes/INDEX.csv (31 lines): no row for n=51,d=4,w=5.

## 4. Other sources
- `gh search code "a51.4.5"`: hits are copies of the table with 47460 (TheBenMeadows/brouwer-cwc-mirror, alexlegeartis/KissingNumbers, drakestapleton/omega-principia, Develata/AI-Barking) and DenysPiven/constant-weight-codes (the claimant's own site; its docs/data/records.json lists codes/d4/a51.4.5.47797.txt, i.e. this same work, not independent). No independent value above 47460 found.

## 5. Derived codes
- A(50,4,5) = 43960 (coordinate appended, 0): 43960 (also A(50,4,5) >= 42924 in text).
- Shortening A(52,4,5) = 51572: ceil(51572*47/52) = 46614 (floor 46613).
- A(52,4,6) with a coordinate fixed to 1: no A(n,4,6) list value for n=52 exists on the page, and the running text gives no A(52,4,6); could not derive (the only A(.,4,6) values in the text are n = 35, 36, 47, 48 and n = 64).
- Largest derived value: 46614, below the live lower bound 47460 and below M = 47797.

## Lineage check (own computation on the package's object)
- Downloaded the table's hosted codes a50.4.5.43960H (43960 words) and a51.4.5.47460H (47460 words); decoded the object (47797 distinct words) and intersected as integers (bit i = coordinate i; length-50 words read as length 51 with coordinate 50 zero): shared with the A(50,4,5) code: 42216; shared with the A(51,4,5) code: 3564. Both match the claimed numbers. The object descends mainly from the Di A(50,4,5) code, as HOW_WE_FOUND_IT.md says. The hunt3 smoke test was not run (not needed for novelty).

## Conclusion
M = 47797 exceeds the live lower bound 47460 (label Can, still the value on the page fetched now) and the largest other public or derived value found (47460 in the table; 46614 by shortening). No independent claim, paper value or other source at or above M was found. Limits: web search not run; arXiv papers checked by abstract, with full text only for two HTML versions.

pass: true
