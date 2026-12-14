# CRITERION verdict, cell n = 11, object.prefs (sha256 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1)

context: subagent started through the Claude Code Agent tool with a fresh context, given only a copy of claim/ and the kit's CRITERION instruction. All programs were run on a copy of claim/ in a scratch folder; claim/ was not written.

## The criterion, clause by clause

1. "explicit preference lists for some n >= 6 (n men and n women, each list a permutation of the other side)".
   Met. object.prefs has 11 + 11 lines; my own counter asserts that every list is a permutation of 0..10 before counting, and it passed.

2. "number of stable matchings, counted exactly by two independent methods that agree".
   Met. Rerun: checkers/enum_count.py `n=11 stable_matchings=1883`; checkers/rotation_count.py `order 11: 53 rotations, 1883 down-sets`; checkers/naive_all_perms.py `order 11: 39916800 perfect matchings visited, 1883 of them stable` (39 s); and a backtracking counter I wrote for this review (work/mycount.py, no shared code) `stable matchings 1883`. checkers/calibrate.py rerun: `CALIBRATION PASS`. sha256 of object.prefs as computed: 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1. n = 11 is not one of the values conjectured exact on A357271 (6, 8, 10, 12, 16), so the extra-recount clause is not triggered (an extra recount exists anyway).

3. "STRICTLY GREATER ... than the best known value for that n at verification time".
   Met against 1854. 1883 > 1854. I counted the published Zenodo instance (tables/zenodo_24671970_package/instances/cert_n11_1854.txt, sha256 71ed357d0159b496929332477a75be04616079b8670642c100b606a4db810807) both through the claim's converter (1854 by enumeration, `52 rotations, 1854 down-sets`, converted file identical to thurber/parts/atashbar_n11_1854.prefs) and with my own parser reading the lists printed in that file directly: 1854. Also by my counter: Ong et al. file instance 1690, poster order-11 instance (rebuilt) 1790, Zenodo order 10: 1008, order 9: 420, Knuth order 4: 10.

4. "the best known value is the composition closure ... the largest count over every instance published for that n ... or merged into this repository".
   Met only for the publications actually found. Published order-11 values found: 1854, 1790, 1690, 1231 (A357271, b-file, A069156), 1044 (A371810). Merged in the repository: none at n = 11 (TABLE_RECORD.md; calibration/merged holds orders 13 and 15 only). "Every instance published" is in fact a literature sample, and the first run of this very cell missed the 1854 record. Checking the literature is the NOVELTY reviewer's task; I take the found set as the bar and say so in the scope.

5. "AND over every composition of such instances (doubling ..., other products, and Thurber's compositions)".
   Doubling and lexicographic products cannot give order 11 (prime). Thurber's compositions at order 11 are additive splits a + b with layouts of sections 7 to 11 and Theorem 2. Rerun: thurber/validate_B.py reproduces Table 3 (`h values reproduced: 23 of 23`, plus 6472, 6720, 20176, 456300, 3419680, 3506880 and I(2..16); the one `NOT REPRODUCED` line is the deliberately wrong reading of 10cross as DS(5), and the reading that is used reproduces 456300). The paper's own order-11 entry h(11) = 1231 (6cross x H(5)) comes out of the same code, so the implementation is anchored on the paper's numbers rather than chosen to suit the claim. fixed_constructions_11.py rerun: `largest exact count among the constructions above: 1253`, identical to records/fixed11.txt apart from timing lines. zenodo_11.py compose rerun: H(9) x G(2) with the 420 instance 900, all 16 (H1, H2) pairs at most 958; 1008 instance with G(1) 1086 in both layouts; direct sums 840 and 1008 (identical to records/zenodo_compose.txt). edits_11.py rerun: restrictions of order-12 instances at most 1080, of order-13 instances at most 1232. The (H1, H2)-independent scans (largest 1256 exhaustive for order-4 corners, 1328 for order-5 corners) were NOT rerun; I rely on records/first_run/h1h2/ for them, and the order-5 corner value is a search, not a maximum.
   Finding: every composition that was evaluated is at most 1328, far below both 1854 and 1883, so the bar is set by the published 1854 instance. "Every composition" is literally not exhausted (order-5 corner pairs searched; lower-count parts not in every layout; restrictions of order >= 14 not done). The reading under which this clause is met: "best known value" = the largest count among the instances found and among all compositions whose counts are known or were evaluated, where the evaluated families cover every composition type that yields order 11 with the best published part of every order. Under a reading in which every member of every composition family must be enumerated, no claim at any n could pass; the bank's own words "best known value" support the first reading, and the gap (1328 vs 1854) is large. I accept this reading and treat it as a pass on this clause, with the unevaluated part named in the scope.

6. "The claim must say whether its object is a composition and name its parts; a composition of known instances alone is not a claim".
   Met. The claim says "not a composition". Rerun: represent_E.py `full lists: NOT representable; a cycle of length 12`, represent_fill.py `the completion has 1883 stable matchings; same set of stable matchings: True` (so the pseudo-Latin argument separates the object from Thurber's outputs as an object, not its set of stable matchings, as the claim itself says). Stable-pair graph connected (enum/rotation output of the claim; not a direct sum), 11 prime.

7. "Values in unmerged pull requests are not bars" / "One cell per claim".
   Met: one cell; TABLE_RECORD.md lists no pull request for n = 11.

## Is it a local polish of the published 1854 instance? (the "non-subsumed" question)

Rerun of zenodo_11.py word / lists, output identical to records/zenodo_word.txt and records/zenodo_lists.txt: replacements 2808 words largest 1854; deletions 52 largest 1834; insertions 2915 largest 1854; adjacent swaps 51 largest 1854; 1210 single transpositions largest 1854 (14 keep 1854); 16940 two-move edits largest 1854. Single transpositions of the 1790, 1690 and 1231 instances: 0 above their own value.
These scans cover one-event word edits and one transposition, and two transpositions only through the 14 neutral neighbours. A literal reader would also call "a few transpositions anywhere" a trivial edit, and the scans do not cover that. My own check (below) addresses it from the other side: how far the object is from the 1854 instance under any relabelling.

## Hidden quantifiers and stretched definitions found

- "every instance published": a literature sample (failed once on this cell).
- "every composition": enumerated families; the order-5-corner (H1, H2) value is a search; not every published part in every layout; no restrictions from order >= 14.
- "every edit" (claim's own wording is correctly scoped to "that was evaluated"): two-event word edits and arbitrary two-transposition edits not scanned.
- "not pseudo-Latin": true of the lists as written only; a pseudo-Latin instance with the same 1883 matchings exists.
- "not a relabelling of a published order-11 instance": established only for the published instances found (the counts differ).
- The date of discovery before the Zenodo record is a statement only; it does not affect the criterion.
- The one-sentence claim is worded "every composition and every edit ... that was evaluated", which matches the records; I found no number in it wider than the reruns.

## Own check: distance to the 1854 instance up to relabelling (work/distance2.py, work/make_controls.py)

Distance = total Kendall-tau distance over the 22 lists, minimised over relabellings of men and women (women's labels tied to the men's through the man-optimal matching; both sides orientations), exactly over all relabellings that fix both extremal matchings when the cycle types allow it, plus simulated annealing otherwise. Controls built from the 1854 instance by a random relabelling and k random adjacent transpositions (seed 7):
- k = 0 (count 1854): distance 0 found (exact and annealed).
- k = 5 (count 1618): 3. k = 15 (count 662): 13. k = 40 (count 100): 36 (annealed; 40 restarts x 4000 steps, seed 11).
- object.prefs vs 1854 instance: the woman-optimal structure differs (cycle type [5, 6] vs [3, 4, 4], so no relabelling fixes both extremal matchings); best distance found 262 (sides kept) / 257 (sides swapped), 40 restarts x 4000 steps, seed 11.
- Unrelated pairs for scale: poster 1790 vs 1854: 341 / 301; Ong 1690 vs 1854: 280 / 314 (6 restarts x 1500 steps).
The search recovers planted near-copies at distance <= k, and it places the object at the distance of unrelated published instances. This is a search (an upper bound on the minimum distance), but together with the exhaustive one-event scans it supports that the object is not a small edit of the 1854 instance.

Also own: independent counter (work/mycount.py), results listed under clause 2 and 3.

## What was not rerun

The 9-minute (H1, H2) scans, the seven 240-second searches over parts, the greedy climb, the poster-formula record and the C++ replay of the search (records/first_run/): relied on as records.

## Decision

Clauses 1, 2, 3, 6, 7 are met literally. Clause 4 is met for the publications found (a sample). Clause 5 is met under the reading stated above ("best known value" = largest known or evaluated value, with all composition types for order 11 evaluated and the order-5-corner pairs searched); every evaluated composition is <= 1328, so the effective bar is 1854, and the object exceeds it by 29. The object is not a composition and not a one-event or single-transposition edit of the 1854 instance, and my distance check places it as far from that instance as unrelated published instances are. I judge this a genuine, non-subsumed win under that reading.

confirmed_scope: The order-11 instance object.prefs (sha256 9de6baa8e3d9252d4577002b91836f671c3f4abe182e7118d00f0379ead0f8f1) has exactly 1883 stable matchings by four agreeing counters, which is strictly more than 1854, the largest published order-11 count found (T. Atashbar, Zenodo DOI 10.5281/zenodo.24671970), and more than every composition (largest 1328, a search value) and every edit of published instances that was evaluated, and it is no one-event edit or single transposition of that 1854 instance; not established are the absence of a larger unfound publication, of a larger composition outside the evaluated families or searches, or of a larger multi-step edit, and anything about the maximum for n = 11.

pass: true
