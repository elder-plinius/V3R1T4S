# A389690(27) = 10,400 with one maximising subtraction set

## What

Among all 67,108,864 subtraction sets with largest move 27, the maximum least eventual Sprague–Grundy period is 10,400, attained uniquely by {2, 5, 7, 8, 9, 11, 13, 15, 17, 20, 21, 24, 26, 27}.

The [complete distribution](object/A389690_27.txt) has 1,590 positive frequencies. The [state argument](how-we-built-it/state-argument.md) gives the completeness and minimal-period checks.

## Check it yourself

With Python 3.10 or later and a C++17 compiler named `c++`, run from this directory

```sh
sh verify-it-yourself/run_checks.sh
```

Expect `PASS` as the last line. Allow about three to four minutes on a recent laptop. The command compiles two programs, checks the witness and recomputes the entire distribution twice. It works offline. [Rebuild instructions](RUN_IT_YOURSELF.md) include the per-mask comparison, earlier rows and deliberate failure control.

## Compared to

[OEIS A389690](https://oeis.org/A389690) ended at a(22) = 4,464 at 2026-12-19T21:34:34Z. The b-file and all 36 revisions gave the same 22 terms. An independent [live review](panel/novelty.md) at 21:48:35–21:48:38 UTC agreed. The [source record](the-record-we-beat/RECORD.md) gives the dated observations and digests.

Earlier V3R1T4S filings disclose terms 23–26. At 26, two sets attain 10,400. Adding 27 to the first gives the witness here. Adding it to the other yields period 40. These edits give examples. The upper bound and uniqueness for 27 require accounting for every set in the new row.

## Not claimed

This is a missing table entry. The period does not exceed the maximum at 26. The witness follows from a published example, and the two search programs extend previously published code. The calculation does not establish a general growth bound or change any OEIS entry. The prior-work check is limited to the sources and dates recorded.

## Credits

- [Rui Yao, A389690](https://oeis.org/A389690) for the definition and [reference program](https://oeis.org/A389690/a389690_2.txt).
- [DmitrL-dev, PR #781](https://github.com/elder-plinius/V3R1T4S/pull/781) for the exact row at 23 and disclosed values at 24 and 25. [PR #859](https://github.com/elder-plinius/V3R1T4S/pull/859) reports independent comparisons.
- [Achim Flammenkamp, 1997 dissertation](https://wwwhomes.uni-bielefeld.de/~achim/diss.ps.gz) and [issue #780](https://github.com/elder-plinius/V3R1T4S/issues/780) for the separate binary records in [A389689](https://oeis.org/A389689).
- [V3R1T4S target](https://github.com/elder-plinius/V3R1T4S/blob/f74d96a764569e8c1b6c59984784c593bca07cc4/known-unknowns/graphs-games-automata/subtraction-game-max-period-terms.md) for the question and verification standard.
- sfs, [draft #1515](https://github.com/elder-plinius/V3R1T4S/pull/1515) for the earlier witness, the two separately authored search programs and the original checking tools. This extension is credited to sfs. The three independent reviews are in [reproduction](panel/reproduce.md), [novelty](panel/novelty.md) and [criterion](panel/criterion.md).
