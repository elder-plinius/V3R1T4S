# NOVELTY verdict: constant-weight-codes, cell A(51,6,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T09:20:00Z

Claim: A(51,6,6) >= 11865.

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- one plain curl of https://aeb.win.tue.nl/codes/Andw.html at 2026-12-10T08:52:46Z; HTTP/2 200; Date 2026-12-10 08:52:47 GMT
- Last-Modified: Tue, 08 Dec 2026 21:24:43 GMT; ETag "203e2-66225f8902585"; content-length 132066
- sha256: de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973
- RECORD.md (fetched 2026-12-10T08:44:40Z): same Last-Modified, ETag, content-length and sha256. Same page, byte for byte.
- Cell as extracted by me (page line 1386, identical to RECORD.md): `<td><a href="cwc/d6/a51.6.6.11864H">11864</a><sup>Sma</sup>-16660</td>`
- Live lower bound 11864 (label Sma); 11865 > 11864 (+1); M <= printed upper bound 16660: yes.
- Mirror cell A(51,6,45) is not listed in these longer-code lists (the lists cover only w = 6 for d = 6); checked, not present.

## 2. Papers
- arXiv:2608.13906 (HTML text searched for (51,6,6)): no row for this cell.
- arXiv:2607.19550 (HTML searched): no row for this cell.
- arXiv:2611.24958 (HTML Table 1 read; 13 rows: n = 16,20,25,29,29,36,38,39,44,54,55,60,62): no row for this cell.
- Also searched the HTML of arXiv:2610.24025, 2612.10234, 2610.10973, 2611.00173 for this cell: no match. arXiv listing (export API, constant weight codes, newest 30, and a second abstract query) reviewed; nothing newer than 2612.10234 (2026-12-07) concerned this cell. arXiv:2603.00174 covers n <= 35 only (abstract via web search; full text not read).
- Web searches for the cell family found no value. Could not check: full PDF text of papers beyond the HTML versions; non-arXiv sources.

## 3. V3R1T4S
- `gh pr list --state all --search "A(51,6,6)"`: 1 hit, PR 443 (closed), A(51,6,6) >= 11187 (table 11184), below M. Full list of all 1343 PRs (every state) scanned by title for A(51,6,6) and A(51,6,45): only PR 443 (11187 < M). The `--search constant-weight-codes` list (101 PRs) contains no claim for this cell.
- TROPHY_CASE.md: row 31 lists A(51,6,6) >= 11184 (older table value, below M). known-knowns/bigger-codes/INDEX.csv (31 lines): A(51,6,6) = 11184, below M. Per-submission INDEX.csv files in the repo: none for this cell.

## 4. Other sources
- `gh search code "a51.6.6"`: Brouwer page copies (TheBenMeadows/brouwer-cwc-mirror, third-party snapshots) show 11864; DenysPiven/constant-weight-codes records.json lists 11865 (claimant site, not independent). No other code file above 11864 found.
- Best other public value found: none found.

## 5. Derived codes
- A(50,6,6) from the page: 11158.
- Shortening A(52,6,6) = 12712: ceil(12712*46/52) = 11246.
- A(52,6,7) is not listed on the page for these lists, so that derivation could not be checked.
- Largest derived: 11246, below M = 11865 (and below the live bound 11864).

## Conclusion
M = 11865 is strictly above the live lower bound 11864, equal to no PR, paper, trophy or derived value found, and the live page is identical to the claimant's RECORD.md fetch. No public value >= M for A(51,6,6) or its mirror was found.

pass: true
