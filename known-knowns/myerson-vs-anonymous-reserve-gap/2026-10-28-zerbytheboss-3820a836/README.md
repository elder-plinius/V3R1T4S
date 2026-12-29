# Myerson vs Anonymous Reserve Gap: Certified OPT/AR = 2.16309683042 >= 2.1600

## What
An explicit regular 5-buyer auction instance (`object/instance_5buyer.json`, four rational triangular buyers `Tri(v_i, q_i)` plus `Tri(inf)`) certifying Myerson `OPT / sup_{r >= 0} AR(r) = 108154841521/50000000000 = 2.16309683042 >= 2.1600` under the full regular-distribution criterion, evaluated with outward-rounded 60-digit interval arithmetic including the limiting endpoint `lim_{r -> inf} AR(r) = 1` (improving upon the JLTX four-buyer numerical example at `2.1596`).

## Check It Yourself
Run the standalone checker from this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output ends with `PASS`, after computing exact rational `OPT = 108154841521/50000000000 = 2.16309683042`, outward-rounded upper bounds on `AR(v_1)..AR(v_4)` (all `< 1.0`), the limiting endpoint `AR(inf) = 1.0` from `Tri(inf)`, and the regression test at `r = 1,000,000` (`AR(10^6) = 1000000/1000001 > 0.99999527041095892521`, rejecting the earlier finite-only max and `2.163107` ratio). Runtime is `< 0.1s` in standard Python 3 with no third-party dependencies.

## Compared To
- **Incumbent Record**: JLTX four-buyer numerical example (`arXiv:1804.00480` Theorem 3; cited in Feng-Jin `arXiv:2411.03583v1` Result 3) with ratio approximately `2.1596`.
- **Target Bar**: The full regular-distribution criterion sets a certified bar of `OPT/AR >= 2.1600` over all reserves `r >= 0`.
- **Our Value**: Exact certified ratio `OPT/AR = 2.16309683042` (`OPT = 108154841521/50000000000`, `sup_{r >= 0} AR(r) = AR(inf) = 1`), exceeding `2.1600` by `+0.00309683042`.

## Not Claimed
- This regular instance belongs strictly under the full criterion; partial win `p1` (which requires at least one nonregular quasi-regular buyer in the sense of Feng-Jin `arXiv:2411.03583`) is not claimed.
- We do not claim the global supremum over infinitely many buyers or general regular distributions.

## Credits
- Yaonan Jin, Pinyan Lu, Zhihao Gavin Tang, and Tao Xiao (JLTX) for the triangular equalisation recursion (`arXiv:1804.00480`).
- Yiding Feng and Yaonan Jin for their analysis of anonymous reserves (`arXiv:2411.03583`).
- Jason Hartline and Tim Roughgarden for posing the anonymous reserve benchmark conjecture.
