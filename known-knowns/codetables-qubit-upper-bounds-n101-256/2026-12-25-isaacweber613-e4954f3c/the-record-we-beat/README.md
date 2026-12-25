# The record we beat (metadata and extracted values; no third-party page or dataset copied)

| Source | URL | UTC fetch time | HTTP | sha256 of whole page | Extracted cell |
|---|---|---|---|---|---|
| QECC qubit table, n 1..256 | https://www.codetables.de/QECC/Tables_color.php?q=4&n0=1&n1=256&k0=0&k1=256 | 2026-12-23T15:16:43Z | 200 | 26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6 | [[102,4]]: lower 20, upper 35 |
| QECC cell page | https://codetables.de/QECC.php?q=4&n=102&k=4 | 2026-12-23T15:26:34Z | 200 | 501c088103a7f820b7fa9b31088fc5c092eca72c04dacaae4f15e9d636873162 | "Bounds on [[102,4]] lower bound: 20 upper bound: 35" |

Client: curl with User-Agent `V3R1T4S research bot (one honest GET)`, one request per page, no retries.
The full-table sha256 is byte-identical to the snapshot fetched by the accepted 2026-10-19 claim
for this target. The cell page footer states the table was last changed 10.06.2024 and notes:
"For n>100 , the upper bounds on qubit codes are weak (and not necessarily monotone in k)."

Propagation comparison (live-only closure, computed by `propagate.py` on the live table):
- live [[102,4]] = [20, 35]
- (100,5) live upper 32 -> R3: (101,4) <= 33 (live 34)
- R3: (102,3) <= 34 (live 35)
- R1: (102,4) <= 34
- full iterative closure at (102,4) = 34.
- Closure after including the 68 known-knowns claimed upper values = 34.

Our certificate at d=34 gives upper bound 33: strictly below the live table 35 and the closure 34.
The cell (102,4) is not among the 68 known-knowns claimed cells and not in the 597 open pull
requests snapshot searched on 2026-12-23.
