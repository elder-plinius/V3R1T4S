# One exact enumeration of A389690(26)

frozen: 2026-12-19T00:42:42Z

CONFIRMED: the exact value of the next unpublished term (A389689 at n = 25, or A389690 at n = 23), or of any later unpublished term once those are filled, using the entries' own definitions (S ranges over all subsets of {1, ..., n} that contain n; the period is the minimal eventual period, found as the first repeat of the length-n window of outcomes or Sprague-Grundy values), with all of: (1) an explicit maximising set S whose period an independent program recomputes exactly; (2) two independently written exhaustive searches over all 2^(n-1) sets that agree on the maximum AND on the full histogram of periods (number of sets with each period); (3) the term is not yet in the OEIS entry, its b-file or its history at verification time, and is not a value in Flammenkamp's 1997 record list (A389689 at n = 24 and 26..29, and 5296 at n = 30): those count as published although the OEIS entry lacks them. Submitting to OEIS is an action for the human only.

Partial win listed for reference only. A correction of a published term: for some n already listed (n <= 23 in A389689, n <= 22 in A389690, or n = 24 and 26..30 in Flammenkamp's 1997 record list), an explicit set S with max S = n whose eventual period exceeds the listed value, confirmed by the OEIS Python program and one independent program.

## Decision

Measure only A389690 at maximum move 26 for this claim. Compute the exact minimal eventual period for each of the 33554432 sets containing move 26. Independently enumerate with two separately written programs using different representations and ways of identifying repeated complete states. For each, cover every lower mask from 0 inclusive to 33554432 exclusive without skipping, wrapping or a statistical extrapolation. Compare positive-count histograms sorted by period, maxima, multiplicity and least maximizing mask. Require exact equality throughout. Any incomplete run or mismatch disqualifies the claim. Verify one maximizing set with the linked Rui Yao sg_eventual_period and with reference.py, including agreement on its transient. Validate all smaller n through 25 with the same two programs, checking every count and the maxima quoted in BRIEF.md. Check the prior histogram at 23 against the published object.

The threshold for novelty is an exact fill of this previously absent cell, irrespective of the numerical maxima of other cells. Check the OEIS entry, b-file, entire history, literature, relevant sources, release assets and project submissions. Reject any prior public value or stale claim of priority, and require the preceding terms to be filled. Use one object only. Record any check that cannot be completed. A panel must rule independently. No comparison with smaller n as if monotonic.

null_test: not needed because this is an exact exhaustive finite count of a deterministic state recurrence, not statistical detection of a period in observations or a scored search against chance. A repeated full state proves recurrence by equality. There is no sampled or fitted period. The same distinction is made by the accepted A389690(23) preregistration.

As an additional independent diagnostic only, check 400 randomly drawn legal move sets at n=26 against the same exact period and mask interfaces in both programs and reference.py. Draw with Python Random(389690).sample(range(33554432),400). Test all, no postselection. Require identical periods on every input. These are regression cases, not evidence for the maximum. No empirical benchmark or fitted score.

## Time

Light run started at 00:39:30 UTC. Stop starting new lines at 01:27:30 UTC and finish by 01:39:30 UTC. Two lenses, no repairs to a flawed claim. Serial computational jobs by default. Record chunk completions. A timeout is never an exclusion.
