# NOVELTY verdict: constant-weight-codes, cell A(57,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T09:20:00Z

Claim: A(57,4,5) >= 75726.

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- one plain curl of https://aeb.win.tue.nl/codes/Andw.html at 2026-12-10T08:52:46Z; HTTP/2 200; Date 2026-12-10 08:52:47 GMT
- Last-Modified: Tue, 08 Dec 2026 21:24:43 GMT; ETag "203e2-66225f8902585"; content-length 132066
- sha256: de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973
- RECORD.md (fetched 2026-12-10T08:44:40Z): same Last-Modified, ETag, content-length and sha256. Same page, byte for byte.
- Cell as extracted by me (page line 882, identical to RECORD.md): `<td><a href="cwc/d4/a57.4.5.75700H">75700</a><sup>Di</sup></td>`
- Live lower bound 75700 (label Di); 75726 > 75700 (+26) (the page prints no upper bound for this list; the claim package gives the Johnson-recursion bound, not re-derived here).
- Mirror cell A(57,4,52) is not listed in these longer-code lists (the lists cover only w = 5 for d = 4); checked, not present.

## 2. Papers
- arXiv:2608.13906 (HTML text searched for (57,4,5)): no row for this cell.
- arXiv:2607.19550 (HTML searched): no row for this cell.
- arXiv:2611.24958 (HTML Table 1 read; 13 rows: n = 16,20,25,29,29,36,38,39,44,54,55,60,62): no row for this cell.
- Also searched the HTML of arXiv:2610.24025, 2612.10234, 2610.10973, 2611.00173 for this cell: no match. arXiv listing (export API, constant weight codes, newest 30, and a second abstract query) reviewed; nothing newer than 2612.10234 (2026-12-07) concerned this cell. arXiv:2603.00174 covers n <= 35 only (abstract via web search; full text not read).
- Web searches for the cell family found no value. Could not check: full PDF text of papers beyond the HTML versions; non-arXiv sources.

## 3. V3R1T4S
- `gh pr list --state all --search "A(57,4,5)"`: no results. Full list of all 1343 PRs (every state) scanned by title for A(57,4,5) and A(57,4,52): no title matches. The `--search constant-weight-codes` list (101 PRs) contains no claim for this cell.
- TROPHY_CASE.md: no row for this cell. known-knowns/bigger-codes/INDEX.csv (31 lines): no row for this cell. Per-submission INDEX.csv files in the repo: none for this cell.

## 4. Other sources
- `gh search code "a57.4.5"`: Brouwer page copies (TheBenMeadows/brouwer-cwc-mirror, third-party snapshots) show 75700; DenysPiven/constant-weight-codes records.json lists 75726 (claimant site, not independent). No other code file above 75700 found.
- Best other public value found: none found.

## 5. Derived codes
- A(56,4,5) from the page: 70242.
- Shortening A(58,4,5) = 80980: ceil(80980*53/58) = 73999.
- A(58,4,6) is not listed on the page for these lists, so that derivation could not be checked.
- Largest derived: 73999, below M = 75726 (and below the live bound 75700).

## Conclusion
M = 75726 is strictly above the live lower bound 75700, equal to no PR, paper, trophy or derived value found, and the live page is identical to the claimant's RECORD.md fetch. No public value >= M for A(57,4,5) or its mirror was found.

pass: true
