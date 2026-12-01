# NOVELTY verdict: constant-weight-codes, cell A(26,8,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:38:47Z

## Claim under review

A(26,8,11) >= 2049, object file object/A-26-8-11-2049words.txt. `shasum -a 256` of the object gave `2c8a4f9d6f470a2cffe3bf1f4aae7e8b5ea654997e2856141cab17672fd9b2d3`, matching the claim.

## 1. Live Brouwer table

One curl request, started at `date -u` = 2026-12-01T03:35:44Z (copy and headers in my scratch folder).

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Tue, 01 Dec 2026 03:35:45 GMT |
| Last-Modified | Mon, 30 Nov 2026 16:59:23 GMT |
| ETag | "1feb5-6618154ef9d4e" |
| Content-Length | 130741 (body 130741 bytes) |
| sha256 | eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef |

This is the same page (same sha256, Last-Modified and ETag) as the claimant's snapshot in the-record-we-beat/RECORD.md.

The cell, section "Bounds on A(n,8,w)", row 26, column w = 11 (page line 1555):

```
<td><a href="cwc/d8/a26.8.11.2044H">2044</a><sup>Ol</sup>-5208<sup>KT</sup></td>
```

Lower bound 2044, upper bound 5208. The table prints only w <= n/2, so the mirror cell A(26,8,15) is not printed separately; it equals this cell.

Label Ol in the reference list: "Antoine Olivier, emails 2026-10-10/19/22, with 2+10+3 new codes." (an email source, public only through the table entry itself).

Notes on the page naming this cell: "And [R] removed one item by proving A(26,8,11) ≥ 2030." (lost-codes section), and in the Comments: "The values A(26,8,11) ≥ 2037 and A(27,8,10) ≥ 1721 and A(28,8,10) ≥ 2067 were obtained by polishing the 2030 ... found by [R]." Both values are below 2044. A comment in the HTML source mentions BSSS values for other cells only.

## 2. arXiv sources

- arXiv:2608.13906 (Echols, submitted 14 Aug 2026): PDF fetched (HTTP 200). Table 1 row: `26   8   11   2037    2042    +5`, so Echols lists 2042. The paper's data availability points to github.com/williamechols/cwc-seeded-tabu-search; the repository tree (GitHub API, HTTP 200, not truncated, 140 entries) has exactly one file for this cell, `codes/26_8_11_2042.txt`. Value 2042.
- arXiv:2607.19550 (Lysenstøen): PDF fetched (HTTP 200). Title "New lower bounds for binary constant-weight codes: A(23,6,10) ≥ 2979 and A(24,6,10) ≥ 4214"; no A(26,8,11) value and no d = 8 cells found in the text. The repository it names (github.com/Chrislysen/solon) answered 404 to the GitHub tree API; the paper itself lists no value for this cell.
- arXiv API search (HTTP 200) for "constant weight codes" / "constant-weight code(s)", sorted by submission date. 2025-2026 papers on constant-weight lower bounds that I opened (PDFs, each HTTP 200): 2611.24958 (Iskandar, thirteen cyclic codes; its Table 1 has no d = 8 row), 2610.24025 (prescribed-automorphism search; d = 6 cells and A(29..32,8,8), no A(26,8,11)), 2611.03682 (kissing numbers, A(n,8,8) only), 2603.00174 (Rosin: row `26 8 11 1988 2030`, value 2030). Others in the listing (generalized Steiner systems, subfield metric, upper bounds such as 2611.00173, insertion-deletion codes) do not give lower bounds for this cell.
- Papers citing Echols (Semantic Scholar API, HTTP 200): 2611.24958, 2611.03682, 2610.24025, 2609.35051. The last (kissing-number constructions) was fetched (HTTP 200) and has no A(26,...) value.
- The recent sources in the table's reference list are mostly emails (Di, Du, Dz, Ha, Hu, Ol, ...); their values for this cell, if any, would appear in the table cell, which shows 2044.

Largest published value found: 2044 (table, Ol). Next: 2042 (Echols), 2037 (polished, table note), 2030 (Rosin).

## 3. V3R1T4S repository

- TROPHY_CASE.md on main (raw, HTTP 200, 100 lines) and known-knowns/bigger-codes/INDEX.csv on main (raw, HTTP 200, 31 lines): no line matching 26,8,11 / 26,8,15 in any of the usual spellings.
- GitHub search API (each HTTP 200, incomplete_results false): PRs with "26,8,11": 0; PRs with title "A(26,8": 0; PRs with "constant-weight": 58 results, all listed, none for A(26,8,11) or A(26,8,15); PRs with "constant" in the title: 81 results, a regex for `26,\s*8,\s*1[15]` matched none.

No existing or pending claim on this cell there.

## 4. Derived codes from hosted neighbouring codes

Downloaded once each from the table's links (each HTTP 200): a25.8.11.1722H (sha256 91777ed1fbe39ba6b307874724a6c4c189d0b24f9d9861b064e71daebd371148, same as RECORD.md), a25.8.10.1248H, a27.8.11.2503H, a27.8.12.3393H. The mirror-cell constructions (shortening (27,8,16) keeping 1s, or (27,8,15) keeping 0s) are complements of the two shortenings below, so they give the same numbers. My own script (written from the definition, standard library, run with `-I`; I did not read the claimant's checker) checked each file's weight and minimum distance and computed:

```
a25.8.11.1722H: size 1722, weight 11 ok, min distance 8; lengthen: append 0 to (25,8,11) -> 1722
a25.8.10.1248H: size 1248, weight 10 ok, min distance 8; lengthen: append 1 to (25,8,10) -> 1248
a27.8.11.2503H: size 2503, weight 11 ok, min distance 8; shorten: keep 0 at best coordinate of (27,8,11) -> 1491 (coordinate index 24)
a27.8.12.3393H: size 3393, weight 12 ok, min distance 8; shorten: keep 1 at best coordinate of (27,8,12) -> 1705 (coordinate index 19)
largest derived value for A(26,8,11): 1722
claimed object: 2049 distinct words, length 26, weight 11, min distance 8
```

A planted distance-2 word appended to the object made the same checker report minimum distance 2, so the distance check can fail.

Largest derived value: 1722, below 2049.

## Problems found

none

## Reasoning

M = 2049 is strictly greater than the live table's lower bound 2044 (margin 5), than Echols' 2042 (paper and code repository), than Rosin's 2030 and the table's polished 2037, and than every derived value from hosted neighbouring codes (largest 1722). Lysenstøen and the newer arXiv papers I found give no value for this cell, and V3R1T4S has no claim on it. M = 2049 does not exceed the upper bound 5208. The object really holds 2049 distinct weight-11 words of length 26 with minimum distance 8, so the size that is claimed as new is the size that is there.

pass: true
