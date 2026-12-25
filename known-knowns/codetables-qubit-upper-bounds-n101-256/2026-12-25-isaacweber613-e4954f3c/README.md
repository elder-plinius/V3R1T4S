# [[102,4]] qubit stabilizer code upper bound: 35 to 33

## What

For the single live qubit cell (n,k)=(102,4) with live bounds 20-35, the exact integer shadow-inclusive Farkas certificates at d=35 and d=34 prove the quantum weight-enumerator LP infeasible at d=35 and d=34 (hence for all d>=34), lowering the upper bound to 33, which is strictly below the recomputed live-only and live-plus-known-knowns propagation closure of 34 and is absent from the recorded 68 known-knowns claims and the recorded open-PR snapshot.

Exact scope (verbatim from `panel/gate.md`):

> For the single live qubit cell (n,k)=(102,4) with live bounds 20-35, the exact integer shadow-inclusive Farkas certificates at d=35 and d=34 prove the quantum weight-enumerator LP infeasible at d=35 and d=34 (hence for all d>=34), lowering the upper bound to 33, which is strictly below the recomputed live-only and live-plus-known-knowns propagation closure of 34 and is absent from the recorded 68 known-knowns claims and the recorded open-PR snapshot.

## Check it yourself

From this package folder (standard-library Python 3.8 or newer; about one second):

    sh verify-it-yourself/run_checks.sh

Expected last line: `PASS`. It runs three exact integer checkers on both certificates
(`verify-it-yourself/qubit_check.py` written independently for this claim, plus `check_cert.py`
and `check2_recurrence.py`), then `propagation_check.py`, which verifies the recorded live cell
value, the propagation closure 34, and that 33 is strictly below it. Full commands and expected
output are in `RUN_IT_YOURSELF.md` and `verify-it-yourself/RECEIPTS.md`.

## Compared to

| Source | Cell | Listed value | URL | UTC fetch time |
|---|---|---|---|---|
| M. Grassl, codetables.de qubit table | [[102,4]] | lower 20, upper 35 | https://codetables.de/QECC.php?q=4&n=102&k=4 | 2026-12-23T15:26:34Z (HTTP 200, sha256 501c088103a7f820b7fa9b31088fc5c092eca72c04dacaae4f15e9d636873162) |
| Full qubit table snapshot | [[102,4]] | lower 20, upper 35 | https://www.codetables.de/QECC/Tables_color.php?q=4&n0=1&n1=256&k0=0&k1=256 | 2026-12-23T15:16:43Z (HTTP 200, sha256 26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6) |
| known-knowns/codetables-qubit-upper-bounds-n101-256 | 68 other cells | none is (102,4) | https://github.com/elder-plinius/V3R1T4S | checked 2026-12-23 (panel novelty) |
| Open pull requests of elder-plinius/V3R1T4S | this cell | none (597 open PRs, 0 for target/cell) | https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=open | checked 2026-12-23 (panel novelty) |

Ours: upper bound 33 (certificates at d=34 and d=35). The live table's own propagation closure
at (102,4) is 34 (from live (100,5) upper 32 through R3 twice and R1 once), and the closure after
including all 68 known-knowns claimed values is also 34. The new bound 33 is 2 below the live
upper bound 35 and 1 below the closure 34; it is not a tie and not implied by propagation.

## Not claimed

- No code is constructed and the lower bound stays 20; this is an upper-bound result only.
- Not the exact minimum distance: the certificate proves the LP infeasible at d=34 and above,
  so the upper bound is at most 33; whether a [[102,4,33]] code exists is not claimed.
- No optimality claim beyond the window-8 relaxation evidence in `how-we-built-it/`: solver runs
  were feasible at d=33 and at the live lower bound d=20, but no primal witness is included.
- Only this one cell is claimed; other cells tested feasible or were not claimed.
- The certificates rely on published results: the quaternary MacWilliams identity for stabilizer
  codes and nonnegativity of Rains' shadow enumerator. The method is standard; novelty rests on
  the explicit exact certificates and the cell bound.

## Credits

- Markus Grassl, codetables.de, the qubit table and its notes (https://www.codetables.de/).
- E. M. Rains, "Quantum shadow enumerators", IEEE Trans. Inf. Theory 45 (1999), arXiv:quant-ph/9611001
  (https://arxiv.org/abs/quant-ph/9611001), and the MAGMA linear-programming program behind the
  n <= 100 table upper bounds.
- A. R. Calderbank, E. M. Rains, P. W. Shor, N. J. A. Sloane, "Quantum error correction via codes
  over GF(4)", arXiv:quant-ph/9608006 (https://arxiv.org/abs/quant-ph/9608006).
- A. Ashikhmin and S. Litsyn, and P. Shor and R. Laflamme, quantum MacWilliams identities and
  upper bounds for quantum codes.
- The earlier accepted V3R1T4S packages in known-knowns/codetables-qubit-upper-bounds-n101-256
  (2026-10-16 to 2026-10-19, contributors verexxi and calgulbenkian), whose 68 claimed values were
  used in the propagation closure and whose qlp.py and exact checkers were adapted for this run.
- python-flint (https://github.com/flintlib/python-flint), used by the phase-1 simplex search.
- The three panel reports in `panel/` were written by fresh subagent sessions (reproduce, novelty,
  criterion) started by the run's main session.

## Filing history

New submission; no earlier pull request for cell (102,4). The main object is
`object/cert_102_4_34_sh.json` (sha256 e4954f3c950f300651bbfdf69b1c57fed47204e9bb3228b456046d2fcc93a2f2).
