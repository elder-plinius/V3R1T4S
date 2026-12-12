# NOVELTY verdict: constant-weight-codes, cell A(52,6,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 11:13:15 UTC 2026

M = 12713 (claimed A(52,6,6) >= 12713).

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- One plain curl of https://aeb.win.tue.nl/codes/Andw.html at 2026-12-10 11:11:54 UTC.
- HTTP/2 200; Last-Modified: Tue, 08 Dec 2026 21:24:43 GMT; ETag "203e2-66225f8902585"; content-length 132066 (file is 132066 bytes).
- sha256: de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973.
- RECORD.md (fetched 2026-12-10T11:07:27Z) gives the same Last-Modified, ETag, length and sha256: same page, byte for byte.
- Cell, in the h3 section "Values of A(n,6,6)", line 1387, row n = 52: `<td><a href="cwc/d6/a52.6.6.12712H">12712</a><sup>Sma</sup>-17680</td>`. Lower bound 12712 (Sma), upper bound 17680.
- 12712 < 12713 <= 17680: holds.
- Mirror cell A(52,6,46): not listed in the page (grep for a52.6.46 finds nothing; the only a52.6.* entries are a52.6.5.1976H and a52.6.6.12712H).

## 2. Papers
- arXiv:2608.13906 (abstract page and HTML full text): 124 new constructions; the text contains no A(52,6,6) / A(52,6,46) entry and no 12712 or 12713 (only n=52 rows seen are for d=10 and d=8).
- arXiv:2607.19550 (abstract and HTML): about A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8); no value for this cell.
- Also searched the full HTML text of 2610.24025, 2611.24958, 2612.10234 and 2611.03682 for "52,6,6", "52,6,46", 12712, 12713: no hits.
- arXiv listing (export.arxiv.org API, query "constant weight codes", newest 30, latest entry 2026-12-07) and a second query with "Brouwer": no other paper in the lists looked like a table of d=6 lower bounds for n=52 beyond those above. I only read the titles of the rest.
- Web search for "constant weight code" "A(52,6,6)": no paper or page with a value for this cell. Not checked: full text of every paper in the arXiv listing; arXiv listings after 2026-12-07 beyond what the API returned.

## 3. V3R1T4S
- `gh pr list --search "A(52,6,6)"` (and variants "52,6,6", "52, 6, 6", "52,6,46", "12713", "12712"): no pull request with this cell in the title. Searches for 12713/12712 returned unrelated PRs.
- General list (search constant-weight-codes in title, all states, 108 PRs: open, closed and merged): no title with A(n,6,6) for n = 52, or A(52,6,46), or 12713. Titles with weight 6 and n in 50-59: #1407 (OPEN, DenysPiven, A(51,6,6) >= 11865, table 11864) and #443 (CLOSED, A(51,6,6) >= 11187). Other PRs for n=52 are A(52,8,7) (#444, #56). The list is a title search; PR bodies not read.
- TROPHY_CASE.md (100 lines): no A(52,6,6) entry.
- known-knowns/bigger-codes/INDEX.csv exists (30 rows): no A(52,6,6) row (n=52 row is A(52,8,7) only).

## 4. Other sources
- `gh search code "a52.6.6"`: TheBenMeadows/brouwer-cwc-mirror (table copy and INDEX.tsv listing a52.6.6.12619H, 12625H, 12638H, 12712H; all with value 12712 or less), Develata/AI-Barking and drakestapleton/omega-principia (copies of the table cell 12712), DenysPiven/constant-weight-codes (claimant's own site, docs/data/table.json links the 12712H file; not independent). KenWuqianghao lab pages state A(52,6,6) >= 12,619 against table 12,220 (dated 2026-11-10; older than 12712). No source with a value of 12713 or more for A(52,6,6) or A(52,6,46).
- Not checked: other hosts of private/unindexed repositories, mailing lists, direct email to the table's maintainer.

## 5. Derived codes
- A(51,6,6) lower bound on the page: 11864 (Sma). Trivial lower bound for n=52: 11864.
- A(53,6,6) on the page: 13780 (label g), so shortening gives ceil(13780*47/53) = 12220.
- A(53,6,7): the page has no "Values of A(n,6,7)" section (h3 sections for d=6 cover w = 4, 5, 6 only), so this derivation could not be checked.
- Largest derived value: 12220, below 12712 and below M.

## Conclusion
The live table (same page as RECORD.md) lists A(52,6,6) with lower bound 12712 and upper bound 17680; the mirror cell is not listed. No pull request, paper, trophy/index entry, mirror or derivation gives a value >= 12713 for the cell or its mirror. The best other public value found is 12712 (the table itself). M = 12713 is strictly larger than every public value found.

pass: true
