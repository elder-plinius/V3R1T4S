# dt-mu (1,1): certified second-root energy strictly below Frolov's 2025 Table I value

## What
Pending independent reproduction of `claim/expected_output.txt` at full `N = 9,600` (and live `arxiv.org` status check), the 9,600-function `L = 1` natural-parity (`sym = 0`) variational wavefunction in `claim/object/` strictly satisfies every literal clause of the `dt-mu (1,1)` main success criterion, enclosing the second-lowest generalized eigenvalue `lambda_2` in `[-0.4820, -0.48199152652986526388557363823427076330706765115943 + 6.06e-52]` at least `3.183856e-16` m.a.u. below Frolov's Table I (`N = 3842`) benchmark `-0.4819915265298649455`.

(Both conditions noted in the CRITERION panelist's sentence above were subsequently completed and passed: independent full `N = 9,600` derivation and verification in `panel/reproduce.md` (`pass: true`, 28 min, `U = [-0.4819915265298652638855736382342707633070676511594293951 +/- 3.30e-57]`), and live status fetch of `https://arxiv.org/abs/2503.17389` plus PR/literature/code checks in `panel/novelty.md` (`pass: true`, HTTP 200 at `2026-12-30T23:41:08Z`, `[v1]` only).)

In this package the `> 1 MB` object files are split into `< 1 MB` parts joined by `cat`:
- `object/basis.part1.txt` + `object/basis.part2.txt` + `object/basis.part3.txt` (`sha256 a789f2a83d299134a001fb62bcbb494a9bcb30d0fc832db7b869c943f44104c9`; also regenerates bit-for-bit from `object/boxes.json` scaled `x6` with `prec = 448` via `how-we-built-it/mkbasis.py`).
- `object/vector_second.part1.txt` + `object/vector_second.part2.txt` (`sha256 99300a45a16ed447ea9811b0f098f7c1802fbe88f351479ed3eb18b648a2a8c1`).
- `object/vector_first.txt` (`sha256 c1be0082a4b0d4a15abe0bed5b44a25fb7488910717e82a46c03c99aaed128f8`, `3,200`-function `x2` sub-basis ground-state witness embedded in `R^9600`).

Target: `muonic-molecular-ions-weakly-bound-states-energies` (bank), main criterion, cell `dt-mu (1,1)`. Status: `CONFIRMED_SOLUTION` (three fresh-context skeptics passed; see `panel/`).

Function `i` is `phi_i = P_t(x, y) exp(-a X - b Y - c R)` with `x = r_d - r_mu`, `y = r_t - r_mu`, `X = |x|`, `Y = |y|`, `R = |x - y|`, and `P_0 = x`, `P_1 = y`, `P_2 = x - y` (`L = 1`, natural parity `(-1)^1`, `sym = 0`, exact `arXiv:2503.17389` eq. (14) masses in muon-atomic units). The checker computes matrix elements in `768`-bit Arb ball arithmetic; the upper side is the larger root `U` of the `2x2` pencil projected on `span{vector_second, vector_first}` (`upper(U - BAR) = -3.183856e-16 <= -1e-19`); the lower side certifies `B = H - tau S + (2/alpha) u u^T` (`u = (H - tau S) v_first`, `tau = -0.4820`) positive definite via `512`-bit MPFR Cholesky with Higham Theorem 10.3 backward-error bound (`verify-it-yourself/CERTIFICATE_THEOREM.md`), proving `S > 0` and `lambda_2 >= -0.4820`.

## Check it yourself
    V3R1T4S_PYTHON=/path/to/python-with-python-flint-0.9.0 sh verify-it-yourself/run_checks.sh
Expected last line: `PASS`. Time: about 30–50 minutes on 8 threads (~6.5 CPU-hours), about 5.4 GB of memory; needs `clang++` (macOS, linking FLINT/MPFR/GMP bundled in `python-flint==0.9.0`) or `g++` (Linux, linking `python-flint` or system FLINT/MPFR/GMP).

## Compared to
| source | cell | value | URL | fetched (UTC) |
|---|---|---|---|---|
| A. M. Frolov, arXiv:2503.17389v1, Table I | dt-mu (1,1), N = 3842 | -0.4819915265298649455 | https://arxiv.org/abs/2503.17389 | 2026-12-30T23:41:08Z (NOVELTY skeptic, HTTP 200, v1 only) |

Details in `the-record-we-beat/record.md`.

## Not claimed
- Not the exact nonrelativistic `(1,1)` eigenvalue: `lambda_2` is a rigorous Hylleraas-Undheim-MacDonald variational upper bound in this 9,600-function basis (and `-0.4820` is a certified lower bound on `lambda_2`, not on the exact continuum/exact `(1,1)` energy).
- Nothing about `dd-mu (1,1)` or the `(2,0)` cells, and nothing at other mass ratios (such as CODATA 2022 masses).

## Credits
- Alexei M. Frolov, `arXiv:2503.17389` (https://arxiv.org/abs/2503.17389): problem statement, eq. (14) masses, and Table I benchmark.
- V. I. Korobov, *Phys. Rev. A* 61, 064503 (2000): pseudo-random multi-box three-body exponential variational expansions.
- N. J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed. (SIAM, 2002), Theorem 10.3; S. M. Rump, "Verification of positive definiteness", *BIT* 46 (2006) 433-452: floating-point positive-definiteness certification.
- FLINT/Arb (https://flintlib.org), MPFR (https://www.mpfr.org), GMP, `python-flint`, and SymPy.
- The V3R1T4S project and bank entry (https://github.com/elder-plinius/V3R1T4S).
