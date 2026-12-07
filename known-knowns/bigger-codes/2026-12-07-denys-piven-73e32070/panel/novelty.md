# NOVELTY verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:34:00Z

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- One plain curl -D of https://aeb.win.tue.nl/codes/Andw.html at 2026-12-07T20:32:38Z: HTTP/2 200, Last-Modified Mon, 07 Dec 2026 13:02:33 GMT, content-length 131721, etag "20289-6620ad6d773bf".
- sha256 60020fb9c3d685ffd3a7e27b85a04725c9c4d23b1bdd0feac9a6c494a6bb1d14; RECORD.md line 14 gives the same value (match, page unchanged since the claimant's fetch).
- Section "Bounds on A(n,6,w)", row 26, column 11: 12504<sup>Mea</sup>-42017<sup>Mo</sup> (link cwc/d6/a26.6.11.12504H). Lower 12504 and upper 42017 confirmed.
- Columns of the d=6 table run w=4..14 (row 26 ends at w=13: 16254); no w=15 column exists, so A(26,6,15) is not listed separately (it equals A(26,6,11) by complement).
- Source entries: "Mea: Benjamin Meadows, A(30,12,9) >= 45 and much more (emails, 2026-11-26,27,28, 2026-12-01)." "Mo: B. Mounits, T. Etzion & S. Litsyn, New upper bounds on codes via association schemes and linear programming, Adv. Math. Commun. 1 (2007) 173-195, show A(19,6,7) <= 519, A(22,6,11) <= 5033, A(26,6,11) <= 42017."
- Claim 12544 > 12504 and <= 42017: holds.

## 2. Papers
- arXiv:2608.13906 (Echols, seeded bit-swap tabu search): abstract page and HTML text search give no value for A(26,6,11)/A(26,6,15); no value.
- arXiv:2607.19550 (Lysenstoen): reports A(23,6,10)>=2979, A(24,6,10)>=4214 (also mentions A(23,6,11), A(24,6,8)); no value for this cell.
- arXiv:2609.35051 (Yang et al., kissing numbers): no A(n,d,w) content for this cell; no value.
- arXiv:2603.00174 (Rosin): HTML text search for 26,6,11 / 26,6,15 / 12544 / 125xx found nothing; no value.
- Extra: arXiv:2610.24025 (Dzoba, prescribed-automorphism search): no 26,6,11 entry found in HTML text (a web search snippet says it lists A(27,6,11) >= 19305, below the table's 19344). No value for this cell.
- Web search ("A(26,6,11)", "12544" + a26.6.11) found no source stating 12544. Caveat: papers checked via text search of the arXiv HTML and abstract pages, not by reading each table by eye.

## 3. V3R1T4S
- gh PR search (all states) for "26,6,11", "26-6-11", "A(26,6,15)", "A26_6_11", "12544": only #1316 (closed, A(26,6,11) >= 12504, table 12335) and #1276 (closed, 12335, table 12225), both by TheBenMeadows. The 12544 hit is unrelated (PR #25, matrix multiplication). #352 (merged) is A(26,6,9), a different cell.
- TROPHY_CASE.md row 12: A(26,6,11) >= 12222; known-knowns/bigger-codes/codes/ holds A26_6_11_12222.txt only. Nothing larger than 12504 found.

## 4. Other sources
- gh code search "a26.6.11" / "A(26,6,11)": hits are TheBenMeadows/brouwer-cwc-mirror (mirror of the table, 12504), Develata/AI-Barking (copy of the table, 12504), V3R1T4S files (12222), and DenysPiven/constant-weight-codes (the claimant's own repository: codes/d6/a26.6.11.12544.txt/.json, and a doc example naming 12514). Not independent.
- No other repository or post with a value >= 12544 found. Could not check unindexed or private sources.

## 5. Derived codes
Table values: A(27,6,11) 19344 (Ol), A(27,6,12) 24804 (Dz), A(27,6,10) 13338, A(25,6,11) 8733, A(25,6,12) 9910.
- Shortening A(27,6,11) on a coordinate (words with 0 there): average 19344*16/27 = 11463 < 12544.
- A(27,6,12) with a coordinate equal to 1: 24804*12/27 = 11024 < 12544.
- Dzoba's 19305 for A(27,6,11): 19305*16/27 = 11440.
- A(25,6,11)=8733 is a trivial lower bound for A(26,6,11) (append 0): 8733 < 12544.
No trivial derivation reaches 12544. The hosted 12504 code itself is the best start (per the claim, extended by one word then improved by search).

## Conclusion
The live table (fetched 2026-12-07T20:32:38Z, sha256 identical to RECORD.md) still lists 12504 (Mea) to 42017 (Mo) for A(26,6,11), with no separate w=15 entry. None of the five checked papers, the V3R1T4S pull requests and trophy case (best 12504, PR #1316), code searches, or shortening of neighbouring table cells (at most about 11464) reaches 12544. The only 12544 occurrence is in the claimant's own repository. So 12544 is above the live lower bound and below the upper bound, and no public prior value was found.

pass: true
