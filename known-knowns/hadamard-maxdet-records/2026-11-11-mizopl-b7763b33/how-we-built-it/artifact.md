# Constructive Architecture for Order `n = 89` (`hadamard-maxdet-records`)

## 1. Mechanism: Closed-Four `4 x k` Hadamard Switching on `Paley(43) x H_2` + `[OS-1]` Triplet Border

- Starting from the order-88 Kronecker product core `Paley(43) x H_2`, switching closed-four `4 x k` subarrays preserves `H_88 H_88^T = 88 I_88` while unlocking higher `[OS-1]` triplet excess `||H_88 w||_1`. Zero-excess row alignment and 2-column `Schur-4` border ascent reach `226 * 22^43` and provide an explicit `89 x 89` witness where Orrick's archived catalog carried none.

## 2. Bit-Exact Reproducibility

`object/record_n089.json` embeds the exact algebraic `generator_params` (`kind = hadamard_core_os1`). Running `python3 how-we-built-it/reconstruct_n089.py` (or `sh verify-it-yourself/run_checks.sh`) rebuilds `object/M089.txt` bit-for-bit and verifies Hadamard orthogonality `H H^T = 88 I_88` of the underlying order-88 core.
