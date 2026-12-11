# Skeptic 2: Prior Art & Benchmark Novelty Audit

context: independent literature citation and p2 baseline comparison audit from target spec and package files

## Audit Summary

1. **Literature & Benchmark Credits (`README.md`, `the-record-we-beat/record.md`)**: `README.md` Credits properly cites `arXiv:2505.03977` ("Call for Action: towards the next generation of symbolic regression benchmark", 2025) with all 8 authors (`Guilherme S. Imai Aldeia, Hengzhe Zhang, Geoffrey Bomarito, Miles Cranmer, Alcides Fonseca, Bogdan Burlacu, William G. La Cava, and Fabrício Olivetti de França`), and properly cites PMLB (`Olson et al. 2017` in *BioData Mining* 10:36 and `Romano et al. 2021` `arXiv:2012.00058`). `the-record-we-beat/record.md` records the pinned upstream URLs, SHA-256 digests, and `2026-12-11T00:56:44Z` fetch timestamp.
2. **Partial Win `p2` Baseline Comparison (`object/srbench2025_verified_splits.csv`, `verify-it-yourself/data/srbench_reference_splits.json`, `INDEX.csv`)**: Recomputed medians across all 30 official splits per dataset confirm `p2_size20` strictly beats every `model_size <= 20` baseline while satisfying median `model_size <= 20`:
   - `579_fri_c0_250_5`: median `r2_test_sympy = 0.780392` (`0.78039169`) at median `model_size = 18.0 <= 20` vs `BSR` `0.529910` (`0.52990971`, size `18.0`), margin `+0.250482`.
   - `1028_SWD`: median `r2_test_sympy = 0.358744` (`0.35874376`) at median `model_size = 18.0 <= 20` vs `gplearn` `0.243018` (`0.24301752`, size `13.5`), margin `+0.115726`.
   - `650_fri_c0_500_50`: median `r2_test_sympy = 0.826157` (`0.82615689`) at median `model_size = 18.0 <= 20` vs `PYSR` `0.774987` (`0.77498743`, size `14.0`), margin `+0.051170`.
   - `INDEX.csv` values match the recomputed medians and the SHA-256 digest of `object/srbench2025_verified_splits.csv` (`9eb5ca05418bb901062c493f76481631f66760ff249e7f68e3e7f7760b447bcd`).
3. **Scope Boundary & `win_and_p1` Non-Claim (`README.md`, `INDEX.csv`, `object/srbench2025_verified_splits.csv`)**: `README.md` (`## Not Claimed`) explicitly states no full win or `p1` claim is made on `579_fri_c0_250_5` or any other dataset (noting `win_and_p1` was dropped during review), and no claim is made on synthetic tracks or the remaining 9 black-box datasets. All 90 rows in `object/srbench2025_verified_splits.csv` and the row in `INDEX.csv` are scoped strictly to `p2_size20`.

pass: true
