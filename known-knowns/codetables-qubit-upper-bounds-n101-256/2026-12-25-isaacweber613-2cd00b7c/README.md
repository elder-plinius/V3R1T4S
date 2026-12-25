# [[188,1]] qubit codes: upper bound on the distance lowered from 63 to 61

## What

Exact integer Farkas certificates show that the shadow-enumerator quaternary quantum weight-enumerator LP for [[188,1]] is infeasible at d = 63 and d = 62, so no [[188,1,d]] qubit stabilizer code exists for d >= 62; the live codetables.de upper bound of 63 is therefore lowered to at most 61, and the standard propagation closure at (188,1) is 63, so the improvement is not propagation-implied.

The proof is two exact integer Farkas certificates for the standard quantum weight-enumerator linear
program with Rains' shadow constraints, at d = 63 (the literal live table upper bound) and d = 62
(which excludes every code of distance at least 62 and hence gives upper bound 61). The propagation
closure of the live table, and of the live table plus the 68 accepted known-knowns values, at
[[188,1]] is 63, so the new bound is not propagation-implied. Neither the 68 accepted packages nor
the 597 open pull requests nor the December 2026 1,355-cell Hexagon Rains-shadow update contains a
bound for [[188,1]] at k = 1.

## Check it yourself

From this folder: `sh verify-it-yourself/run_checks.sh` (Python 3.8 or newer, standard library
only). It ends with `PASS` after about two seconds. Sample output is in
`verify-it-yourself/RECEIPTS.md`.

## Compared to

M. Grassl, codetables.de, qubit table, cell [[188,1]]: lower bound 37, upper bound 63,
https://codetables.de/QECC.php?q=4&n=188&k=1. The cell page was fetched 2026-12-23T15:26:57Z,
HTTP 200, sha256 80d1fb6e32035c92d551e2f9d3d3bb7c7cd698a687e64a9c9e8c2bbc5bfb40af; the complete
qubit table was fetched 2026-12-23T15:17:43Z, HTTP 200, sha256
26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6. Details in
`the-record-we-beat/record.md`. The new upper bound 61 is strictly below 63 by 2; the live lower
bound remains 37.

## Not claimed

- No new code: the lower bound stays 37.
- Not the exact optimum: 61 is the bound this linear program proves, not a proof that a distance-61
  code exists (indeed the LP is feasible at d = 61).
- Only this one cell; the other cells certified by the structured scan are separate leads in the
  run dossier, not bundled here.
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
- The accepted V3R1T4S package by verexxi for [[154,1]] (https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns/codetables-qubit-upper-bounds-n101-256/2026-10-16-verexxi-0eb29120),
  whose public solver and checker approach we reused.
- The Hexagon preprint "Formal Lean 4 Upper Bounds for Binary Quantum Stabilizer Codes up to 256
  Qubits via High-Precision Rains Shadow Certificates" (2026-12-21,
  https://hexagonmath.org/2612.05431v1) and its repository, checked for novelty; it has no k=1 row
  for n=188 and its bounds do not imply 61 at [[188,1]].
