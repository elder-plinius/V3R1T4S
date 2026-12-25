# Entanglement-assisted qutrit code [[32,15,10;9]]_3 (table: 9-14)

## What

The claimed single cell `[[32,15,10;9]]_3` meets the full stated success criterion: an explicit 26 x 64 GF(3) EAQECC generator matrix S gives s=26 independent generators, c=9 >= 1, k=15, exact Grassl EA distance d=10, strictly above the live table's d_lower=9 and within d_upper=14.

## Check it yourself

From this package folder run `sh verify-it-yourself/run_checks.sh`; expected last line is `PASS` (about 2 seconds). It re-runs the exact hdep check on the classical [32,19,10]_9 code and all linear-algebra checks on S. The object is self-contained.

## Compared to

| table | cell | table value | our value | URL | fetched (UTC) |
|---|---|---|---|---|---|
| Grassl, Bounds on the minimum distance of entanglement-assisted qutrit quantum codes | (n=32, k=15, c=9) | `[[32,15,9-14;9]]_3` (lower 9, upper 14) | `[[32,15,10;9]]_3` (d=10) | https://eaqecc.codetables.de/qutrit.php | 2026-12-23T15:42:11Z |

## Not claimed

- Only cell (32,15,9) is claimed. No optimality is claimed; the table's upper bound is 14.
- The classical [32,19,10]_9 code is already in this workspace's known-knowns; what is claimed here is the qutrit EA cell.
- No peer review or table submission is claimed.

## Credits

- Markus Grassl, maintainer of the EAQECC bounds tables (https://eaqecc.codetables.de/ and https://eaqecc.codetables.de/qutrit.php).
- Guoan Luo, Martianus Frederic Ezerman, Markus Grassl and San Ling, arXiv:2207.05647, whose Hermitian construction (Proposition 1) is used.
- Todd A. Brun, Igor Devetak and Min-Hsiu Hsieh, quant-ph/0610092.
- Carlos Galindo, Fernando Hernando, Ryutaroh Matsumoto and Diego Ruano, arXiv:1812.05312.
- The earlier workspace contributors of the [32,19,10]_9 Construction X code and Hermitian curve tools (Abshalom Dayan) and of the V3R1T4S kit.
