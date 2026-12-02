# How we found it

*Contributor text, unverified.*

1. **Starting point.** `4x45_owhs.txt`, by owhs (pull request #18 of gnikylime/GameofSloanes, open), a public file for (4, 45) from pull request #18 of gnikylime/GameofSloanes, open,
   coherence `0.6320647294098`. Source: <https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x45_owhs.txt> (sha256 `ce5e70363907a08ce55d6d1ef4416672729afc287e6845bc876ad4cacdaeb2b2`). Credit for the basin
   this search started from goes to owhs.
2. **Method.** Small Gaussian perturbations (amplitudes around 0.03 to 0.1) of the current best point, each polished
   by log-sum-exp smoothing, an augmented-Lagrangian minimax and an active-set SLSQP, keeping a new point only when
   its coherence went down, and starting again from it. This ran unattended on a separate server, over many rounds.
3. **Result.** The best point reached has coherence `0.6320599453862`, 4.78e-06 below the starting file, with
   256 pairs within 1e-8 of the maximum (the starting file has 256). After the last improvement on this
   cell, the search continued for several hours without finding anything lower.
4. **Control.** Polishing the starting file alone, with no random step (the programs of `how-we-built-it/`, seven
   rounds), reaches at best `0.6320648234989` (the starting file itself is at `0.6320647294098`; this chain can end slightly above its
   start). It stays far from the object's value: the gain is not a re-polish of the starting file. The NOVELTY
   reviewer's own SLSQP polish of the starting file is reported in `panel/novelty.md`.
5. **Independent checks.** The value was recomputed from the decimal strings of the object file by two separate
   programs, one in exact rational arithmetic and one in multiprecision, and by the checker included here; all agree
   on every digit printed.

The search was exploratory, with no pre-registration. We do not claim the packing is optimal.
