# How we found it

*Contributor text, unverified.*

1. **Starting point.** `7x31_bmea.txt`, by bmea (GitHub TheBenMeadows) (object of pull request #1184 of elder-plinius/V3R1T4S, open), the best published packing we found for (7, 31),
   coherence `0.3485093138522`. Source: <https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/564cd557fba08db53e588d65ce1e5635e82fce0a/known-knowns/game-of-sloanes-complex-line-packings/2026-11-19-benjamin-meadows-accf82a6/object/7x31_bmea.txt> (sha256 `accf82a6ee2089b168a50f6100f78a3b3a7edf28ca8af3bf01ed8e0386c01d5c`). Credit for the basin
   this search started from goes to bmea (GitHub TheBenMeadows).
2. **Method.** Small Gaussian perturbations (amplitudes around 0.03 to 0.1) of the current best point, each polished
   by log-sum-exp smoothing, an augmented-Lagrangian minimax and an active-set SLSQP, keeping a new point only when
   its coherence went down, and starting again from it. This ran unattended on a separate server, over many rounds.
3. **Result.** The best point reached has coherence `0.3485089688514`, 3.45e-07 below the starting file, with
   325 pairs within 1e-8 of the maximum (the starting file has 325). After the last improvement on this
   cell, the search continued for several hours without finding anything lower.
4. **Control.** Polishing the starting file alone, with no random step (the programs of `how-we-built-it/`, seven
   rounds), reaches at best `0.3485268652217` (the starting file itself is at `0.3485093138522`; this chain can end slightly above its
   start). It stays far from the object's value: the gain is not a re-polish of the starting file. The NOVELTY
   reviewer's own SLSQP polish of the starting file is reported in `panel/novelty.md`.
5. **Independent checks.** The value was recomputed from the decimal strings of the object file by two separate
   programs, one in exact rational arithmetic and one in multiprecision, and by the checker included here; all agree
   on every digit printed.

The search was exploratory, with no pre-registration. We do not claim the packing is optimal.
