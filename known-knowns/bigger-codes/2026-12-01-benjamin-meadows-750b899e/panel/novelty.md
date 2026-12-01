# NOVELTY verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:39:05Z

## Claim under review

A(26,6,11) >= 12504, object file object/A-26-6-11-12504words.txt. My own check of the file (my own script, written from the definition; I did not open verify-it-yourself/ at any point):

```
750b899ef2132a708d94adc220dc16cbeebb6fa9733f60a23a198548dee7954d  object/A-26-6-11-12504words.txt
M 12504 distinct 12504 mindist 6
```

Every word is 26 characters over {0,1} with weight 11 (asserted). So M = 12504.

## 1. Live Brouwer table

One curl request, started 2026-12-01T03:35:44Z (from `date -u`):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Tue, 01 Dec 2026 03:35:45 GMT |
| Last-Modified | Mon, 30 Nov 2026 16:59:23 GMT |
| ETag | "1feb5-6618154ef9d4e" |
| Content-Length | 130741 |
| sha256 of body | eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef |

This is byte-identical (same sha256, same Last-Modified) to the page recorded in the-record-we-beat/RECORD.md.

Cell, section "Bounds on A(n,6,w)", row 26, column w = 11:

```
<td><a href="cwc/d6/a26.6.11.12335H">12335</a><sup>Mea</sup>-42017<sup>Mo</sup></td>
```

Lower bound 12335 (label Mea: "Benjamin Meadows, ... (emails, 2026-11-26,27,28)"), upper bound 42017 (label Mo: Mounits, Etzion & Litsyn 2007, whose note names "A(26,6,11) ≤ 42017"). The d=6 table runs w = 4..14 only, so the mirror cell A(26,6,15) is not printed separately; it equals this cell by complementation. Other notes on the page naming this cell: the "polishing a nice group code" note gives A(26,6,11) ≥ 11660 (label g). The hosted cell code a26.6.11.12335H downloaded once has 12335 distinct words of weight 11 (counted by my script).

12504 > 12335 (margin 169) and 12504 <= 42017.

## 2. arXiv papers

- arXiv:2608.13906 (Echols), HTML full text: Table 1 has d = 6 rows only for w = 5, 6, 8 (n = 20..59). No row for (26,6,11) or (26,6,15). The data repository is cited only for the codes in that table.
- arXiv:2607.19550 (Lysenstoen): abstract and full text cover A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) only; no n = 26 value found in the full text.
- arXiv search "constant weight codes" and "constant-weight code", sorted newest first (92 results each). 2026 papers on binary constant-weight lower bounds checked:
  - arXiv:2611.24958 (Thirteen improved codes, 2026-11-10): table lists d=4 cells and A(29,6,5) only; no (26,6,11).
  - arXiv:2610.24025 (prescribed-automorphism search, 2026-10-16): values for n = 27, 28, 29 and A(24,6,12); none for n = 26.
  - arXiv:2611.03682 (kissing numbers, weight 8, d 8): not this cell.
  - arXiv:2611.00173 (Chang): an upper bound for A(19,6,8) only.
  - arXiv:2603.00174 (Rosin): 24 improved cells, none is (26,6,11) or (26,6,15).
  - The rest of the 2025-2026 hits are upper-bound, nonbinary, asymptotic or unrelated papers.
- Papers citing Echols (Semantic Scholar API, HTTP 200): 2611.24958, 2611.03682, 2610.24025, 2609.35051 (kissing-number constructions). None lists a value for this cell.

## 3. V3R1T4S repository

- TROPHY_CASE.md (main, HTTP 200), row 12: "A(26,6,11) ≥ 12222". known-knowns/bigger-codes/INDEX.csv (HTTP 200), row "A(26,6,11)", M = 12222. Both are below 12504.
- GitHub REST search API: HTTP 403 (rate limit). Per the review rules I did not retry that URL. Instead I used the public pulls search page (HTTP 200, query "is:pr 26,6,11"), which gives totalCount 1: PR #1276. An authenticated read-only GitHub search for "26,6,11" OR "26,6,15" OR "26-6-11" returned 6 PRs. Only #1276 names this cell: "[claim] constant-weight-codes: A(26,6,11) >= 12335 (table 12225)", open, created 2026-11-28. Its value of 12335 is the table's current lower bound and is below 12504. No open or closed PR names A(26,6,15).

## 4. Derived codes from neighbouring hosted files

I downloaded each file once and processed it with my own script (derive.py in my scratch folder):

| hosted code (cell) | sha256 (prefix) | operation | size for (26,6,11) |
|---|---|---|---|
| a25.6.11.8733H (25,6,11), Cha | 4aff8c8e | append 0 column | 8733 |
| i25.10a (25,6,10), BHLÖ, orbit file | 4d94063c | append 1 column | 6600 (orbit expanded to 6600 words, min distance 6 checked) |
| a27.6.11.19344H (27,6,11), Ol | 38c256e1 | shorten, keep 0 at best coordinate | 11466 (per-coordinate range 11440-11466) |
| a27.6.12.24804H (27,6,12), Dz | 81b76493 | shorten, keep 1 at best coordinate | 11024 (all coordinates) |

I ran the complement versions too: (27,6,16) keeping 1 and (27,6,15) keeping 0 give the mirror cell (26,6,15), with the same maxima, 11466 and 11024. The largest derived value is 11466, which is below 12504.

## Problems found

None that affect novelty. One limitation: the GitHub REST search API returned 403 (rate limit), and I did not retry it. The same search went through the public pulls page and an authenticated read-only search, and both agree.

## Reasoning

M = 12504 is strictly greater than the live table's lower bound 12335 (same page version as the claimant's snapshot). It is also greater than every other value I found for this cell or its mirror:
- 11660 (table note)
- 12222 (V3R1T4S trophy case and index)
- 12335 (open PR #1276, the same as the table)
- the derived bound 11466

No arXiv paper from 2025 or 2026 that I checked lists the cell. M does not exceed the upper bound 42017.

pass: true
