# NOVELTY verdict: constant-weight-codes, cell A(49,6,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T09:20:00Z

Claim: A(49,6,6) >= 10135.

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- one plain curl of https://aeb.win.tue.nl/codes/Andw.html at 2026-12-10T08:52:46Z; HTTP/2 200; Date 2026-12-10 08:52:47 GMT
- Last-Modified: Tue, 08 Dec 2026 21:24:43 GMT; ETag "203e2-66225f8902585"; content-length 132066
- sha256: de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973
- RECORD.md (fetched 2026-12-10T08:44:40Z): same Last-Modified, ETag, content-length and sha256. Same page, byte for byte.
- Cell as extracted by me (page line 1384, identical to RECORD.md): `<td><a href="cwc/d6/a49.6.6.10134H">10134</a><sup>Di</sup>-13793</td>`
- Live lower bound 10134 (label Di); 10135 > 10134 (+1); M <= printed upper bound 13793: yes.
- Mirror cell A(49,6,43) is not listed in these longer-code lists (the lists cover only w = 6 for d = 6); checked, not present.

## 2. Papers
- arXiv:2608.13906 (HTML text searched for (49,6,6)): no row for this cell.
- arXiv:2607.19550 (HTML searched): no row for this cell.
- arXiv:2611.24958 (HTML Table 1 read; 13 rows: n = 16,20,25,29,29,36,38,39,44,54,55,60,62): no row for this cell.
- Also searched the HTML of arXiv:2610.24025, 2612.10234, 2610.10973, 2611.00173 for this cell: no match. arXiv listing (export API, constant weight codes, newest 30, and a second abstract query) reviewed; nothing newer than 2612.10234 (2026-12-07) concerned this cell. arXiv:2603.00174 covers n <= 35 only (abstract via web search; full text not read).
- Web searches for the cell family found no value. Could not check: full PDF text of papers beyond the HTML versions; non-arXiv sources.

## 3. V3R1T4S
- `gh pr list --state all --search "A(49,6,6)"`: no results. Full list of all 1343 PRs (every state) scanned by title for A(49,6,6) and A(49,6,43): no title matches. The `--search constant-weight-codes` list (101 PRs) contains no claim for this cell.
- TROPHY_CASE.md: no row for this cell. known-knowns/bigger-codes/INDEX.csv (31 lines): no row for this cell. Per-submission INDEX.csv files in the repo: none for this cell.

## 4. Other sources
- `gh search code "a49.6.6"`: Brouwer page copies (TheBenMeadows/brouwer-cwc-mirror, third-party snapshots) show 10134; DenysPiven/constant-weight-codes records.json lists 10135 (claimant site, not independent). No other code file above 10134 found.
- Best other public value found: none found.

## 5. Derived codes
- A(48,6,6) from the page: 9729.
- Shortening A(50,6,6) = 11158: ceil(11158*44/50) = 9820.
- A(50,6,7) is not listed on the page for these lists, so that derivation could not be checked.
- Largest derived: 9820, below M = 10135 (and below the live bound 10134).

## Conclusion
M = 10135 is strictly above the live lower bound 10134, equal to no PR, paper, trophy or derived value found, and the live page is identical to the claimant's RECORD.md fetch. No public value >= M for A(49,6,6) or its mirror was found.

pass: true
