# How We Found It (contributor text, unverified)

## Brief and context
ARPA-E GO Competition Challenge 1 solves a single-period AC Security-Constrained Optimal Power Flow (SCOPF) with nonsmooth post-contingency active-power participation clipping and reactive-power PV/PQ switching complementarity. On `Network_03` (793 buses, 214 generators, 100 contingencies), the Division 1 (`Network_03R-200`) and Division 2 (`Network_03O-200`) scenario 55 files share identical network parameters and differ only in starting-point hints, so we targeted the stricter bar `min(D1_best, D2_best) = 257225.282147072` (Lehigh University, Division 2).

## What failed or plateaued
- **Base ACOPF alone** gave `~281,688` due to unmodelled post-contingency reactive/thermal penalties.
- **Restricted extensive form (PV held, no clipping)** was overly conservative (`257,386`).
- **Single-parameter MPCC extensive form** (previous run) reached `257030.584629330` (already `194.70` below bar), but left a `22.35 USD/h` relaxation gap between its MPCC extensive objective (`257008.21`) and exact evaluated objective (`257030.56`), and omitted contingencies `8` (`GEN-428-3`) and `0` (`GEN-151-2`) from its best round.
- **Truncating decimal precision** in `solution2.txt` to shrink file size below 1 MB degraded the objective by `+1.26 USD/h` at 10 decimals and `+128.8 USD/h` at 8 decimals due to reactive power imbalance penalties. Lossless `xz -9` compression preserves full 14-decimal precision in `942 KB`.

## What worked
1. **Official evaluator verification (`evaluator-first`):** Running untouched `GOCompetition/Evaluation/evaluation.py` (commit `6449d3c5`, passing `examples/case2` and reproducing the 2020 workbook's Construction D.3 slack score to `1.5e-15`) confirmed `infeas = 0` on all 20 Network_03 scenarios (`17/20` already below bar; rescued Scenario 111 to `18/20`).
2. **Exact Fixed-Mode Extensive-Form SCOPF (`optimizer`):** Warm-starting from the MPCC point and freezing each modelled contingency's PV/PQ and clipping active sets across 23 active/binding contingencies (including `0` and `8`) eliminated the complementarity relaxation gap completely. Three outer rounds with a `0.02 p.u.` initial voltage trust region cut Scenario 55 by `8.09 USD/h` to `257022.497289233` (`infeas = 0`, `max_nonobj_viol = 7.0e-12`).
3. **Contact-Mechanics Complementarity Polish (`far-import`):** Applying smoothed Fischer-Burmeister ($\phi_\epsilon(a,b) = a+b-\sqrt{a^2+b^2+\epsilon^2}$) and Chen-Harker-Kanzow-Smale ($\psi_\epsilon(a,b) = a+b-\sqrt{(a-b)^2+4\epsilon^2}$) complementarity smoothing with exact active-set polishing across the 5 remaining nonzero-penalty contingencies improved all 5 (`5/5`), shaving another `2.40 USD/h` to **`257020.102242951`** (`infeas = 0`, `205.18 USD/h` below Division 2 and `2224.54 USD/h` below Division 1).
