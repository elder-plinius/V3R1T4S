# The record we beat (metadata only)

One honest GET of the live cell, made by a reviewing agent. Only the cell excerpt is saved here, not the page.

| Source | URL | UTC fetch time | HTTP | sha256 of the whole page | Extracted cell |
|---|---|---|---|---|---|
| codetables.de QECC cell | https://codetables.de/QECC.php?q=4&n=37&k=26 | 2026-10-19T06:10:53Z | 200 | 10faaccd7d1a1fa20826fc62759f4b5a28fc5c18709700e68028de90fe507653 | [[37,26]] (qubit table, form parameter q=4): lower bound 3, upper bound 4; page says last modified: 2006-04-07 |

Excerpt saved as `cell_37_26_excerpt.txt`. The qubit page is addressed with the form parameter q=4 (additive codes over GF(4)), as in the URL above; q=2 does not give the qubit table.

Compared cell: qubit stabilizer code [[37,26]]. Live lower bound 3, live upper bound 4. This object: d = 4, equal to the upper bound.

No full-table closure program is shipped or relied on here. The neighbouring cells that were checked by hand are listed in panel/novelty.md and panel/criterion.md. The check shipped in this package, verify-it-yourself/run_checks.sh, tests the code itself (commuting generators, rank 11, no Pauli of weight 1 to 3 commuting with all of them, a weight-4 logical outside the stabilizer) and compares the result with the saved cell excerpt (lower bound below 4, and 4 at most the upper bound).

Second fetch (the novelty skeptic, same URL): 2026-10-19T06:43:15Z, HTTP 200, page sha256 10faaccd7d1a1fa20826fc62759f4b5a28fc5c18709700e68028de90fe507653. Unchanged: lower bound 3, upper bound 4.
