# Constructive Architecture for Order `n = 109` (`hadamard-maxdet-records`)

## 1. Mechanism: Asymmetric 4-Block Circulant Goethals-Seidel Core (`k = 27`) + `[OS-1]` Border + `Schur-4` Alignment

- Four asymmetric circulant generator rows `(v_A, v_B, v_C, v_D)` in `{-1, +1}^27` with zero PAF sum build an order-108 Goethals-Seidel Hadamard core `H_108`. Singly 3-normalized `[OS-1]` bordering with zero-excess alignment and 2-column `Schur-4` ascent yields `309 * 27^53` (`+19.8565%` over Rokicki 2005, `+6.1856%` over merged `PR #155`, and `+4.0404%` over open `PR #540`).

## 2. Bit-Exact Reproducibility

`object/record_n109.json` embeds the exact algebraic `generator_params` (`kind = gs_os1`). Running `python3 how-we-built-it/reconstruct_n109.py` (or `sh verify-it-yourself/run_checks.sh`) rebuilds `object/M109.txt` bit-for-bit and verifies Hadamard orthogonality `H H^T = 108 I_108` of the underlying order-108 core.
