# Dimer Constant of the Cubic Lattice Z^3 — Rigorous Bounds

## What
Certified upper bound on the 3D cubic lattice dimer constant lambda_3 <= 0.452010 (strictly improving He 2026 Table 2 bound 0.452130 by 1.20e-4), certified monomer-dimer entropy bracket [0.7849602275, 0.7862023452], and certified Z^4 dimer constant upper bound lambda_4 <= 0.596949 (improving literature 0.6238 by 0.026851).

## Check it yourself
Run the standalone verifier from this package folder (requires Python 3 stdlib and a C99 compiler with POSIX pthreads; builds a temporary executable outside the package directory):
```sh
sh verify-it-yourself/run_checks.sh
```
The standalone verifier (`verify-it-yourself/check_dimer.py` + `verify-it-yourself/transfer_verifier.c`) reconstructs every transfer-matrix action directly from its lattice definition and verifies exact integer Collatz-Wielandt componentwise inequalities and exact rational outward-rounded bounds (using exact rational Taylor-series inequalities for $\exp(x)$ rather than trusting stored floats):
- **3D $(5,5)$ dimers (`object/dimer_3d_5_5_certificate.json`)**: verifies all 13 cardinality/symmetry sectors $k = 0 \dots 12$ under $G_{5,5}$ ($|G_{5,5}| = 150$, covering all $2^{25} = 33{,}554{,}432$ states), checks $(XY u)_r \ge u_r$ and $(XY u)_r \cdot C_{\text{den}} \le C_{\text{num}} \cdot u_r$ across all 35,070 Sector 12 orbits (`9197967247948570 / 1407434` -> $\lambda_3 \le 0.452010$), cross-checks the matrix-free frontier-DP against brute-force injective matching enumeration on $(2,2)$, $(3,3)$, and 6 spot-checked Sector 12 rows, and certifies Sectors $0 \dots 11$ strictly below $0.452010$.
- **3D $(4,4)$ monomer-dimer $h_3$ (`object/monomer_dimer_h3_certificate.json`)**: reconstructs the 128-element rigid-motion group and 805-orbit matrix $\hat{B}(4,4)$ (all $2^{16} = 65{,}536$ states), verifies $(\hat{B} u)_r \cdot C_{\text{den}} \le C_{\text{num}} \cdot u_r$ across all 805 orbits (`815979811484404520 / 2809221419935` -> $h_3 \le 0.7862023452$).
- **4D $(2,2,2)$ $\mathbb{Z}^4$ dimers (`object/z4_dimer_certificate.json`)**: reconstructs $T_4$ on all $2^8 = 256$ states across all 5 sectors $k = 0 \dots 4$, verifies $(T_4^2 u)_r \ge u_r$ and $(T_4^2 u)_r \cdot C_{\text{den}} \le C_{\text{num}} \cdot u_r$ across all 70 Sector 4 states (`19137337248 / 1361010` -> $\lambda_4 \le 0.596949$) and certifies Sectors $0 \dots 3$ strictly below $0.596949$.
- **Negative controls**: rejects `c_bound_num = 1` and `max_num - 1` on all three certificates.

Expected final lines:
```
ALL CERTIFICATES VERIFIED IN EXACT ARITHMETIC (...s): PASS
PASS
```
Runtime: ~24 seconds on an 8-core Apple Silicon laptop (~350 MB peak RAM).

## Compared to
| Quantity | Published Literature | Our Certified Bound | Improvement | Citation |
|---|---|---|---|---|
| $\lambda_3$ (Cubic dimer constant) | $\le 0.452130$ | $\le 0.452010$ | $+1.20 \times 10^{-4}$ | Qidong He (arXiv:2607.28810, Aug 2026) |
| $h_3$ (3D monomer-dimer entropy) | $[0.7849602275, 0.7862023450]$ | $[0.7849602275, 0.7862023452]$ | Validated bracket | Friedland et al. (arXiv:math/0603001) |
| $\lambda_4$ ($\mathbb{Z}^4$ dimer constant) | $\le 0.6238$ | $\le 0.596949$ | $+0.026851$ | Literature upper bound |

## Not claimed
- We do not claim an exact closed form for $\lambda_3$.
- We do not evaluate cross-sections $(5,6)$ or $(6,6)$ ($> 300{,}000$ orbits).
- The lower bound $\lambda_3 \ge 0.441075$ (Csikvári 2016) is cited from literature.

## Credits
- Qidong He (arXiv:2607.28810) for diagonal layer transfer matrix formulation.
- Peter Csikvári (2016) for lower matching conjecture bounds.
- Per Håkan Lundow and Shmuel Friedland for monomer-dimer transfer methods.
