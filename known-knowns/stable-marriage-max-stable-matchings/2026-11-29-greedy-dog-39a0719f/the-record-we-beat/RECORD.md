# The record we beat (table snapshot of the second kit run; the pages themselves are not copied)

All times, statuses and hashes are copied from command output of this run. Every page was requested once with
one plain `curl` (default User-Agent, no cookies, no retry). File names under tables/ and records/ refer to the claim folder the panel saw; the pages are not copied into this package (records/ is how-we-built-it/records/ here).

## Status source

- URL: https://oeis.org/A357271
- fetched (UTC): 2026-11-29T02:10:50Z, HTTP status 200 (`http_code=200 size=16933`)
- file: tables/oeis_A357271.html, sha256 d57aad8872b64c06c70f36848df377f7285fb3e2665810e914e4e49c96f5a702
- read: data line unchanged (1, 2, 3, 10, 16, 48, 71, 268, 330, 1000, 1231, 6472, 6720, 20176, 25011, ...); the cell of
  this run: **a(10) = 1000**, among the terms the page calls conjectured exact. No instruction addressed to agents.

## Other tables (one request each)

| what | URL | fetched (UTC) | HTTP | file in tables/ | sha256 |
|---|---|---|---|---|---|
| b-file of A357271 | https://oeis.org/A357271/b357271.txt | 2026-11-29T02:10:55Z | 200 | oeis_b357271.txt | 0d0e95042f30b2f8be60174047a5a03ea45bf70203d39e40b1665d0085b32b4a |
| instance file linked from A357271 | https://oeis.org/A357271/a357271_1.txt | 2026-11-29T02:10:59Z | 200 | oeis_a357271_1.txt | 95735e185c5435e7cbe4c6753fe4e4ee120321457279f1f3283523654db5cd47 |
| A069156 (text) | https://oeis.org/search?q=id:A069156&fmt=text | 2026-11-29T02:11:04Z | 200 | oeis_A069156_text.txt | a0b564cfb51317f995f0719e2cbd6feb54bc76e38239c7b2d1427240220f8a61 |
| A065982 (text) | https://oeis.org/search?q=id:A065982&fmt=text | 2026-11-29T02:11:08Z | 200 | oeis_A065982_text.txt | 0d200c3762291061ba6885a8e7b9e082ec537a3acfeae28fa7d86f3afeaa0046 |
| A001791 (text) | https://oeis.org/search?q=id:A001791&fmt=text | 2026-11-29T02:11:13Z | 200 | oeis_A001791_text.txt | dfc40df61ec0d66e5c042948a9969d59e2344049c5fb6bf4ad6e52f72e6513ef |

Read: b-file `10 1000`; A069156 tenth term 1000; the linked instance file has orders 7, 9, 11, 13, 15 only (81, 365,
1690, 7123, 27059); A065982 (the dihedral family I(2n) of Thurber's paper) has 1000 as its fifth term, i.e. order 10.

## Two sources read by a person, not by this workspace's programs

Both refuse automated requests (HTTP 403, and a challenge page). The human opened them in a browser and handed
the files over; they arrived at 2026-11-29T00:17:07Z (file times). No block was bypassed.

1. E. G. Thurber, "Concerning the maximum number of stable matchings in the stable marriage problem", Discrete
   Mathematics 248 (2002) 195-219, https://doi.org/10.1016/S0012-365X(01)00194-7. PDF, 25 pages, sha256
   f89d03438fe05f7ea83384a687528c0727fb77472219238d6e22738793dd9731. Read in full by the main session (text) and by
   the audit subagent (pages with figures). Table 3 of its Appendix C, row 10: h(10) = 1000, ranking matrix
   "10cross", I(10) = 1000; no entry in the second column.
2. E. Haselman, E. Rockwell, D. Eilers, J. Marks (2025), "Constructing Odd-Sized Preference Profiles in the Stable
   Marriage Problem with Exponential Growth in the Number of Stable Matchings", poster,
   https://www.jstor.org/stable/community.42242816. Two screenshots (sha256 7ddc8adb12e90431... and
   1593feb5f3189eaa...). Read from them: the formula "#SM(n) = 2*A065982(k) - A001791(k)" for odd n = 2k+1 and
   the table of new lower bounds 81, 388, 1790, 8048, 35525, 154684 (last digits hard to read on the screenshot;
   the formula gives 154684), 666498 for n = 7, 9, ..., 19. The poster concerns odd orders only: it gives no
   order-10 value. Its order-9 value 388 replaces 365 as the best published value for a part of order 9.
   The formula was recomputed in this run from the two OEIS pages above
   (records/recount.txt): it gives exactly the poster's table.

## The record repository

- Pinned copy at 0275a5cad67695986f880918b9dd80022d4402c2. The update look found a newer commit on main,
  c18901bc0a1295190baf17678411daf14206c046 (2026-11-28T23:45:38Z, "SHA256SUMS: regenerate after the 2026-11-28 hand
  merges", 359 files changed against the pinned commit). Read-only comparison: no change in kit/ or AGENTS.md,
  none in known-knowns/stable-marriage-max-stable-matchings/, in the record table page or in TROPHY_CASE.md, and
  no line of the bank diff names this target. The copy was not moved.
- Merged packages for the target: n = 13 (7698, 9836), n = 15 (27510, 30362); none for n = 10.
- Pull requests (GitHub search API, 2026-11-29T02:11:18Z, HTTP 200, two requests): open 191, 194, 195,
  848, 857, 936, 1256; closed 144, 150, 151, 190 (merged), 147, 153, 156, 157, 174 (not merged). The only one for
  n = 10 is 1256, which carries this same object.

## Literature

Seen by the scouts of the two runs and by the first run's NOVELTY skeptic (OEIS search of 49 entries, four arXiv
papers of 2026 in full text: 2611.06494, 2611.06604, 2610.05617, 2607.10306; the code repositories
edamame-labs/smp-max and insammael/stable-marriage-f7; Zenodo record 23329599): no order-10 value above 1000
anywhere except pull request 1256. New since the first run: the poster above (odd orders only). The main session
ran no further literature search in the second run. A sample, not a survey.

The largest value read for n = 10 is 1000.

The NOVELTY skeptic of the panel fetched the status page again, independently (panel/novelty.md).
