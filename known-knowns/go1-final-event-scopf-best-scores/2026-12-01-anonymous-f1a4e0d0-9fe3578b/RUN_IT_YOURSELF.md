# Run It Yourself

## 1. Verify the solution (from this package folder)

Install Python dependencies (`numpy`, `scipy`, `pandas`, `openpyxl`) in a clean virtual environment, then run:

```sh
sh verify-it-yourself/run_checks.sh
```

If you already downloaded OEDI 6153 (`https://data.openei.org/submissions/6153`) and cloned `https://github.com/GOCompetition/Evaluation` at commit `6449d3c58616a49be1787726b308ef00f42e7b10`, pass them via environment variables to avoid re-downloading:

```sh
GO1_EVAL_DIR=/path/to/GO1-Evaluation \
GO1_RT_DIR=/path/to/Network_03R-200/scenario_55 \
GO1_OF_DIR=/path/to/Network_03O-200/scenario_55 \
GO1_XLSX=/path/to/C1_E4_scenario_results_20200106.xlsx \
sh verify-it-yourself/run_checks.sh
```

### Expected output
```text
smoke_test examples/case2: obj=87932692.73915075 cost=4857.04594734 pen=87927835.69320340 infeas=0
decompressed solution2.txt: bytes=5725842 sha256=c73228bf8f415a743fd4b5f03769c4e65136281863dc8eb70965ec6ecb88b9e1
official RT (Network_03R-200 scn 55): obj=257020.102242951 cost=256964.108075471 pen=55.994167480 max_nonobj_viol=7.000e-12 infeas=0
official OF (Network_03O-200 scn 55): obj=257020.102242951 cost=256964.108075471 pen=55.994167480 max_nonobj_viol=7.000e-12 infeas=0
independent go1.py: obj=257020.102243628 feasible=True diff_vs_official=6.774e-07
workbook D1_best=259244.645883487 (gravityx); D2_best=257225.282147072 (Lehigh  University); min_bar=257225.282147072; threshold=257225.024921790
margin_vs_min_bar=205.179904121 (7.976662e-04 relative)
PASS
```

## 2. Rebuild the object from scratch

See `how-we-built-it/README.md` and `how-we-built-it/requirements.txt` (requires `casadi` with IPOPT):
1. Solve the initial MPCC extensive-form SCOPF on `Network_03R-200/scenario_55` to obtain a feasible starting point (`~257030.58`).
2. Run `how-we-built-it/fixed_mode_opt.py` (3 rounds of exact fixed-mode extensive-form SCOPF over the 23 active/binding contingencies, eliminating complementarity relaxation gap -> `257022.497`).
3. Run `how-we-built-it/fb_polish.py` (smoothed Fischer-Burmeister and Chen-Harker-Kanzow-Smale per-contingency complementarity polish + exact active-set fixing + 14-decimal formatting -> `257020.102242951`) and archive `solution2.txt` losslessly with `xz -9`.
