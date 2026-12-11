# How we found it

*Contributor text, unverified.*

1. **Starting point.** `4x25_owhs.txt`, by owhs (pull request #18 of gnikylime/GameofSloanes, open), the best published packing we found for (4, 25),
   coherence `0.5664651690936`. Source: <https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x25_owhs.txt> (sha256 `2ffe8273ecfcffb57e667e1112e8c8b73afc0e0c1c5afe6fe1b32690bc2ad7ab`). Credit for the basin
   this search started from goes to owhs.
2. **Method.** Small Gaussian perturbations (amplitudes around 0.03 to 0.1) of the current best point, each polished
   by log-sum-exp smoothing, an augmented-Lagrangian minimax and an active-set SLSQP, keeping a new point only when
   its coherence went down, and starting again from it. This ran unattended on a separate server, over many rounds.
3. **Result.** The best point reached has coherence `0.5664639832040`, 1.19e-06 below the starting file, with
   136 pairs within 1e-8 of the maximum (the starting file has 136). After the last improvement on this
   cell, the search continued for several hours without finding anything lower.
4. **Control.** Polishing the starting file alone, with no random step (the programs of `how-we-built-it/`, seven
   rounds), reaches at best `0.5664663114994` (the starting file itself is at `0.5664651690936`; this chain can end slightly above its
   start). It stays far from the object's value: the gain is not a re-polish of the starting file. The NOVELTY
   reviewer's own SLSQP polish of the starting file is reported in `panel/novelty.md`.
5. **Independent checks.** The value was recomputed from the decimal strings of the object file by two separate
   programs, one in exact rational arithmetic and one in multiprecision, and by the checker included here; all agree
   on every digit printed.

The search was exploratory, with no pre-registration. We do not claim the packing is optimal.
