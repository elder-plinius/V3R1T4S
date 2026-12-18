# How we found it

*Contributor text, unverified.*

1. **Starting point.** `5x38_bmea.txt`, by bmea (GitHub TheBenMeadows) (pull request #20 of gnikylime/GameofSloanes, open), the best published packing we found for (5, 38),
   coherence `0.4999809988400`. Source: <https://raw.githubusercontent.com/TheBenMeadows/GameofSloanes/cd4bf5ea596b70c1eb9c65e4cad5903018f3e1ca/SubmittedPackings/5x38_bmea.txt> (sha256 `386918bcc87c79220d9738c9244850bae315e9f8f5b1bcc547f274870bbc9642`). Credit for the basin
   this search started from goes to bmea (GitHub TheBenMeadows).
2. **Method.** Small Gaussian perturbations (amplitudes around 0.03 to 0.1) of the current best point, each polished
   by log-sum-exp smoothing, an augmented-Lagrangian minimax and an active-set SLSQP, keeping a new point only when
   its coherence went down, and starting again from it. This ran unattended on a separate server, over many rounds.
3. **Result.** The best point reached has coherence `0.4999780767483`, 2.92e-06 below the starting file, with
   281 pairs within 1e-8 of the maximum (the starting file has 272). After the last improvement on this
   cell, the search continued for several hours without finding anything lower.
4. **Control.** Polishing the starting file alone, with no random step (the programs of `how-we-built-it/`, seven
   rounds), reaches at best `0.4999807241148` (the starting file itself is at `0.4999809988400`; this chain can end slightly above its
   start). It stays far from the object's value: the gain is not a re-polish of the starting file. The NOVELTY
   reviewer's own SLSQP polish of the starting file is reported in `panel/novelty.md`.
5. **Independent checks.** The value was recomputed from the decimal strings of the object file by two separate
   programs, one in exact rational arithmetic and one in multiprecision, and by the checker included here; all agree
   on every digit printed.

The search was exploratory, with no pre-registration. We do not claim the packing is optimal.
