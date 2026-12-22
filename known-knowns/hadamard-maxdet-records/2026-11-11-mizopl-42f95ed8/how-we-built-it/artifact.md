# Constructive Architecture for Order `n = 117` (`hadamard-maxdet-records`)

## 1. Mechanism: Asymmetric 4-Block Circulant Goethals-Seidel Core (`k = 29`) + `[OS-1]` Border + `Schur-4` Alignment

- Four asymmetric circulant generator rows `(v_A, v_B, v_C, v_D)` in `{-1, +1}^29` with zero PAF sum build an order-116 Goethals-Seidel Hadamard core `H_116`. Singly 3-normalized `[OS-1]` bordering with zero-excess alignment and 2-column `Schur-4` ascent yields `335 * 29^57` (`+5.3179%` over Rokicki 2005 and `+3.0769%` over open `PR #541`).

## 2. Bit-Exact Reproducibility

`object/record_n117.json` embeds the exact algebraic `generator_params` (`kind = gs_os1`). Running `python3 how-we-built-it/reconstruct_n117.py` (or `sh verify-it-yourself/run_checks.sh`) rebuilds `object/M117.txt` bit-for-bit and verifies Hadamard orthogonality `H H^T = 116 I_116` of the underlying order-116 core.
