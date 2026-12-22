# Constructive Architecture for Order `n = 81` (`hadamard-maxdet-records`)

## 1. Mechanism: Closed-Four `4 x k` Hadamard Switching + Singly 3-Normalized `[OS-1]` Triplet Border

- Starting from an archived order-80 Hadamard core `H_80`, switching closed-four `4 x k` subarrays traverses inequivalent Hadamard equivalence classes while preserving `H_80 H_80^T = 80 I_80`. Selecting a row triplet `(r_0, r_1, r_2)` and normalizing columns by `w_j = H_{r_0,j} H_{r_1,j} H_{r_2,j}` embeds the switched core into the singly 3-normalized `[OS-1]` border of order `n = 81`, followed by zero-excess row alignment and 2-column `Schur-4` border ascent to reach `200 * 20^39`.

## 2. Bit-Exact Reproducibility

`object/record_n081.json` embeds the exact algebraic `generator_params` (`kind = hadamard_core_os1`). Running `python3 how-we-built-it/reconstruct_n081.py` (or `sh verify-it-yourself/run_checks.sh`) rebuilds `object/M081.txt` bit-for-bit and verifies Hadamard orthogonality `H H^T = 80 I_80` of the underlying order-80 core.
