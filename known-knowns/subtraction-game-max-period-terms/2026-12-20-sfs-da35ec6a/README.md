# Subtraction games with largest move 29

## What

Among all 268435456 subtraction sets with largest move exactly 29, the maximum least eventual Sprague–Grundy period is 18090, attained precisely by {2,5,7,9,11,15,17,22,23,24,25,27,29} and {2,5,7,9,11,17,21,22,23,24,25,27,29}, with the complete 2388-bin histogram in `object/A389690_29.txt`.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

NUMERICAL. The last line should be `PASS` with exit status zero. A cold run on the test machine took 240.063898 seconds including compilation. Allow several minutes. A [supplementary note](how-we-built-it/witness-comparison.md) records the extra witness comparison and its omission from the reviewers’ copy. The [full procedure](RUN_IT_YOURSELF.md) gives prerequisites, the exact rebuild commands and the input formats. Both a clean run and a balanced change to two counts are recorded in [the receipts](verify-it-yourself/RECEIPTS.md).

## Compared to

KNOWN. At 2026-12-20T13:03:53Z, [OEIS A389690](https://oeis.org/A389690) ended at a(22) = 4464. Its cell at 29 was absent from the entry, companion file and revision history. The [dated observations](the-record-we-beat/A389690.md) give the primary checks and the earlier results. The [independent comparison](panel/novelty.md) records its own reading.

## Not claimed

The comparison is confined to sets with largest move exactly 29. It implies neither a general growth rate nor an update to any public sequence. The full values and the binary outcomes are different measurements. The empirical controls do not give an upper bound.

## Credits

sfs conducted this calculation. [Rui Yao, A389690](https://oeis.org/A389690) gives the full-value sequence. [A389689](https://oeis.org/A389689) gives binary outcomes. [Achim Flammenkamp](https://wwwhomes.uni-bielefeld.de/~achim/diss.ps.gz) recorded earlier binary examples. [DmitrL-dev](https://github.com/elder-plinius/V3R1T4S/pull/781) and [RainRat](https://github.com/elder-plinius/V3R1T4S/pull/859) reported the earlier exact gaps. The two programs extend prior work by sfs at [26](https://github.com/elder-plinius/V3R1T4S/pull/1515) and [27](https://github.com/elder-plinius/V3R1T4S/pull/1521). The separate value-layer check uses [David Eppstein, Lemma 2](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FUN.2018.20).
