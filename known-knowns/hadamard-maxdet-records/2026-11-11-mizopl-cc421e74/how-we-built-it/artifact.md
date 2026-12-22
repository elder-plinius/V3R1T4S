# Constructive Architecture for Order `n = 93` (`hadamard-maxdet-records`)

## 1. Mechanism: Asymmetric 4-Block Circulant Goethals-Seidel Core (`k = 23`) + `[OS-1]` Border + `Schur-4` Alignment

- Four circulant generator rows `(v_A, v_B, v_C, v_D)` in `{-1, +1}^23` with `PAF_A(s)+PAF_B(s)+PAF_C(s)+PAF_D(s) = 0` (`s != 0`) and asymmetric `A^T != A` build an order-92 Goethals-Seidel Hadamard core `H_92`. Pairing singly 3-normalized `[OS-1]` bordering with zero-excess alignment and 2-column `Schur-4` ascent yields `243 * 23^45`.

## 2. Bit-Exact Reproducibility

`object/record_n093.json` embeds the exact algebraic `generator_params` (`kind = gs_os1`). Running `python3 how-we-built-it/reconstruct_n093.py` (or `sh verify-it-yourself/run_checks.sh`) rebuilds `object/M093.txt` bit-for-bit and verifies Hadamard orthogonality `H H^T = 92 I_92` of the underlying order-92 core.
