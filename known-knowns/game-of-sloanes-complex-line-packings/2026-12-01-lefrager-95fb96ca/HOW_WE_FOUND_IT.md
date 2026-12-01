# How we found it

*Contributor text, unverified.*

1. **Starting point.** `6x45_bmea.txt`, by bmea (GitHub TheBenMeadows) (object of pull request #1185 of elder-plinius/V3R1T4S, open), the best published packing we found for (6, 45),
   coherence `0.4503506341029`. Source: <https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/ea95e1d34bef2e00900749b7fdbd9893f27756eb/known-knowns/game-of-sloanes-complex-line-packings/2026-11-19-benjamin-meadows-b197df4b/object/6x45_bmea.txt> (sha256 `b197df4be95fd38c4ea50cfb785eb5dfc8d218f9ad10196443da19d098b5c990`). Credit for the basin
   this search started from goes to bmea (GitHub TheBenMeadows).
2. **Method.** Small Gaussian perturbations (amplitudes around 0.03 to 0.1) of the current best point, each polished
   by log-sum-exp smoothing, an augmented-Lagrangian minimax and an active-set SLSQP, keeping a new point only when
   its coherence went down, and starting again from it. This ran unattended on a separate server, over many rounds.
3. **Result.** The best point reached has coherence `0.4503498183721`, 8.16e-07 below the starting file, with
   416 pairs within 1e-8 of the maximum (the starting file has 416). After the last improvement on this
   cell, the search continued for several hours without finding anything lower.
4. **Control.** Polishing the starting file alone, with no random step (the programs of `how-we-built-it/`, seven
   rounds), reaches at best `0.4503506513042` (the starting file itself is at `0.4503506341029`; this chain can end slightly above its
   start). It stays far from the object's value: the gain is not a re-polish of the starting file. The NOVELTY
   reviewer's own SLSQP polish of the starting file is reported in `panel/novelty.md`.
5. **Independent checks.** The value was recomputed from the decimal strings of the object file by two separate
   programs, one in exact rational arithmetic and one in multiprecision, and by the checker included here; all agree
   on every digit printed.

The search was exploratory, with no pre-registration. We do not claim the packing is optimal.
