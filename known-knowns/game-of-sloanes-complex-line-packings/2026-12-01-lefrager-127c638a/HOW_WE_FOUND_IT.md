# How we found it

*Contributor text, unverified.*

1. **Starting point.** `4x42_owhs.txt`, submitted by owhs in pull request #18 of gnikylime/GameofSloanes, open, the best published packing we found for
   (4, 42), coherence `0.6241372717196`. Source: <https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x42_owhs.txt> (sha256 `826a677d7fe7d0f64a487c445551734807ce7529a282c1bad831ef092bb2f934`). Credit for the basin this
   search started from goes to owhs.
2. **Method.** Small Gaussian perturbations (amplitudes around 0.03 to 0.1) of the current best point, each polished
   by log-sum-exp smoothing, an augmented-Lagrangian minimax and an active-set SLSQP, keeping a new point only when
   its coherence went down, and starting again from it. This ran unattended on a separate server, over many rounds.
3. **Result.** The best point reached has coherence `0.6240956396609`, 4.16e-05 below the starting file, with
   231 pairs within 1e-8 of the maximum (the starting file has 244). After the
   last improvement on this cell, the search continued for several hours without finding anything lower.
4. **Independent checks.** The value was recomputed from the decimal strings of the object file by two separate
   programs, one in exact rational arithmetic and one in multiprecision, and by the checker included here; all agree
   on every digit printed.

The search was exploratory, with no pre-registration. We do not claim the packing is optimal.
