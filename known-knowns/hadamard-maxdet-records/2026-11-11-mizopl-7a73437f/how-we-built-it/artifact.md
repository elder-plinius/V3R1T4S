# Constructive Architecture for Order `n = 101` (`hadamard-maxdet-records`)

## 1. Mechanism: Doubly 3-Normalized `[OS-2]` Core on Switched `H_100` + Coupled Rank-2 Unfreezing

- Simultaneously 3-normalizing a row triplet and a column triplet of a switched order-100 Hadamard core `H_100` into `4 x 97` and `97 x 4` borders, followed by coupled rank-2 Sherman-Morrison determinant updates, lifts `D_norm(101)` from `7110 * 25^48` to `7626 * 25^48` (`+7.2574%`, Barba ratio `0.860635`).

## 2. Bit-Exact Reproducibility

`object/record_n101.json` embeds the exact algebraic `generator_params` (`kind = hadamard_core_os2`). Running `python3 how-we-built-it/reconstruct_n101.py` (or `sh verify-it-yourself/run_checks.sh`) rebuilds `object/M101.txt` bit-for-bit and verifies Hadamard orthogonality `H H^T = 100 I_100` of the underlying order-100 core.
