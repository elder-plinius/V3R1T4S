# REPRODUCE verdict, cell n = 10 (object.prefs, claimed 1008 stable matchings)

context: I am a subagent started through the Claude Code Agent tool with a fresh context. I was given only a copy of the claim folder (claim/) and the REPRODUCE instruction of the review kit; I saw nothing of how the claim was made. I wrote my own checkers in work/ before opening any of the claim's code.

## Definition used (quoted)

From sources/thurber2002.pdf, section 1 (text extracted with pdftotext): "A matching is a bijection of the men with the women. A matching is defined to be unstable if there is a man and a woman not paired together (under the bijection) who prefer each other to their partners. Otherwise, the matching is defined to be stable."

Pseudo-Latin, Thurber Definition 1: "The pseudo-Latin marriage problem is a subset of the stable marriage problem whose ranking matrices have single element entries. The elements in each row (column) are integers no two of which are the same. ... if the elements in each row are adjusted preserving order to lie in the range from 1 to n, this is the order in which the men corresponding to these rows rank the women. The women's rankings of the men are in reverse order to the order obtained by adjusting the numbers in each column ..."

## My own checkers (work/mycount.py, work/structure.py, work/lexcheck.py)

- Method A: exhaustive backtracking over all bijections, pruning only when a pair whose two endpoints are both already assigned blocks (final status), so nothing is skipped.
- Method B: all n! permutations via itertools, each checked against all n*n pairs, no pruning.
- Tests: Knuth order 2 gives 2, a Latin order-3 instance gives 3; 300 random instances of orders 2 to 7: A equals B on every one.

Run on a copy of claim/object.prefs and claim/matchings.txt (date -u at start: Sun Nov 29 02:24:12 UTC 2026):

```
39a0719f980e99a55b830a1b6b8059db8ee8b9358ef7c12c8d6573a7647bfd79 *claim/object.prefs
7789de1b374e2c76c5d64b366a93a901a9f5e1cd6e8fb77df6ce4c72dcd95e56 *claim/matchings.txt
n = 10 ; all 2n lists are permutations of 1..n
method A (pruned backtracking): stable matchings = 1008 distinct = 1008
method A sorted-set sha256 = 4e0378a2747667635c35c5c0762b404a124fbfb30cf2c79adbcd8e3083a1af15
method B (all permutations): visited = 3628800 stable = 1008
method B sorted-set sha256 = 4e0378a2747667635c35c5c0762b404a124fbfb30cf2c79adbcd8e3083a1af15
file lines = 1008 distinct = 1008 non-stable or malformed = 0 equal to enumerated set = True
```

The sha256 of object.prefs equals the claimed one. Both exhaustive methods give 1008 and the same set, and matchings.txt is exactly that set.

## Structural properties (work/structure.py)

```
stable matchings 1008 ; stable pairs 96 ; component of man 1 has 20 of 20 vertices -> connected, direct sum ruled out
block size 2 : men common partition False ; women common partition False
block size 5 : men common partition False ; women common partition False
pseudo-Latin digraph: 100 cells, 900 order constraints; topologically sorted 28 -> has a cycle (NOT pseudo-Latin)
  shortest cycle found has length 4 : (m4,w5) -> (m4,w8) -> (m9,w8) -> (m9,w5)
```

- Not a direct sum: the graph of stable pairs is connected.
- Not a lexicographic product with blocks of size 2 or 5, on either side. This covers both H[K2] (the doubling) and K2[H].
- Not pseudo-Latin as written. I checked the 4-cycle by hand against the lists. Man 4 ranks w5 6th and w8 7th, so A(4,5) is less than A(4,8). Woman 8 ranks m9 1st and m4 4th, so A(4,8) is less than A(9,8). Man 9 ranks w8 8th and w5 10th, so A(9,8) is less than A(9,5). Woman 5 ranks m4 4th and m9 9th, so A(9,5) is less than A(4,5). That is a contradiction. The claim's tool reports a cycle of length 12 instead. Any cycle is enough, so this is not a mismatch.
- I tested my pseudo-Latin test on the controls: Latin order 3 and Knuth order 2 are representable, and the witness matrix reproduces their lists.

## Bar values in the saved tables

tables/oeis_b357271.txt and the data line of tables/oeis_A357271.html both give a(10) = 1000. tables/oeis_a357271_1.txt holds only orders 7, 9, 11, 13 and 15. The Table 3 of the paper, extracted with pdftotext, has the line "10 1000 G(8) x H(4)". So 1008 is greater than 1000.

## The claim's own commands, rerun on a copy in work/cc

- Section 1 printed the same lines as records/recount.txt, apart from the timestamp and command echo lines: 1008 from all three counters; B1, B2a and B2b ruled out.
- Section 2 ended with `CALIBRATION PASS`.
- Section 3 ended with `h values reproduced: 23 of 23`. Exactly 1 line says NOT REPRODUCED, the declared alternative reading of 10cross as DS(5). Apart from timestamps the output is identical to records/validate_B.txt.
- Section 4 ended with `largest exact count among the constructions above: 1000`. Apart from timestamps it is identical to records/fixed10.txt.
- Section 6 printed `full lists: NOT representable; a cycle of length 12 ...` and `pseudo-Latin completion keeps 880 of 900 list constraints (20 dropped); the completion has 1008 stable matchings; same set of stable matchings: True`.
- Section 8 printed `CLOSURE AUDIT: largest composition value evaluated = 920` and `IDENTICAL`.
- Last date -u: Sun Nov 29 02:27:10 UTC 2026.

I did not rerun the 150-second search of section 5 or the C++ replay of section 9. The search is labelled a search, not a proof.

## Independent spot check of composition values (work/lexcheck.py)

My own lexicographic product, built from the definition and applied to the claim's rebuilt matrices of Thurber's parts:

```
H5.txt : order 5 count 16 | I[K2] 920 | K2[I] 525
H2.txt : order 2 count 2 | I[K2] 10 | K2[I] 10
H4.txt : order 4 count 10 | I[K2] 268 | K2[I] 268
```

- 10 and 268 are Knuth's g(4) and g(8).
- 920 equals the claimed H5pf2 value.
- 525 equals the claimed Theorem 2 value for n=5, k=5.

## Scope and limits

What I verified:
- The claimed value, 1008, by two exhaustive methods of my own that agree.
- The list of matchings.
- That every list is a permutation.
- The not-direct-sum, not-a-product and not-pseudo-Latin properties.
- The table bar of 1000.
- That the claim's construction evaluation is deterministic and matches its records.

What I did not verify:
- I did not reimplement every construction of the paper (10cross, 6cross, the Theorem 2 layouts) from scratch. I spot-checked two values.
- "No doubling of any order-5 matrix exceeds 920" is a search result, and the claim itself says so (limit 3). The claim sentence asserts this only for Thurber's parts and published instances, which I confirmed for H(5).

Whether the composition closure demanded by the criterion is fully covered is the CRITERION reviewer's question. Within the REPRODUCE instruction I found no mismatch, no missing object and no non-determinism.

pass: true
