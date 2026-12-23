# [[194,1]] qubit codes: upper bound on the distance lowered from 65 to 63

## What

For the saved live cell [[194,1]] (full table and 2026-12-23T15:52:28Z cell page both give lower 38, upper 65), exact shadow-LP Farkas certificates at d=65 and d=64, verified by two independent exact checkers and a fresh exact-arithmetic recomputation, rule out all [[194,1,d]] stabilizer codes with d>=64 and yield upper bound 63, which is 2 below 65 and is not implied by R1/R2/R3 closure 65 even after the 68 accepted overrides and all 1,355 Hexagon updates (no direct target row), with no saved comparator and no claim-documented prior package, PR, or TROPHY record providing an equal-or-better bound.

The proof is exact integer Farkas certificates for the quantum weight-enumerator linear program
with Rains' shadow constraints: at d = 65 (the literal live table upper bound) and at the strongest
infeasible d = 64, which gives the upper bound 63. Propagation closure at [[194,1]] is
65 on the live table and 65 including the 68 accepted
known-knowns values and all 1355 Hexagon updates, so the claimed bound is not implied. No earlier
package, open PR, TROPHY_CASE row, or public comparator gives a bound at or below 63 for this cell.

## Check it yourself

From this folder: `sh verify-it-yourself/run_checks.sh` (Python 3.8 or newer, standard library
only). It ends with `PASS` after a few seconds. Sample output is in
`verify-it-yourself/RECEIPTS.md`.

## Compared to

M. Grassl, codetables.de, qubit table, cell [[194,1]]: lower bound 38, upper bound 65,
https://codetables.de/QECC.php?q=4&n=194&k=1, fetched 2026-12-23T15:52:28Z, HTTP 200, sha256
067193e6232a8c8b0f34f3dfc98eee9bbe2668abfce49e180e5b26c68b8a098f; complete table fetched 2026-12-23T15:17:43Z, sha256
26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6. Hexagon updates list
no entry for this cell. Details in
`the-record-we-beat/record.md`. New upper bound 63 is strictly below 65 by 2; live
lower bound remains 38.

## Not claimed

- No new code: the lower bound stays 38.
- Not the exact optimum: 63 is the LP bound; feasibility at d = 63 does not prove a code exists.
- Only this one cell; other descended cells are separate packages, not bundled here.
- The certificates rely on the published quaternary MacWilliams identity and Rains' shadow
  enumerator nonnegativity.

## Credits

- Markus Grassl, codetables.de, the qubit table and its notes (https://codetables.de/).
- E. M. Rains, "Quantum shadow enumerators", IEEE Trans. Inf. Theory 45 (1999),
  arXiv quant-ph/9611001 (https://arxiv.org/abs/quant-ph/9611001).
- A. R. Calderbank, E. M. Rains, P. W. Shor, N. J. A. Sloane, "Quantum error correction via codes
  over GF(4)", arXiv quant-ph/9608006 (https://arxiv.org/abs/quant-ph/9608006).
- A. Ashikhmin and S. Litsyn, quantum-code upper bounds.
- FLINT / python-flint multiprecision arithmetic used by the search code.
- The accepted V3R1T4S package by verexxi for [[154,1]], whose public solver and checker approach
  we reused.
- The Hexagon preprint "Formal Lean 4 Upper Bounds for Binary Quantum Stabilizer Codes up to 256
  Qubits via High-Precision Rains Shadow Certificates" (2026-12-21,
  https://hexagonmath.org/2612.05431v1) and its repository deliverable
  https://github.com/RoaminS/qec-grassl-bounds-lean4, checked as a public comparator.
