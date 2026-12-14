# Preregistration for the Lean verification run

Frozen at 2026-12-14T19:01:30Z. The numerical claim and its written argument were already public in [draft #1462](https://github.com/elder-plinius/V3R1T4S/pull/1462), and the Lean sources already existed. This registers the fresh package test before running it. It makes no retrospective claim about the discovery.

## Proposed criterion for brouwer-mixed-upper-bounds

For one mixed cell, prove N(m,n,d) ≤ U for an integer U with L ≤ U < H, where [L,H] is the interval in Brouwer's live table and notes rechecked immediately before the claim. Supply a reproducible exact check for unrestricted codes. The step from the computation to the bound must be an exact citation of a published theorem whose hypotheses the computation verifies, or a machine-checked proof in Lean, Rocq or Isabelle. A new written derivation needs peer review first. Check the literature and public results on the day of the claim for equal or stronger established bounds, including consequences of other cells.

## Fixed test

Run `sh verify-it-yourself/run_checks.sh` in a clean copy. Require the pinned Lean build, a typed application to the literal mismatch count for one bit and eight ternary letters with minimum distance at least three and conclusion at most 656, only propext, Classical.choice and Quot.sound, and kernel replay of every proof module. Require exact agreement with direct counts for all ordered pairs at ternary lengths zero through three and two complete rows at length eight. Reject a corrupted dependency manifest and require Lean to reject changing 656 to 655 in the same proof. Check that 656 lies in the recorded interval and strictly below its upper endpoint. Check the table again in the novelty review.

null_test: not needed because this is a deterministic universal proof and a comparison with a table entry, with no statistical or search claim.
