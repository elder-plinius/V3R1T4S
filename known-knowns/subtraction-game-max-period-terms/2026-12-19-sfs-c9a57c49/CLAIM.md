id: subtraction-game-max-period-terms

For the normal-play Sprague–Grundy sequence of a one-heap subtraction game, the maximum least eventual period over all 33,554,432 subsets of {1,…,26} containing 26 is A389690(26) = 10400, with the witness and the counts for every period supplied in object/A389690_26.txt.

## Definition

Rui Yao, https://oeis.org/A389690 (status_source). The heap size is i ≥ 0 and the move set is S. A legal move subtracts s in S with s ≤ i. The value g(i) is the least nonnegative integer missing among g(i−s) for all legal moves. With no legal move g(i)=0. Start cycle detection only when 26 consecutive values are present.
## Success criterion

CONFIRMED: the exact value of the next unpublished term (A389689 at n = 25, or A389690 at n = 23), or of any later unpublished term once those are filled, using the entries' own definitions (S ranges over all subsets of {1, ..., n} that contain n; the period is the minimal eventual period, found as the first repeat of the length-n window of outcomes or Sprague-Grundy values), with all of: (1) an explicit maximising set S whose period an independent program recomputes exactly; (2) two independently written exhaustive searches over all 2^(n-1) sets that agree on the maximum AND on the full histogram of periods (number of sets with each period); (3) the term is not yet in the OEIS entry, its b-file or its history at verification time, and is not a value in Flammenkamp's 1997 record list (A389689 at n = 24 and 26..29, and 5296 at n = 30): those count as published although the OEIS entry lacks them. Submitting to OEIS is an action for the human only.

## Partial wins

p1 A correction of a published term: for some n already listed (n <= 23 in A389689, n <= 22 in A389690, or n = 24 and 26..30 in Flammenkamp's 1997 record list), an explicit set S with max S = n whose eventual period exceeds the listed value, confirmed by the OEIS Python program and one independent program.

