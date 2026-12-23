id: subtraction-game-max-period-terms

status_source: https://oeis.org/A389690

NUMERICAL. Among all 268435456 subtraction sets with largest move exactly 29, the maximum least eventual Sprague-Grundy period is 18090, attained precisely by the sets {2,5,7,9,11,15,17,22,23,24,25,27,29}, {2,5,7,9,11,17,21,22,23,24,25,27,29}, with the complete period distribution in object/A389690_29.txt.

## Success criterion

CONFIRMED: the exact value of the next unpublished term (A389689 at n = 25, or A389690 at n = 23), or of any later unpublished term once those are filled, using the entries' own definitions (S ranges over all subsets of {1, ..., n} that contain n; the period is the minimal eventual period, found as the first repeat of the length-n window of outcomes or Sprague-Grundy values), with all of: (1) an explicit maximising set S whose period an independent program recomputes exactly; (2) two independently written exhaustive searches over all 2^(n-1) sets that agree on the maximum AND on the full histogram of periods (number of sets with each period); (3) the term is not yet in the OEIS entry, its b-file or its history at verification time, and is not a value in Flammenkamp's 1997 record list (A389689 at n = 24 and 26..29, and 5296 at n = 30): those count as published although the OEIS entry lacks them. Submitting to OEIS is an action for the human only.

## Partial wins

p1 A correction of a published term: for some n already listed (n <= 23 in A389689, n <= 22 in A389690, or n = 24 and 26..30 in Flammenkamp's 1997 record list), an explicit set S with max S = n whose eventual period exceeds the listed value, confirmed by the OEIS Python program and one independent program.

## Definition

In normal play one subtracts a single allowed positive move from a nonnegative heap without going below zero. Starting at heap zero, g(i) is the least nonnegative integer absent among g(i−d) over the legal moves d. Compare complete windows (g(i), …, g(i+28)) in increasing i. If the first duplicate is the window at j repeating the one at i, the least eventual period is j−i. Each set contributes once. A histogram row gives a positive period and the number of sets having exactly that period. The separate win/loss sequence retains only whether g(i) is zero.

[Definition and program](https://oeis.org/A389690/a389690_2.txt) · [Source comparison](the-record-we-beat/A389690.md) · [Commands and file formats](REPRODUCE.md)
