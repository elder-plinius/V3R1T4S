# NOVELTY verdict: constant-weight-codes, cell A(31,6,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Sun Dec 13 07:45 UTC 2026 (approx.; fetch at Sun Dec 13 07:29:03-07:29:04 UTC 2026)

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Plain curl of https://aeb.win.tue.nl/codes/Andw.html at Sun Dec 13 07:29:04 UTC 2026: HTTP/2 200, Last-Modified Sat, 12 Dec 2026 21:11:27 GMT, content-length 132946, etag "20752-66276407d33ac", sha256 5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2 (file size 132946). Identical to RECORD.md (same Last-Modified, length, etag, sha256).
- Cell (list "Values of A(n,6,5)", n = 31, page line 1284): `<a href="cwc/d6/i31.5">372</a><sup>c</sup>-415`. Lower 372 < M = 377 <= upper 415. Neighbours: n=30 344, n=32 416 (upper 486), n=33 462.
- The mirror cell A(31,6,26) is not listed for this length.
- Table code i31.5 (`$EXEC cycle`, 12 base rows, cyclic shifts): recomputed 372 distinct words, valid (weight 5, pairwise intersection <= 2).
- Object (377 lines): 377 distinct words, all weight 5 length 31, valid by my own all-pairs check; shares 0 words with the table's 372-word code (recomputed).
- Seed lineage recomputed: seed file has 404 distinct words, valid A(32,6,5); ones per coordinate minimum 47 at coordinate 31; shortening on coordinate 31 gives 357 words; 294 of the object's words are in it (matches the claim).
- Seed vs table's cyclic A(32,6,5) code i32.5 (13 rows, recomputed 416 distinct words, valid): shared words 0 (matches the claim). Table's 416 > 404.
- Smoke test: hunt3 31 6 5 from the 357 shortened words (not from the table's code), 30 s, seed 1: start 357, reached 372 at 2 s and 377 at 6 s, final best 377 (output file 377 words). Reproduces M.

## 2. Papers
- arXiv 2608.13906 and 2607.19550 downloaded and text-searched for (31,6,5) / (31,6,26): no occurrence. Also downloaded the 30 newest results of the arXiv API query "constant weight codes" (export.arxiv.org, newest dated 2026-12-07; includes 2610.24025, 2611.24958, 2608.05038) and searched the text for the cell: no occurrence. Limit: text extraction of tables from PDFs can miss differently formatted entries (e.g. "31 6 5" in a table row), so this is a text search, not a full read. A web search for "A(31,6,5)" found no value for this cell beyond Brouwer's table.

## 3. V3R1T4S
- `gh pr list --search "A(31,6,5)"`: no results. General list constant-weight-codes (135 PRs, all states): title scan for A(31,6,5) or A(31,6,26): none. No PR by anyone claims this cell or its mirror. (Same-author PRs exist for other cells; not relevant.)
- TROPHY_CASE.md (31306 bytes): no mention of this cell. known-knowns/bigger-codes/INDEX.csv (31 lines): no row for A(31,6,5) or A(31,6,26).

## 4. Other sources
- `gh search code "a31.6.5"`: no results; `gh search code "i31.5"`: only unrelated hits (non-code-table files). DenysPiven/constant-weight-codes README (fetched) has no mention of (31,6,5); TheBenMeadows/brouwer-cwc-mirror README likewise (it is a table mirror, so it carries the same 372). Not independent anyway.

## 5. Derived codes
- A(n-1,d,w): A(30,6,5) >= 344 gives 344.
- Shortening A(32,6,5) >= 416: ceil(416*27/32) = 351.
- A(32,6,6) >= 1643 (list and running-text group-code sentence on the page) with a coordinate fixed to 1: ceil(1643*6/32) = 309.
- Largest derived value: 351 < 372 < 377. The package's own claim is a shortening from its own 404-word code plus local search, not a trivial derivation.

## Conclusion
M = 377 is strictly above the live lower bound 372 (and below the printed upper bound 415); the live page matches RECORD.md; no public independent value >= 377 found for the cell (mirror not listed); trivial derivations reach at most 351. Lineage claims (357 shortened words, 294 shared, 0 shared with table codes for both A(31,6,5) and A(32,6,5), seed valid) recomputed and confirmed; smoke test reached 377.

pass: true
