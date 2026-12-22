# How We Found It

*(contributor text, unverified)*

## Brief and motivation

OEIS A399997 asks for `a(n)`, the maximum number of distinct positive differences of an `n`-element subset of `{0, 1, ..., n*(n-1)/2}`. Live OEIS data ends at `a(17) = 117`, with Ed Pegg Jr's trimmed sparse-ruler lower bounds `a(16)..a(24) = 103, 116, 129, 143, 159, 175, 193, 211, 229` listed in the comments. Because trimmed sparse rulers had already been non-optimal at `a(15)` (`90` vs `91`) and `a(17)` (`116` vs `117`), we suspected `a(18) >= 129` (and later terms) had substantial headroom.

## What failed

1. **Soft-core collision repulsion** (`-alpha * sum(cnt[d]^2)`): Degraded simulated annealing on `n = 15` (`90` vs `91`), because optimal difference sets concentrate repeated differences onto translated Golomb rulers or arithmetic progressions rather than spreading collisions evenly.
2. **Unconstrained single-mark GPU SA**: ~29.5 billion random single-mark SA moves on `n = 18` plateaued at `D = 131` (non-twin basins) and never reached `133`.

## What worked

Seeding massively parallel GPU simulated annealing (`how-we-built-it/gpu_pegg_hunter.py`) with **Twin-Golomb** structures `G ∪ (G + T) ∪ M` (locking the translated `k`-mark Golomb endpoints during early cycles before unlocking all marks for full polish) immediately broke through to **`D = 133`** (`span = 152 <= 153`) using a 6-mark Twin-Golomb core:
- Left Golomb ruler `G = [0, 3, 4, 12, 17, 19]` (`len = 19`)
- Right translated copy `G + 133 = [133, 136, 137, 145, 150, 152]`
- 6 interior marks `M = [37, 48, 58, 80, 86, 110]`

## Exploratory research (unpanelled, NOT formally claimed in this package)

1. **Exhaustive upper-bound exclusion (`a(18) <= 133`)**: Using integer Fourier bounds modeled on Jason Dong's `a(17) = 117` proof, we ran two independently written GPU lockstep-wavefront solvers across all 20 admissible spans `134 <= L <= 153` for `n = 18, D >= 134` — Program 1 (Python + `fractions.Fraction` exact Taylor bounds + CUDA SoA, `k = round(46400 / L)`, `ffilter = 0`: `3,067,663,403,454` expanded states, `0` hits, ~5.0h on a laptop RTX 5070) and Program 2 (C++17 + NVRTC/Driver API, 80-bit `long double` degree-62 Taylor bounds, `k = round(45800 / L)`, AoS + Mod-3 + `ffilter = 1`: `2,467,107,565,740` expanded states, `0` hits, ~7.3h). Because re-running the exhaustive upper bound exceeds the `<= 1 hour` skeptic rerun budget for `oeis-keyword-more-new-terms` on a CPU/laptop machine, it is intentionally excluded from the formal `p2` claim.
2. **Exploratory lower bounds for Ed Pegg's remaining entries (`a(19)..a(24)`)**: Multi-move GPU SA + exact GPU 2-opt polish (`gpu_pegg_v3.py`, ~2 hours total) produced verified witnesses beating every remaining Ed Pegg entry:
   - `a(19) >= 145` (vs Pegg `143`; matches `Verified-Superintelligence/math` `145`)
   - `a(20) >= 162` (vs Pegg `159`, `+3`)
   - `a(21) >= 178` (vs Pegg `175`, `+3`; matches `Verified-Superintelligence/math` `178`)
   - `a(22) >= 194` (vs Pegg `193`, `+1`)
   - `a(23) >= 213` (vs Pegg `211`, `+2`)
   - `a(24) >= 231` (vs Pegg `229`, `+2`)
