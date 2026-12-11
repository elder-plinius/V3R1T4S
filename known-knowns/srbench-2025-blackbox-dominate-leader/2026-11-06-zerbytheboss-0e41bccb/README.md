# SRBench 2025 Compact Symbolic Regression Records (`579_fri_c0_250_5`, `1028_SWD`, `650_fri_c0_500_50`, Partial Win `p2`)

## What

Compact closed-form symbolic regression models (partial win p2, median model_size <= 20) across all 30 official SRBench 2025 splits on PMLB datasets 579_fri_c0_250_5 (median test R2 = 0.780392 at model_size = 18.0 vs BSR = 0.529910 at 18.0), 1028_SWD (median test R2 = 0.358744 at model_size = 18.0 vs gplearn = 0.243018 at 13.5), and 650_fri_c0_500_50 (median test R2 = 0.826157 at model_size = 18.0 vs PYSR = 0.774987 at 14.0).

## Check It Yourself

Run the standalone verification script from the package root:

```bash
sh verify-it-yourself/run_checks.sh
```

This executes `verify-it-yourself/check_srbench2025.py` (standard library Python 3 only, < 3 seconds runtime), which:
1. Fetches the three PMLB dataset files from upstream (`https://github.com/EpistasisLab/pmlb`) and verifies each download against its exact SHA-256 digest (`579_fri_c0_250_5.tsv.gz`: `d32597bb1043df296ac3be1fff926646b26f268f89185310ea898e59b5fff896`, `1028_SWD.tsv.gz`: `b0526495039ad62169c52a9cf34a957f16b1d02cab995746d3098bbdbfa951cc`, `650_fri_c0_500_50.tsv.gz`: `115180248a4dceeccbbf5a0f77e18224a025f838db47911fbec826227555a52f`).
2. Parses all 90 closed-form `p2_size20` symbolic expressions in `object/srbench2025_verified_splits.csv` across the 30 official SRBench `random_state` seeds per dataset.
3. Independently recomputes the SymPy-equivalent preorder traversal AST node count (`model_size`) from each symbolic expression and evaluates each expression directly on the held-out 25% test split, verifying exact agreement with `r2_test_sympy` and `model_size` and confirming each dataset achieves median `model_size <= 20` and strictly exceeds the best `model_size <= 20` algorithm in `results.feather`.

## Compared To

- **Published Record (SRBench 2025, `cavalab/srbench` `srbench_2025` branch, `results/black-box-tuning/results.feather`, fetched `2026-12-11T00:56:44Z`, `sha256: 5b428264a346f6bbbeabded219f87454b9206afa70c19c012075c672533f342e`)**:
  - On `579_fri_c0_250_5`: Best algorithm with median `model_size <= 20` is `BSR` at `r2_test = 0.529910` (`model_size = 18.0`).
  - On `1028_SWD`: Best algorithm with median `model_size <= 20` is `gplearn` at `r2_test = 0.243018` (`model_size = 13.5`).
  - On `650_fri_c0_500_50`: Best algorithm with median `model_size <= 20` is `PYSR` at `r2_test = 0.774987` (`model_size = 14.0`).
- **This Submission (`p2_size20`, partial win `p2`)**:
  - `579_fri_c0_250_5`: median `r2_test = 0.780392` (`+0.250482` over `BSR`) at median `model_size = 18.0 <= 20`.
  - `1028_SWD`: median `r2_test = 0.358744` (`+0.115726` over `gplearn`) at median `model_size = 18.0 <= 20`.
  - `650_fri_c0_500_50`: median `r2_test = 0.826157` (`+0.051170` over `PYSR`) at median `model_size = 18.0 <= 20`.

## Not Claimed

- No full win or `p1` claim is made on `579_fri_c0_250_5` or any other dataset (dropped during review because the earlier `win_and_p1` margin over `GPZGD` was `0.001028` without surviving pre-scoring dated hyperparameter logs on disk; the `R2=0.9522, size=36` figure in the initial PR title was a stale draft value from an earlier pre-submission run before the committed `0.948589` / `size=38.0` run).
- No claim is made on synthetic track datasets (`feynman_*` or `strogatz_*`) or on the other 9 black-box datasets in the 12-dataset SRBench 2025 subset.

## Credits

- Contributor: `@HindsightWise`
- SRBench 2025:
  - Guilherme S. Imai Aldeia, Hengzhe Zhang, Geoffrey Bomarito, Miles Cranmer, Alcides Fonseca, Bogdan Burlacu, William G. La Cava, and Fabrício Olivetti de França, "Call for Action: towards the next generation of symbolic regression benchmark," `arXiv:2505.03977` (2025) (`https://arxiv.org/abs/2505.03977`, `https://github.com/cavalab/srbench/tree/srbench_2025/results/black-box-tuning`).
- PMLB (Penn Machine Learning Benchmarks):
  - Randal S. Olson, William La Cava, Patryk Orzechowski, Ryan J. Urbanowicz, and Jason H. Moore (2017), "PMLB: a large benchmark suite for machine learning evaluation and comparison," *BioData Mining* 10:36 (`https://doi.org/10.1186/s13040-017-0154-4`).
  - Joseph D. Romano, Trang T. Le, William La Cava, John T. Gregg, Daniel J. Goldberg, Praneel Chakraborty, Natasha L. Ray, Daniel Himmelstein, Weixuan Fu, and Jason H. Moore (2021), "PMLB v1.0: an open source dataset collection for benchmarking machine learning methods," `arXiv:2012.00058` (`https://github.com/EpistasisLab/pmlb`).
