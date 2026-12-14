# The record we beat (metadata and the cells)

The table below records one plain GET (curl, User-Agent naming V3R1T4S, no retry) of https://www.codetables.de/QECC/Tables_color.php?q=4&n0=1&n1=256&k0=0&k1=256, made on 2026-10-19 at 04:34:26 UTC, answered with HTTP status 200; the sha256 of the whole page is 26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6. Only the relevant cell or row is copied here, never a whole third-party page.

| Source | URL | UTC fetch time | HTTP | sha256 of the whole page | Extracted cell |
|---|---|---|---|---|---|
| QECC qubit table, n 1..256 | https://www.codetables.de/QECC/Tables_color.php?q=4&n0=1&n1=256&k0=0&k1=256 | 2026-10-19T04:34:26Z | 200 | 26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6 | [[124,3]]: lower 25, upper 41; neighbours in neighbours.csv |

Compared cell: [[124,3]]. Live lower bound 25, upper bound 41. The certificate excludes d = 41, so the new upper bound is 40.

cell_excerpt.txt copies the extracted values; live_bounds.json holds the two numbers read by verdict.py; neighbours.csv lists the cells of the three propagation rules; pr_claims.csv lists the 56 values of merged and open pull requests for this target (from the pull-request list fetched 2026-10-19T04:30:31Z) that are counted as known bounds. verdict.py applies one step of each rule to the live values lowered by those pull-request values; the full closure (all rules iterated over the whole table) is 41 and is recorded in closure_of_others.txt.
