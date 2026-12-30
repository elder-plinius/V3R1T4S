# Claim
target_id: alternating-sign-hypermatrices-a144017-n7
tier: full success criterion

Claim: A144017(7), the number of 7 x 7 x 7 alternating sign hypermatrices, is exactly 57106401448859236 (object/witness.json).

## Success criterion (verbatim)
The exact integer A144017(7), not in the DATA when re-fetched immediately before claiming. It must come from two independent runs that agree exactly, using different methods (for example the partial-sum DP vs a corner-sum or meet-in-the-middle count, or the same DP under a different layer order). The same code must reproduce a(0)..a(6).

## Verification method (verbatim)
Skeptic: run an independent brute force for n <= 5 and the claimant's DP for n = 6 (minutes). Recompute a(7) modulo a fresh prime, or recompute the forward and backward counts of a random sample of middle-layer states and check the meet-in-the-middle sum.

## Status source
https://oeis.org/A144017

## Table record
OEIS A144017 DATA on 2026-12-30: 1,1,2,14,924,852960,27729279360 (a(0)..a(6)), last modified 2026-02-11.
