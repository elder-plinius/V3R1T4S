# [[205,1]] qubit codes: upper bound on the distance lowered from 69 to 67

## What

For the qubit cell n=205, k=1 (within 101 <= n <= 256), exact Farkas certificates for the shadow-extended quantum weight-enumerator LP at d=69 and d=68, verified by two exact checkers, prove no [[205,1,d]] stabilizer code exists for d >= 68, giving an upper bound of at most 67 that is below the saved live table bound 69, below the live propagation closure 69, and below the accepted-plus-Hexagon propagation closure 68, with no saved public comparator at or below 67.

The proof is exact integer Farkas certificates for the quantum weight-enumerator linear program
with Rains' shadow constraints: at d = 69 (the literal live table upper bound) and at the strongest
infeasible d = 68, which gives the upper bound 67. Propagation closure at [[205,1]] is
69 on the live table and 68 including the 68 accepted
known-knowns values and all 1355 Hexagon updates, so the claimed bound is not implied. No earlier
package, open PR, TROPHY_CASE row, or public comparator gives a bound at or below 67 for this cell.

## Check it yourself

From this folder: `sh verify-it-yourself/run_checks.sh` (Python 3.8 or newer, standard library
only). It ends with `PASS` after a few seconds. Sample output is in
`verify-it-yourself/RECEIPTS.md`.

## Compared to

M. Grassl, codetables.de, qubit table, cell [[205,1]]: lower bound 40, upper bound 69,
https://codetables.de/QECC.php?q=4&n=205&k=1, fetched 2026-12-23T15:52:29Z, HTTP 200, sha256
9b02f60e294374b21e13947a95d0a13ed6486e53ed589f3dfb00ac704eb5621b; complete table fetched 2026-12-23T15:17:43Z, sha256
26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6. Hexagon updates list
68. Details in
`the-record-we-beat/record.md`. New upper bound 67 is strictly below 69 by 2; live
lower bound remains 40.

## Not claimed

- No new code: the lower bound stays 40.
- Not the exact optimum: 67 is the LP bound; feasibility at d = 67 does not prove a code exists.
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
