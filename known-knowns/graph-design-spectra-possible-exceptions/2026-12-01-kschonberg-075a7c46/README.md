# Nonexistence of an n10/G178-design of order sixteen

## What

The supplied audited finite-state encoding and LRAT derivation prove that K_16 has no edge decomposition into twelve copies of the graph n10=G178 defined in claim.md.

This meets partial win p2 of graph-design-spectra-possible-exceptions. The reduction uses a published complete connected-cubic census, independently verified representative coverage, exhaustive core/branch coverage, and a complete positive-hint LRAT refutation.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this folder with standard-library Python 3.10 or later. Expected last line: `PASS`. Typical local checking time is under two minutes plus one public-data request. The checker fetches the small pinned House of Graphs census once, refuses a hash mismatch, independently verifies all cases and clauses, and checks every LRAT step. It never executes downloaded code. The authored core/tree objects are gzip-compressed; the checker unpacks them in a temporary local folder. No raw third-party dataset is bundled.

## Compared to

The exact n10=G178 order-16 cell is a possible exception in Forbes and Griggs. The independent fresh primary comparison was https://arxiv.org/search/math?searchtype=author&query=Forbes,+A+D at 2026-12-01T23:23:01.1187949Z (HTTP 200, SHA256 aa0f84ce2af55681940dc69c26a7c12debc9c52ff9f0133232098408a4d53ef4). See the-record-we-beat/ and panel/novelty.md for the current author, literature, code and repository checks.

## Not claimed

No assertion about n3, n6, other host orders, constructions, or complete spectra. No new cubic census or LRAT method is claimed. Acceptance by upstream maintainers has not occurred.

## Credits

Public contribution: KSchonberg. Graph definition and spectrum: A. D. Forbes and T. S. Griggs, https://arxiv.org/abs/2004.08963 . Cubic census: Brendan McKay, Gordon Royle, Gunnar Brinkmann and Jan Goedgebeur; https://houseofgraphs.org/Cubic and https://dmtcs.episciences.org/en/articles/551 . LRAT: Cruz-Filipe, Heule, Hunt, Kaufmann and Schneider-Kamp, https://arxiv.org/abs/1612.02353 . The reproduction and criterion checkers were written in separate fresh contexts before inspecting author code. Code is contributed under AGPL-3.0-or-later; original proof data under CC BY 4.0, following the repository licenses. External census rights remain with its source.
