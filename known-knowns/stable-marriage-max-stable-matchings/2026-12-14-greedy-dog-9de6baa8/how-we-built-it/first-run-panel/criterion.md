# CRITERION verdict, cell n = 11 (stable-marriage-max-stable-matchings)

context: subagent started through the Claude Code Agent tool with a fresh context, given only a copy of claim/ and the kit's CRITERION instruction. Everything below was rerun on a copy of claim/ in a scratch folder; nothing in claim/ was written.

## The criterion, clause by clause

1. **"explicit preference lists for some n >= 6 (n men and n women, each list a permutation of the other side)"**: met. object.prefs (sha256 printed by my rerun: 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1) has 22 rows, each a permutation of 1..11 (own one-line check printed `22 True`). n = 11.

2. **"counted exactly by two independent methods that agree"**: met. Reruns: `checkers/enum_count.py` printed `n=11 stable_matchings=1883`; `checkers/rotation_count.py` printed `order 11: 53 rotations, 1883 down-sets`. Third, own counter (a plain DFS over partial matchings with incremental blocking-pair checks, written here, sharing no code with the claim): `own DFS counter, object: 1883 stable matchings`; the same counter gives 1790 on the rebuilt poster instance of order 11, so it agrees with the claim's tools on a second object.

3. **"STRICTLY GREATER than the best known value ... the largest count over every instance published for that n"**: met for every source the claim actually read; universality not established. Largest published order-11 value read: 1790, and I read it myself from sources/poster_crop_table_formula.png (row "11": 1231 / 1690 / 1790). 1883 > 1790. The other values (1690 linked instance file, 1231 data line, b-file, A069156; 1044 A371810) are lower. Hidden quantifier: "every instance published ... any paper or preprint" is answered by a literature *sample* (claim limit 5 says so itself). I accept this under the reading "best known = largest value found by a documented check of the named sources plus a literature search at verification time"; no other reading is checkable by anyone.

4. **"... or merged into this repository"**: met as far as the claim's records show: merged packages for this target are n = 13 and 15 only; none for n = 11 (TABLE_RECORD.md). I did not access the repository (outside my room); this rests on the claim's record. Their restrictions to order 11 were evaluated (see 6).

5. **"AND over every composition of such instances (doubling ..., other products, and Thurber's compositions)"**: this is the hard clause and it is met only for a finite evaluated family, not for "every".
   - Doubling / lexicographic product: impossible at prime order 11 (a factor of order 1 is the other factor). Accepted.
   - Direct sums: the count of a direct sum is the product of the counts; max over published values 1000 (1008 with the unmerged order-10 instance, which is not a bar). Accepted.
   - Thurber's compositions X x H(k) and the Theorem 2 layout: evaluated by thurber/tlib.py. That code reproduces Table 3 of the paper in my rerun (`h values reproduced: 23 of 23`, plus 6472, 6720, 20176, 456300, 3419680, 3506880 and I(2..16); the one NOT REPRODUCED line is the deliberately wrong alternative reading of 10cross). The ambiguous readings (H(7)'s H1 permutation applied to rows, 10cross as the cross pattern) are forced by the paper's numbers, as the validation shows (the row reading of the H(7) permutation gives 25011, the column reading 24926). The partial-copy choice (first rows/columns) is not forced by any number at order 11; it is a choice.
   - Stretched figure: the claim's sentence calls 1253 the "largest construction of Thurber with his parts or with the parts published since". 1253 is only the largest *evaluated* one, with H1 = H2 and H1 a row-only or column-only permutation of H(k). My own check lets H2 differ from H1 (the paper itself names H1 and H2 separately) and finds **1328** for 6cross x H(5). So "every composition" in the claim is a sample, and 1253 is not the composition closure of Thurber's layout even with his own parts. It is still far below 1883.
   - Poster construction: its order-11 instance (1790) is itself counted in the bar; the poster's rule with any published order-10 part (only 1000-instances are published) cannot exceed what was read.

6. Trivial edits are not named in the criterion, but were checked: restrictions of order-12 and order-13 instances (max 1080 and 1232) and single transpositions in published order-11 lists (none above the instance). My reruns reproduce these records line for line (only the date/command header lines differ).

7. **"The claim must say whether its object is a composition and name its parts"**: met; it says not a composition (connected stable-pair graph, prime order, full lists not pseudo-Latin) and states openly that a pseudo-Latin instance with the same 1883 matchings exists, so the pseudo-Latin test separates objects only. Non-subsumption therefore rests on the numeric gap, not on that test: no composition of published parts that anyone evaluated comes near 1883 (largest I found: 1328).

8. **"One cell per claim"**: met (n = 11 only). **Conjectured-exact clause**: n = 11 is not conjectured exact; not triggered (an extra recount was done anyway).

## Hidden quantifiers and stretched definitions

- "every instance published": a sample of sources (claim limit 5).
- "every composition": a finite family; H1/H2 freedom of Thurber's layout only partly scanned by the claim; my scan raised the evaluated maximum from 1253 to 1328.
- The claim's one-sentence statement presents 1253 as "largest construction of Thurber with his parts or with the parts published since": wider than the evidence; it should read "largest evaluated".
- The poster instances are rebuilt from a screenshot rule; the reading was chosen because it reproduces the poster's formula values for orders 5 to 15 (my rerun: counts [16, 81, 388, 1790, 8048, 35525] under the "men rows = ranks" readings). The bar 1790 itself is read from the poster table, so it does not depend on this reading; only the poster parts used inside compositions do.
- Partial-copy rule of the layouts: a choice the paper does not force at order 11.

## What I reran (real output)

- enum_count.py and rotation_count.py on object.prefs: 1883 and 1883 (53 rotations).
- thurber/validate_B.py: identical to records/validate_B.txt except the header lines; `h values reproduced: 23 of 23`.
- thurber/poster_instances.py: identical to records/poster_instances.txt except headers; `order 11: 1790 (formula 1790); enumeration recount 1790`.
- thurber/fixed_constructions_11.py: identical to records/fixed11.txt except headers; `largest exact count among the constructions above: 1253`.
- thurber/edits_11.py restrict12 / transpose / restrict13: identical to the records except headers; 1080, 1790, 1232.
- Not rerun: the 240-second searches, the climb, the C++ replay, naive_all_perms.py.

## Own checks (not made by the claim)

1. Independent DFS counter written here: object 1883; rebuilt poster order-11 instance 1790.
2. Every split N + k = 11 in Thurber's layout with the corner larger than the base (k > N), every listed published part on both sides: largest 1064 (G(1) with the unmerged 1008), 1040 (G(4) with Jo's 85 as corner), all others lower.
3. Joint row x column permutations of H1 = H2 (all 14400 for k = 5, all 576 for k = 4): 6cross x H(5) 1253, DS(3) x H(5) 1189, Ong 81 x G(4) 1202, 6cross x poster order-5 1142 (the claim had 1131 for the latter with single-axis scans).
4. H2 independent of H1 (H1 fixed at the best joint permutation, H2 over all row x column permutations): 6cross x H(5) **1328**, Ong 81 x G(4) 1221.
5. Coordinate ascent over (H1, H2) from the identity for eight base/corner pairs: largest reached 1257 (a search; it stalls below the 1328 of check 4).
Every composition value I could produce stays at least 555 below 1883.

## Decision

The count is exact and triple-checked; 1883 > 1790, the largest published order-11 value read; every composition and edit of published instances evaluated by the claim or by me is at most 1328. The criterion's "every published instance" and "every composition" are met only under the reading "every value found in the documented sources, and the named composition families evaluated with all listed published parts", not literally. I take that reading because no literal reading is verifiable by anyone and the margin over every evaluated composition is large; under it this is a genuine, non-subsumed win. The claim's figure "1253" must not be quoted as the largest Thurber construction.

confirmed_scope: The order-11 instance in object.prefs has exactly 1883 stable matchings (three independent counters agree), which exceeds 1790, the largest order-11 value in the sources read (the 2025 poster of Haselman, Rockwell, Eilers and Marks; OEIS A357271 and its linked file; Thurber 2002), and exceeds every evaluated composition of published instances (Thurber's layouts with the parts of 2002 and later, including independent row and column permutations of H1 and H2, largest found 1328), direct sums and single-list or restriction edits, while it is not established that no unread publication or unevaluated composition or edit reaches 1883, nor anything about the maximum for n = 11.

pass: true
