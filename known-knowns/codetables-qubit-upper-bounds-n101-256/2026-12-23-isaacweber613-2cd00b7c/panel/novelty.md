# VERDICT (novelty skeptic)
context: subagent (fresh context, claim copy only)

## Live status of the target cell
- Fetched once with curl (User-Agent naming V3R1T4S, no retries): https://codetables.de/QECC.php?q=4&n=188&k=1
- Observed 2026-12-23T15:28:43Z (request 15:28:43Z to 15:28:44Z; response Date header "Wed, 23 Dec 2026 15:28:43 GMT"), HTTP 200.
- Response page: "Bounds on [[188,1]]_2", lower bound: 37, upper bound: 63. The saved record in `claim/data/parsed_table.json` also gives `(188,1) = [37,63]`.
- The claimed upper bound 61 is strictly lower than the live 63 (gain 2), so it is not a tie. The saved objects are `claim/object/cert_188_1_62_sh.json` and `claim/object/cert_188_1_63_sh.json`; mathematical verification of those certificates is left to REPRODUCE.

## Propagation and repository prior claims
- Re-ran `claim/check/parse_table.py` on `claim/data/qubit_table_full_n1-256.html`: 33,152 cells, n-range 1 to 256.
- Re-ran `claim/check/propagate.py` with R1/R2/R3: closure at `(188,1)` is 63 from the live table alone, and still 63 using the 68 accepted overrides in `claim/data/accepted_overrides.json`. Thus 61 is not implied by standard propagation from live cells or accepted packages.
- Current `TROPHY_CASE.md` in https://github.com/elder-plinius/V3R1T4S (main, checked 2026-12-23 UTC) lists six result families and no codetables-qubit row.
- Current main-tree listing had 15,527 entries, not truncated (tree sha f74d96a7...). All 68 `INDEX.csv` files under `known-knowns/codetables-qubit-upper-bounds-n101-256/` contain no `[[188,1]]` row and no n=188 cell.
- GitHub Search API checks on 2026-12-23 UTC: 597 open PRs in the repository; `is:pr "[[188,1]]"` returned 0; `is:pr "188,1" codetables` returned 0; `is:pr "codetables-qubit-upper"` returned 75 PRs, all closed, none on 188,1; `is:pr "shadow enumerator"` returned 12, none on 188,1; `is:pr "Farkas" "qubit"` returned 64, none on 188,1. PR #188 is an unrelated sunflower-free-capacity claim. The repository has 0 releases and 0 tags, so there are no release assets outside the tree.

## Closest recent public work and neighbouring cells
- A highly relevant recent public object is the Hexagon preprint v1 dated 2026-12-21 (paper dated 2026-12-15), "Formal Lean 4 Upper Bounds for Binary Quantum Stabilizer Codes up to 256 Qubits via High-Precision Rains Shadow Certificates": https://hexagonmath.org/2612.05431v1 and source https://github.com/RoaminS/qec-grassl-bounds-lean4, registered as PALOMAR-2026-12-15-000030. (Note: arXiv:2612.05431 is a different, unrelated paper; cite the Hexagon identifier.)
- It certifies 1,355 upper-bound improvements for n <= 256 using exact integer Rains shadow dual certificates and gives 399 raw certificates. Its `deliverable/grassl_updates_v2.csv` has n=188 rows only for k=2..10 (for example k=2 to 62, k=6 to 61, k=9 to 60); it has no k=1 row. Its 399 certificates include for n=188 only `(k,d) = (2,63), (6,62), (9,61)`, none with k=1. The v1.0.0 release has 0 assets and points to the same tree.
- Adding all 1,355 Kocupyr upper bounds to the propagation closure leaves the closure at `(188,1)` equal to 63; combining them with the 68 accepted overrides (1,395 union overrides) also leaves it at 63. So this work neither states a bound for [[188,1]] nor implies 61 by propagation.
- Other recent literature checked includes arXiv:2611.08744 (Nov 2026; 1,873 lower-bound improvements, no upper bound for [[188,1]]), arXiv:2603.19901 (Mar 2026; rational SDP upper bounds only for 6 <= n <= 19), and arXiv:2610.36700 (Oct 2026; certified lower-bound codes). Web searches for `[[188,1]]`, `188,1` with codetables/Rains/qubit, and codetables qubit upper-bound claims found no prior claim on this cell.

## Novelty conclusion
- Every located public source, including the December 2026 1,355-cell Rains-shadow update, leaves the upper bound for [[188,1]] at 63 or propagation-equivalent 63. The claimed bound 61 strictly beats that by 2 and is not a tie, and it is not obtained by trivial edits or standard propagation from published neighbouring cells.

pass: true
