# Constructive Architecture for Order `n = 105` (`hadamard-maxdet-records`)

## 1. Mechanism: Asymmetric 4-Block Circulant Goethals-Seidel Core (`k = 26`) + `[OS-1]` Border + Unfrozen Sherman-Morrison Ascent

- Four asymmetric circulant generator rows `(v_A, v_B, v_C, v_D)` in `{-1, +1}^26` with zero PAF sum build an order-104 Goethals-Seidel Hadamard core `H_104`. Singly 3-normalized `[OS-1]` bordering followed by unfrozen Sherman-Morrison cofactor ascent reaches `7413 * 26^50` (`+8.0164%` over Rokicki 2005 and `+2.9297%` over open `PR #539`).

## 2. Bit-Exact Reproducibility

`object/record_n105.json` embeds the exact algebraic `generator_params` (`kind = gs_os1`). Running `python3 how-we-built-it/reconstruct_n105.py` (or `sh verify-it-yourself/run_checks.sh`) rebuilds `object/M105.txt` bit-for-bit and verifies Hadamard orthogonality `H H^T = 104 I_104` of the underlying order-104 core.
