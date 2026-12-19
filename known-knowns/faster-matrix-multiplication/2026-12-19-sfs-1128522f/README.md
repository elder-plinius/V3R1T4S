# One fewer addition for a rectangular matrix product

## What

The standard-basis ternary program in object/scheme.json computes the full 2 × 6 by 6 × 7 matrix product over the integers with 65 products and 261 reduced additions, one below the minimum of 262 for that format and rank in the specified sources as recorded on 2026-12-19 UTC.

The saving comes from the right input. Expanding each sum separately would cost more. Reusing intermediate sums is what makes this circuit cheaper under the reduced count.

| Circuit | Left input | Right input | Output | Reduced | Without reuse |
| --- | ---: | ---: | ---: | ---: | ---: |
| Perminov’s seed | 54 | 102 | 106 | 262 | 778 |
| This program | 54 | 101 | 106 | **261** | 805 |

## Check it yourself

Run this command from the package root with Python 3.11 or later.

```sh
sh verify-it-yourself/run_checks.sh
```

The last line should be `PASS`. Allow a few seconds on a laptop. No downloads or third-party Python packages are needed. [Observed output](verify-it-yourself/RECEIPTS.md) and [rebuild instructions](RUN_IT_YOURSELF.md) give the details.

## Compared to

KNOWN. All times in this table are on 19 December 2026 UTC. The [source record](the-record-we-beat/RECORD.md) identifies the retrieved bytes and headers. The [independent novelty check](panel/novelty.md) repeated the comparison.

| Source | Cell | Value | UTC |
| --- | --- | --- | --- |
| [Sedoglavic’s digest](https://raw.githubusercontent.com/sedoglavic/fmm_digest/master/fmm_sota.json) | 2 × 6 × 7 | 65 products | 02:55:42 |
| [Complete Perminov tree](https://api.github.com/repos/dronperminov/FastMatrixMultiplication/git/trees/HEAD?recursive=1) | Rank 65, ternary | Two reduced files | 02:55:35 |
| [Perminov’s primary schedule](https://raw.githubusercontent.com/dronperminov/FastMatrixMultiplication/master/schemes/results/addition_reduced_ZT/2x6x7_m65_cr262_cn778_ZT_reduced.json) | Same | **262** | 02:55:46 |
| [Perminov’s second schedule](https://raw.githubusercontent.com/dronperminov/FastMatrixMultiplication/master/schemes/results/addition_reduced_ZT/2x6x7_m65_cr264_cn704_ZT_reduced.json) | Same | 264 | 02:55:46 |
| [Lille’s detail page](https://fmm.univ-lille.fr/2x6x7.html) | Same format | 66 products | 02:55:44 |
| [Solven’s catalogue](https://raw.githubusercontent.com/solven-eu/matmulcatalog/master/generated/COVERAGE.md) | Same format | +797 at 66 products | 02:55:42 |

The [Lille index](https://fmm.univ-lille.fr/) listed 65 products when independently checked at 03:08:18. The linked detail page still listed 66. It supplied no smaller addition count at 65. The two rank-65 ternary programs above establish the comparison in the requested class.

## Not claimed

This establishes one exact program and a dated improvement. Global optimality, a new rank, worldwide priority, lower cost without sharing, runtime gains, numerical stability and acceptance by any maintainer remain unclaimed. A different rank can give fewer additions. No statistical or exhaustive synthesis claim is involved.

## Credits

- **sfs** contributed this program and the accompanying verification. The search started with [Andrew I. Perminov’s 262-addition file](https://github.com/dronperminov/FastMatrixMultiplication/blob/b764e5cabd3f215af00368b3f06a16319b82cae9/schemes/results/addition_reduced_ZT/2x6x7_m65_cr262_cn778_ZT_reduced.json). See the [MIT notice](how-we-built-it/perminov-license.txt), [reduction methods](https://arxiv.org/abs/2512.21980) and [ternary moves](https://arxiv.org/abs/2511.20317).
- [Samurdhi Karunaratne and Anushka Idamekorala](https://arxiv.org/abs/2607.28676) describe counting required directions and transposing a linear circuit. [Alexandre Sedoglavic](https://github.com/sedoglavic/fmm_digest) maintains the rank digest. [Solven](https://github.com/solven-eu/matmulcatalog) provides the coverage comparison.
- Other comparisons include [Orly (avivorly)](https://github.com/avivorly/matmul-explicit-schemes), [Manuel Kauers and Isaac Wood](https://arxiv.org/abs/2510.19787), [Joshua Stapleton](https://github.com/dronperminov/FastMatrixMultiplication/tree/b764e5cabd3f215af00368b3f06a16319b82cae9/schemes/known/stapleton), [Numaro](https://github.com/numaro-tech/numaro-results), [mizopl](https://github.com/mizopl/we-star) and contributors to [V3R1T4S](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns/faster-matrix-multiplication). The [panel report](panel/novelty.md) identifies the exact comparisons and their limits.
