# Q12 total domination, p2 reproduction

context: fresh subagent

I read CLAIM.md and sources/target.json first. The definition requires “a partition” that “covers each square exactly once” and “for tdom, every square including members must be attacked by a different member”. I used distinct cells in a common row, column or diagonal regardless of intervening queens. Table 1 in sources/Lauri.txt gives 18–20 for this invariant at 12. The scope is the upper bound alone. Live novelty review is separate.

I wrote the finite enumeration and independent model checker before opening the author's source code. My files are in the accompanying reproduction folder. All input references below are relative to the claim.

## Exhaustive obstruction

My full.cpp enumerates from the empty selection on all 144 cells. The remaining demand is exactly the board minus the union of the selected open neighbourhoods. Empty demand before seven is an immediate counterexample to the minimum-size assertion. For the first outstanding target in row order, every solution extending the selection must contain an available attacker. Branch on its first such attacker in increasing order, excluding that attacker from further selection and all earlier alternatives in its sibling list. This partitions the possible completions without excluding any. At depth six, intersect the pool with every outstanding neighbourhood and emit every member of the intersection as the last queen. No symmetry reduction, marks, minimum size, or saved team list is used in the search.

Two executions agreed byte for byte. Numbers of nodes at depths 0 through 6 were 1, 33, 774, 17,598, 343,191, 6,347,279 and 110,342,307. There was no earlier cover. All 72 resulting sevens were distinct and matched teams.txt after ordering. My verify.py rebuilt every neighbourhood by walking rays, checked every target for each team and counted 64 with one mark and 8 with two.

The marks are the four rotations of each of 1, 13 and 65, indexing from zero. Weight two at each mark and one elsewhere totals 156. Every team has weight at least eight, since every seven meets a mark and anything larger has weight at least its size. Twenty or more disjoint teams would require at least 160. This proves the stated inequality independently of the solver evidence.

## Formula correspondence

Regeneration with regen.sh in a disposable copy matched every byte of all four formulas, both A maps and both models. I then reconstructed all four clause multisets separately in schema.py using row, column, sum and difference line IDs, explicit geometric orbits and threshold splits by desired total. Counts include multiplicities. There were no extra or missing clauses or out-of-range literals.

| Input | Variables | Clauses |
|---|---:|---:|
| proof/A/A19.cnf | 41,585 | 1,072,899 |
| proof/A/A20.cnf | 36,105 | 1,043,995 |
| proof/B/B19.cnf | 37,334 | 157,820 |
| proof/B/B20.cnf | 35,357 | 142,549 |

**A.** The assignment part is exactly one label at each cell plus one open-neighbour disjunction per target and label. Thus a model gives a full partition even if later variables select only part of team zero. Conversely, select a minimum-weight team in any partition and swap it with label zero. Its weight is at most b = floor(156/k), equal to eight at 19 and seven at 20. If it has b cells it avoids every mark, so set the large flag. Otherwise it has at most b−1 cells and the flag can be false. Rotate a member in the least occupied rotation orbit to its least image. This preserves weights and attacks, and no smaller orbit can be occupied by zero.

There are b−2 one-hot slots. Start with that member. In small mode reserve the last slot for its copy. In each remaining free slot, choose the least team member attacking the first uncovered target in degree and index order. Exact hit bits are ORs of the previous hit and current attackers. The ready bits are prefix ANDs of hits. Thus the guard acts only on the first uncovered target and skips the reserved copy. The one-way candidate prefixes can be assigned their actual prefix ORs, excluding no prescribed choice. Each demanded selection is new because the target was uncovered. If demand runs out, repeat the anchor. In that case any repeated anchor pair works. Otherwise at most two members remain after b−2 distinct selections in large mode or b−3 in small mode. Choose them with repetition or anchor padding. Every still-uncovered target is seen by this pair, so its flag is permitted and all other pair flags can be false. Thus any unrestricted partition admits an extension up to relabelling and whole-board rotation.

**B.** A witness forces all five bits of a site's label, so witnesses of two labels cannot coincide. Each label has an open-neighbour witness at every target. Assign every unwitnessed site arbitrarily, retaining all witnessed labels. Adding cells preserves every required attack. This handles unused binary codes and yields a partition. In the reverse direction, select actual witnesses and words everywhere. The eight sites in the two heavy orbits have weight four, eight fringe sites weight three and all others two, giving 312. A minimum-weight label has weight at most 16 at 19 or 15 at 20. Therefore the large size b (eight or seven) permits no heavy site and at most one fringe site, even zero fringe at 19. Permitting one at 19 still admits every required witness. Smaller teams have no fringe restriction. Swap this label to zero and map a member of its earliest occupied dihedral orbit to that orbit's representative by one global board symmetry. The same representative satisfies the earlier-or-equal representative condition for all other members. The weights and attacks are invariant.

For each threshold j, every split of j between the two count children implies the parent threshold, interpreting zero as true. If at least j inputs are true, some such split is reached by induction, and exact truncated thresholds satisfy all implications. Truncation at b+1 suffices. The full selected set is capped at b or b−1 by mode. For each target the non-neighbours, including the target itself, have cap one lower because at least one selected witness sees it. All these constraints follow for the chosen partition. Neither reduction requires that the partition itself be symmetric or that a prior list of teams be complete.

## SAT controls

I checked the full signed literal sequences, all original clauses, and direct board conditions for both stored models and both solver outputs in dedicated/controls. The outputs equal the stored assignments. A has eight teams of seven and eleven of eight. B has twelve of seven, five of eight and two of ten. The decoded boards agree up to relabelling with attempts/rotation/half.txt and attempts/structure/result/board.txt respectively. Each uses every square once and has all 19 labels among the neighbours of each of 144 targets. The 19 runs were guided with the known models, as disclosed in dedicated/PREREG.md. Both exited 10 with only s SATISFIABLE.

## Dedicated verification chain

I followed DEDICATED.md and used the dedicated run only. My evidence.py checked the 43 prior hashes, identical original manifest, tool hashes, five launch records and all 26 inputs, applying the documented path mapping. The historical standalone CaDiCaL digest matches controls/cadical. The direct solver uses dedicated/libcadical.a. The source archive's 81 library compilation units agree with dedicated/build.log. I inspected the build, link, preflight, session, callback and checker sources. The callback suggests decisions, accepts all models, supplies no clauses or propagation, and loads a hint only in control mode. One solve call follows DIMACS loading with proof tracing enabled. The session checks the frozen formula before and after each stage and the solver-produced proof before and after verification. The branch numbers in status are periodic progress samples. The final logs record 1,378,388 and 9,999,633 decisions respectively, both with zero fallback.

The tiny four-clause formula forbids all two-bit assignments. It gave exit 20 and its proof verified at exit 0. The one-clause control admits the printed all-true assignment and gave exit 10. Its deliberately false empty-clause proof was rejected at exit 1 with s NOT VERIFIED.

The four full logs in dedicated/ match their SHA-256 entries in status.json. I checked every verdict line, recorded exits, invocations, job ordering and limits, parsed counts, and file lengths. For each solve the sole verdict was s UNSATISFIABLE with CaDiCaL 2.1.3 result and exit 20. For each corresponding check the sole verdict was s VERIFIED with exit 0. Both binary backward checks report the complete proof length, detection of the empty clause, a completed core summary with zero RAT lemmas, and verification time. Both runs matched the same CNF and proof digests at both stages.

| Chain | SHA-256 |
|---|---|
| proof/A/A20.cnf | c4815c65c0056b099d7b7da6d37ca11a5b2954d3ffa40324ebb8300cfbe24f4c |
| dedicated/A20.drat | 095cc0db4db52f96d391cacb89c7567064bb27144361aa9a143b1df18c8c646a |
| proof/B/B20.cnf | 834f7a17a0dc4626312ee3298a33450243c25bf190a2c16cd2f315333778e845 |
| dedicated/B20.drat | 494c8de955a204ae8caccf2bb9f3b263f22376c228566550afeb6b20d7964f5a |

My shape.cpp also parsed every binary record, checked literal ranges and required a single terminal empty addition. A had 8,685,177,670 bytes, 1,447,846 additions and 1,494,899 deletions. B had 593,529,437 bytes, 10,091,460 additions and 10,000,731 deletions. The displayed DRAT-trim lemma denominators equal these addition counts plus one as specified by dedicated/tools/drat-trim.c line 310. For logical proof validation I relied on the existing full DRAT-trim runs as directed. I did not rerun the solvers or the hours-long proof checks. The independent finite verification reproduced the same upper bound without relying on those runs. No network or submission was used.

pass: true
