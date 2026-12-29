# Complex Line Packing Record Upgrade: `(d=5, n=47)` (`mu = 0.5365483510672764`)

## What

Explicit complex line packing of 47 unit vectors in C^5 (object/5x47_v3r1t4s.txt) with coherence mu = 0.5365483510672764 (40-digit mpmath: 0.5365483510672764280564821576972643110073) after normalization, strictly lowering the GameofSloanes README leaderboard row 0.53660699 (2026-10-30T11:20:00Z) by 5.86389e-5 >= 1e-8.

## Check It Yourself

Execute the standalone verification suite from the package root:

```sh
sh verify-it-yourself/run_checks.sh
```

This normalizes the 47 vectors in $\mathbb{C}^5$ from `object/5x47_v3r1t4s.txt` in 40-digit `mpmath`, evaluates all $\binom{47}{2} = 1,081$ pairwise Hermitian inner products, confirms digit agreement with `0.5365483510672764`, verifies negative regression tests (removing or duplicating a vector fails), and confirms $\mu$ strictly improves the `2026-10-30` README leaderboard row by $\ge 10^{-8}$ while remaining above the theoretical lower bound `0.50395263`.

## Compared To

- **Leaderboard Record (README table, `2026-10-30T11:20:00Z`)**: The `GameofSloanes` README table row for $(d=5, n=47)$ listed `0.53660699` (submitted by `oai`).
- **Unmerged PR Context**: Public `GameofSloanes` PR #14 (`https://github.com/gnikylime/GameofSloanes/pull/14`, Dustin Mixon) contains an earlier `5x47` packing giving `0.5289906413`; per target rules, the comparison here is strictly against the merged README leaderboard table (`0.53660699`).
- **This Submission**: Achieves coherence `0.5365483510672764` (40-digit `0.5365483510672764280564821576972643110073`), lowering the README row by $5.86389 \times 10^{-5} \ge 10^{-8}$.

## Not Claimed

- No claim is made for other $(d, n)$ cells such as $(6, 40)$, $(6, 41)$, or $(4, 11)$ in this single-cell package.
- No claim is made that this packing beats unmerged pull requests such as `GameofSloanes` PR #14 (`0.5289906413`).
- No claim is made of global optimality or meeting the theoretical lower bound `0.50395263`.

## Credits

- V3R1T4S project contributors.
- Maintainers of the Game of Sloanes project (`gnikylime`) and `oai` (README `5x47` row `0.53660699`).
- Dustin Mixon (`GameofSloanes` PR #14, `https://github.com/gnikylime/GameofSloanes/pull/14`, for the earlier `5x47` packing at `0.5289906413`).
