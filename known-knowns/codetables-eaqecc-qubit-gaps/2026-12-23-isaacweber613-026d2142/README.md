# Entanglement-assisted qubit code [[27,9,10;16]]_2 over GF(2)

## What

For the single explicit object at (n,k,c) = (27,9,16) in object.json, S is a 34 x 54 GF(2) matrix of rank 34 = n-k+c with symplectic Gram rank 32 = 2c, full exact enumeration of all 2^20 vectors in span(S)^perp excluding the 4-vector intersection span(S) cap span(S)^perp gives d = 10 with 9 minimizers, independent full enumeration of all 4^10 classical codewords agrees, and the saved table page of verified sha256 c84dea1ab3b3657e268462019569f0bf6b3cb15872ae0675d47ae9ae62536e6a records [[27,9,9-18;16]]_2, satisfying 9 < 10 <= 18.

The object is `object/object.json`: a 10 x 27 generator matrix G over GF(4) with Hermitian hull dimension 1, and its associated 34 x 54 stabilizer matrix S = phi(C0^perp_H) over GF(2). Every distance value was computed by full enumeration, never sampling. The result also strictly beats the same-cell entry [[27,9,9;16]]_2 (d = 9) in arXiv:2607.02170 Table IV row 59.

## Check it yourself

From this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Rough laptop time: about 2 seconds. Requirements: Python 3.8+ standard library only, plus a POSIX shell.

The standalone checker `verify-it-yourself/verify_qubit_ea.py` runs a self-test (known good repetition codes and known bad hull-nonzero / wrong-distance cases) and then verifies `object/object.json` from the definitions; `verify-it-yourself/RECEIPTS.md` holds its real output.

## Compared to

| Source | Cell (n,k,c) | Listed value | Ours | URL | UTC fetch time |
|---|---|---|---|---|---|
| codetables.de (M. Grassl), bounds on entanglement-assisted qubit codes | (27,9,16) | d_lower = 9, d_upper = 18 (`[[27,9,9-18;16]]2`) | d = 10 | http://www.codetables.de/EAQECC/qubit.php | 2026-12-23T15:28:29Z |
| arXiv:2607.02170 Table IV row 59 (SI TSV `SI-EAQECCs_Table_IV_binary.tsv`) | (27,9,16) | [[27,9,9;16]]_2, d = 9 | d = 10 | https://arxiv.org/abs/2607.02170 | downloaded 2026-12-23 |

Live page HTTP status 200, sha256 c84dea1ab3b3657e268462019569f0bf6b3cb15872ae0675d47ae9ae62536e6a. The cell (27,9,16) was not present in known-knowns/codetables-eaqecc-qubit-gaps or in any open or closed pull request of elder-plinius/V3R1T4S fetched on 2026-12-23, and the live table's own propagation rules leave d_lower = 9 at this cell.

## Not claimed

- Optimality is not claimed. The table's d_upper for this cell is 18.
- No other cell is claimed. The earlier first-round object at (26,10,16) with d = 9 is superseded by arXiv:2607.02170 Table IV row 49 ([[26,10,10;16]]_2, d = 10) and is not claimed.
- Not peer reviewed. It was checked by a three-skeptic panel (`panel/`) and by the standalone checker shipped here.

## Credits

- **Markus Grassl**, *Bounds on the minimum distance of linear codes and quantum codes*, http://www.codetables.de/ (EAQECC qubit table), the table compared against.
- **Yang Li, Martianus Frederic Ezerman, Shitao Li, San Ling and Zhonghua Sun**, "Generalized Extended Codes with Applications in Entanglement-Assisted Qubit and Qutrit Codes", arXiv:2607.02170 (2026), Table IV row 59, the same-cell literature comparator.
- **T. Brun, I. Devetak and M.-H. Hsieh**, "Correcting quantum errors with entanglement", Science 314 (2006) 436-439, for the classical-code-to-EA-code correspondence; **L. Luo, M. F. Ezerman, M. Grassl and S. Ling**, arXiv:2207.05647, for the table framework.
- Contributor credit: isaacweber613 (per the workspace settings credit).
