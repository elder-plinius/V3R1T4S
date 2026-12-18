# Panel verdict: REPRODUCE (cell n = 11, claimed count 1883)

context: subagent started through the Claude Code Agent tool with a fresh context, given only a copy of claim/ and the kit's REPRODUCE instruction. The first step was to write and test independent counters from the definition, before opening claim/checkers, claim/thurber or claim/how-built.

## Definition used

"A matching M (a bijection from men to women) is stable if and only if there is no pair (m, w), not matched to each other in M, such that m prefers w to his partner M(m) and w prefers m to her partner M^-1(w)." (Gale and Shapley, 1962; such a pair is called a blocking pair.)

## Own checkers (work/mycount.py, written before any of the claim's code was opened)

- Method A: depth-first assignment of men 1..n. As soon as both members of a pair are assigned, the pair is tested as a blocking pair. A branch is cut only when there is a proven blocking pair, so the search is exhaustive.
- Method B: brute force over all n! permutations (itertools.permutations), with a direct test of all n^2 pairs.
- Method C: breakmarriage enumeration (McVitie-Wilson / Gusfield). It starts from the man-proposing Gale-Shapley matching. Breaking man i is restricted so that no man below i changes partner, which gives each stable matching once. My first version left out that restriction and produced a duplicate on a 2x2 case. The small tests caught it, and I fixed it before the counters were run on the object.
- Tests: hand cases (2x2 instance with two stable matchings; identical lists give 1; cyclic Latin instances n = 2..7 give n). 3000 random instances of orders 1..7, plus 400 Latin-based perturbed instances of orders 4..7 with up to 26 stable matchings. Result: `tests 3006 mismatches 0` and `rich tests 400 mismatches 0 max count seen 26`. All three methods agree on the count and on the set of matchings, with no duplicates.
- work/struct.py (own): hash, permutation check, stable pairs, connectivity of the stable-pair graph, and representability by one score matrix.

## What I ran and the real results

Own code on claim/object.prefs (copied to work/):
- sha256 `9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1`. This matches the claim.
- Every list is a permutation of 1..11: men True, women True.
- Method A: `count=1883 distinct=1883`. Method C: `count=1883 distinct=1883`. Method B, the full pass over all 11! perfect matchings: `count=1883 distinct=1883`. The sets of matchings from A, B and C are byte-identical once sorted.
- claim/matchings.txt: 1883 lines, 1883 distinct entries, each a permutation. Its set equals my set (True).
- Stable pairs: 117. Sorted lengths of the men's stable lists: [10, 10, 10, 10, 11, 11, 11, 11, 11, 11, 11]. Women's: [9, 10, 10, 11, 11, 11, 11, 11, 11, 11, 11].
- Stable-pair graph: 1 component (connected), so the object is not a direct sum.
- Pseudo-Latin, under my reading "one matrix A with man m preferring w to w' iff A[m][w] < A[m][w'], and woman w preferring m to m' iff A[m][w] > A[m'][w]". This is feasible iff the constraint graph on cells is acyclic:
  - full lists: not representable (False);
  - lists restricted to stable pairs: representable (True), as the claim says.
- The claim's pseudo-Latin completion (thurber/represent_fill.py writes it to built/pl_completion_of_candidate_n11_1883.txt in my copy). It holds 121 distinct entries. Read as "men low, women high", it has 1883 stable matchings with the same set as the object (True), counted by my code.
- Bars:
  - I read the poster crop (sources/poster_crop_table_formula.png) myself. It shows 1790 for order 11 under "New Lower Bounds", and 1690 and 1231 in the other columns.
  - I parsed the order-11 ranking table of tables/oeis_a357271_1.txt with my own parser and counted it: 1690.
  - tables/oeis_b357271.txt has `11 1231`.
  - Rebuilt poster instances (built by the claim's poster_instances.py), recounted with my method C: orders 5, 7, 9, 11, 13 give 16, 81, 388, 1790, 8048. Method A on order 11 also gives 1790.
  - Published parts in thurber/parts, counted with my method C, agree with their file names: 1008, 1883, 85, 7698, 9836, 1690, 7123, 81, 365.
- Compositions: all 15 order-11 constructions written to built11/ by fixed_constructions_11.py, recounted with my method C, give exactly the values in records/fixed11.txt. The largest are 1231 (6cross x H(5)), 1064 (DS(3) x H(5) and the 1008-instance x G(1)), 1044 (Ong 81 x G(4)) and 1042 (C10 x G(1), DS(5) x G(1)). None exceeds 1883.
- Trivial edits with my own code (work/edits_own.py):
  - all 1210 single transpositions inside one list of the poster's order-11 instance: largest 1790, 0 above 1790;
  - the same for the order-11 instance of Ong et al.: largest 1690, 0 above;
  - all 6084 restrictions of the 9836 order-13 instance to order 11: largest 1232.

The claim's own commands from REPRODUCE.md, run on a copy in work/cc:
- Section 1:
  - enum_count `n=11 stable_matchings=1883`;
  - rotation_count `order 11: 53 rotations, 1883 down-sets`;
  - naive_all_perms `order 11: 39916800 perfect matchings visited, 1883 of them stable`;
  - blocks_and_lists: all expected lines, identical to REPRODUCE.md.
- Section 2: calibrate.py ends with `CALIBRATION PASS`.
- Section 3: the formula gives 3, 16, 81, 388, 1790, 8048, 35525, 154684, 666498. The poster instances reproduce the formula, with `order 11: 1790 (formula 1790); enumeration recount 1790`.
- Section 4: validate_B ends with `h values reproduced: 23 of 23`. Exactly 1 line is marked NOT REPRODUCED, as documented.
- Section 5: `largest exact count among the constructions above: 1253`, with the five largest recounted (1253, 1231, 1202, 1189, 1131).
- Section 6:
  - restrict12 gives 1080;
  - transpose gives 1790, with 0 above it;
  - restrict13 gives 1232;
  - climb gives 1790, with 0 steps from each start.
- Section 7, run once, 240 s: `BEST base=cross6 k=5 seed=1 mode=pl count=1297 enum_recount=1297`, the same as the claim's expected value.
- Section 8: represent_E gives "full lists: NOT representable; a cycle of length 12". I checked the first edges of that cycle by hand against the lists. represent_fill gives "keeps 1184 of 1210 ... 1883 ... same set: True". The copy in parts/ is the same file as object.prefs.
- Section 9: ops2inst rebuild from how-built/word.txt is `IDENTICAL` to the object's lists, and compare_words.sh ends with `SAME WORD`.

Comparison with claim/records/:
- For calibration_output, poster_instances, poster_formula, validate_B, fixed11, edits_restrict12, edits_transpose, edits_restrict13, edits_climb, represent and represent_fill, the only differences from my output are the wrapper lines in the records: `$ date -u`, the timestamp, the command line (which uses the author's folder names) and `exit status: 0`.
- No difference in any result line. All runs gave identical results, with no sign of non-determinism.

## Mismatches

None in any count, hash or list.

## Not checked, or checked only with the author's code

- **Replay of the search (section 9, optional):** not run, because no compiler is available. compare_words.sh only compares two stored files, so the claim that the search was replayed is not independently reproduced. This does not affect the count.
- **Pseudo-Latin definition:** my test uses my own reading of "pseudo-Latin" as a single score matrix. I did not check this reading against Thurber's paper, and I did not check that every construction of sections 3 to 11 of the paper yields such a matrix. That part of the argument for "not a composition" rests on the claim's statement.
- **"Not a lexicographic product":** accepted from primality only. A lexicographic product of orders a and b has order ab, and 11 is prime.
- **Validation against Table 3 and the order-11 constructions:** only rerun with the author's code (validate_B.py, tlib.py). I recounted the 15 resulting order-11 instances with my own counter, but I did not check that tlib.py builds Thurber's constructions faithfully. I also did not recount:
  - the best values over row and column permutations of H1 (1253, 1202, 1189, ...);
  - the Theorem 2 layouts;
  - the direct-sum lines.
- **Restrictions:** only the 9836 instance was redone with my own code. The other 13 instances (eight of order 12 and five more of order 13) were only rerun with the author's code.
- **Poster rebuild rule:** I could not read the construction rule on the poster screenshots at the available resolution. The order-11 instance with 1790 was built by the claim's code; only its count is my own.
- **Literature and "every composition":** whether 1790 is really the best published value, and whether the composition closure is complete. The claim states these as open limits. The other six searches in records/search11 were also not checked.

pass: true
