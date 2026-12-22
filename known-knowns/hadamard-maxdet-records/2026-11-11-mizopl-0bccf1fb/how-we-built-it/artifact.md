# Constructive Architecture for Order `n = 97` (`hadamard-maxdet-records`)

## 1. Mechanism: Asymmetric 4-Block Circulant Goethals-Seidel Core (`k = 24`) + `[OS-1]` Border + `Schur-4` Alignment

- Four circulant generator rows `(v_A, v_B, v_C, v_D)` in `{-1, +1}^24` satisfying zero periodic autocorrelation sum without restricting `A^T = A` build an order-96 Goethals-Seidel Hadamard core `H_96`. Singly 3-normalized `[OS-1]` bordering with zero-excess alignment and 2-column `Schur-4` ascent reaches `264 * 24^47`.

## 2. Bit-Exact Reproducibility

`object/record_n097.json` embeds the exact algebraic `generator_params` (`kind = gs_os1`). Running `python3 how-we-built-it/reconstruct_n097.py` (or `sh verify-it-yourself/run_checks.sh`) rebuilds `object/M097.txt` bit-for-bit and verifies Hadamard orthogonality `H H^T = 96 I_96` of the underlying order-96 core.
