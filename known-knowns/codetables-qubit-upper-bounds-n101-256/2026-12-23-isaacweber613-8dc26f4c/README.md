# [[189,1]] qubit codes: upper bound on the distance lowered from 63 to 61

## What

For n=189 (in 101..256) and k=1, two independently re-checked exact Farkas certificates (object/cert_189_1_63_sh.json and object/cert_189_1_62_sh.json) refute the shadow-enumerator quantum weight-enumerator LP at the live upper bound d=63 and at d=62, proving no [[189,1,d]] stabilizer code exists for d>=62 and lowering the live cell-page upper bound 63 to at most 61, while live, accepted-override, and Hexagon-row propagation closures at (189,1) all remain 63 and CLAIM.md reports no prior public claim on this cell.

The proof is exact integer Farkas certificates for the quantum weight-enumerator linear program
with Rains' shadow constraints: at d = 63 (the literal live table upper bound) and at the strongest
infeasible d = 62, which gives the upper bound 61. Propagation closure at [[189,1]] is
63 on the live table and 63 including the 68 accepted
known-knowns values and all 1355 Hexagon updates, so the claimed bound is not implied. No earlier
package, open PR, TROPHY_CASE row, or public comparator gives a bound at or below 61 for this cell.

## Check it yourself

From this folder: `sh verify-it-yourself/run_checks.sh` (Python 3.8 or newer, standard library
only). It ends with `PASS` after a few seconds. Sample output is in
`verify-it-yourself/RECEIPTS.md`.

## Compared to

M. Grassl, codetables.de, qubit table, cell [[189,1]]: lower bound 37, upper bound 63,
https://codetables.de/QECC.php?q=4&n=189&k=1, fetched 2026-12-23T15:52:28Z, HTTP 200, sha256
e71e5b3b29df202e1a0243231cc8c18b22580ce4494ceb898dcc38dfe1367283; complete table fetched 2026-12-23T15:17:43Z, sha256
26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6. Hexagon updates list
no entry for this cell. Details in
`the-record-we-beat/record.md`. New upper bound 61 is strictly below 63 by 2; live
lower bound remains 37.

## Not claimed

- No new code: the lower bound stays 37.
- Not the exact optimum: 61 is the LP bound; feasibility at d = 61 does not prove a code exists.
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
