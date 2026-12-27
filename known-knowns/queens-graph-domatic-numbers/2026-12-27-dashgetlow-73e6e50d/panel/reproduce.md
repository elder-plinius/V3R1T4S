# Independent reproduction of the proposed upper bound
context: fresh subagent

I took the following definition from `claim/CLAIM.md` before opening the author's code.

> The domatic number dom(Q_n) is the largest k such that the squares of the n x n chessboard split into k disjoint sets, each dominating the queens graph (every square holds a queen of the set or is attacked by one). idom requires each set to also be independent; tdom requires total domination.

> For a partition: check it covers each square exactly once; for each class, check every square is in the class or shares a row, column or diagonal with a class member (for tdom, every square including members must be attacked by a different member; for idom, no two members attack each other).

## Scope and method

I audited the mathematical exclusion for the finite, ordinary queens graph and the required computational controls. I used only the submitted `claim/` material, without network access. The saved `sources/Lauri.txt` gives 18–20 in the corrected idom row at 12 and the saved A292192 entry concerns ordinary domatic numbers. A live priority, eligibility or later-literature check is outside this reproduction.

The first program I wrote, `panel/reproduction/definition.cpp`, used only the quoted definition. I wrote it before opening the supplied code. I renamed a function that collided with the C++ standard library during compilation. My enumerator branches on the next occupied row and square in increasing order. It carries the union of closed neighborhoods, indexed by row-major square number. Rejecting a square already in that union excludes exactly a repeat or an attack. Each independent set has at most one square per row and hence a unique branch. A full union means domination and precludes any further independent extension. The independent literal test at each hit checks every pair and every square again. Across all sizes through eight, I found 0 classes at sizes 0–6, 840 at seven and 287,088 at eight.

## Why this covers arbitrary partitions

At least seven squares per class rules out 21 or more since 21 × 7 = 147. Twenty classes would spend just four squares beyond the minimum. The possible increments are 4, 3+1, 2+2, 2+1+1 and 1+1+1+1. In particular one can always select sixteen size-seven classes. The four remaining classes partition 32 squares, each has size at most 11, and at least two have size at most eight since 7+9+9+9 exceeds 32. No assumption about merging classes or board invariance is used.

In `claim/attempts/packing/code/rows.cpp` the column and two diagonal masks track forbidden positions in each unoccupied row, including skipped rows. In `pivot.cpp` the recursion chooses an undominated square and splits by the first available queen in its closed neighborhood. Removing earlier choices makes the branches disjoint and removing the chosen neighborhood enforces independence. At the last placement the intersection over remaining demands is exact. These are distinct complete routes to the catalogues.

### Coverage of the sixteen-class packings

Regard size-seven classes as vertices and disjointness as adjacency. In `clique.cpp`, at a node needing d further vertices, each greedy round removes a family of mutually intersecting classes, since every class compatible with a selected member is dropped from the current round. At most one member per family can enter a packing. After d−1 rounds any solution must contain a leftover vertex. Branching on each such vertex, deleting earlier branch choices and intersecting with its adjacency list, retains every feasible extension exactly once at that node. Too few candidates is a valid cut. Index ranges fit the selected word count and the last partial word is masked to indices below the root.

The eight rotations and reflections preserve all attacks, domination and disjointness. The order removes whole orbits with the designated representative first and highest ranked. Take the first orbit encountered by a desired packing and move any one of its members in the packing to the representative. All remaining members have lower rank since each orbit is invariant under these actions. Thus all other members stay eligible, including any from the same orbit. This works even for a packing with no symmetry.

In `family.cpp` first-fit bins also contain pairwise intersecting classes. In the partial binning bound each unprocessed vertex can add at most one bin. A d-clique must have its last member in bin d or later. For each possible last member the recursion keeps exactly its earlier compatible vertices, with no symmetry restriction. The list sentinel 65535 is read as −1 by the signed 16-bit cast in the target compiler. The queue and bin arrays accommodate all 840 entries. For an efficient exhaustive check of the full B file I use the complete A regeneration, expand every orbit, and compare with every B record as unordered sets of sixteen indices. I also recompiled the B generator and exercised its three-class test against every triple from the first 190 classes. The small test alone would not establish coverage.

### Encoding A

`claim/attempts/cover/code/residual.cpp` starts with all 144 domination demands and the 32 free squares as choices. As in the neighborhood split above, selecting the first hit of the least-supported demand covers each valid residual class once. The bound 11 cannot discard a completion. As an independent check `claim/checks/overlaps.cpp` instead enumerates maximal cliques in the nonattack graph on the 32 squares. Maximality is necessary because the class dominates the free squares. Either the clique contains the pivot or it includes a non-neighbor of that pivot, otherwise the pivot could be added. The excluded set prevents duplicates. The additional whole-board coverage test enforces global domination.

In `claim/proof/A/table.py`, the four line families have disjoint IDs 0–11, 12–23, 24–46 and 47–69. Pair exclusions give independence and each line flag is equivalent to occupancy. Requiring one occupied line at every square for every residual class gives domination, including on the prefix. Each square has at most one residual class and its union bit is equivalent to membership in one. The activation tree forces at least one prefix, whose twelve row patterns force exactly the complement of its union. Multiple active prefixes cannot create a spurious solution because any one suffices. Shared pattern variables are keyed by the actual signed literals.

The support filter removes a class of size s only if s plus three times the local minimum exceeds 32. Every class of a genuine completion is in this list before filtering, so this inequality is necessary. Empty domains correctly disable a branch. The support implications require containment, which is sufficient because an independent class cannot strictly contain a dominating one. Conversely set the selectors along one path, its exact row pattern flags, its four support flags and the actual membership, line and union flags. All other optional activations can be false. Thus this CNF is satisfiable exactly when a completion exists for some represented prefix.

### Encoding B

`claim/proof/B/pairs.cpp` scans all catalogued sevens and eights whose first square is free and whose masks avoid the prefix. Every admissible team must pass both tests. It takes all disjoint unordered pairs and sorts the resulting eighteen class indices. This loses only order. The two-small-class bound ensures that each proposed 20-partition extends some such branch. In `claim/proof/B/color.py` each branch has its own variables. A true selector requires a color at each free square, at most one is allowed, and every attacking pair forbids equal colors. Every closed neighborhood on the full board must contain a square of each remaining color. These are exactly the two missing independent dominating classes. One selector must be true. Conversely one completion supplies a satisfying assignment with all other branches false, as the unguarded clauses there are all negative. A and B use different domain computations, prefix enumeration and SAT representations. Their common trusted inputs include the graph definition, compiler and verification tools. The DRAT traces certify only the emitted formulas. The enumeration arguments and checks above are needed for the reduction.

## Exhaustive observations

* Recompiling the two catalogue programs produced exactly the saved binary files. Both seeded regeneration and comparison to the supplied 19-class witness succeeded. Its class sizes are eight sevens and eleven eights. Independent validation found zero attacks within classes and zero missing square/class demands.
* The complete invocation `./clique 16 0 105 0 attempts/packing/A16.bin` visited roots 0 through 104 and reproduced all 34,414 records byte for byte. There are 28,606 distinct orbits, of which 28,090 have size 8, 491 size 4 and 25 size 2. Expanding gives 226,734 packings and 215,182 distinct unions. The complete B list agrees exactly, with no omissions, duplicates or extras. The small B test had 58,607 triples.
* The residual search reproduced the exact support file with 264,633 options over all prefixes, split by size 7 through 11 as 136, 29,487, 184,409, 49,828 and 773. No four-class exact cover appeared. The maximal-clique check matched every list. After the size filter, 34,411 prefixes leave a square unavailable. In the other three, two squares with unique supports force different, intersecting classes. The zero-based witnesses are prefix 12419, squares 29 and 53 overlapping at 103, prefix 33308, squares 3 and 14 overlapping at 72 and 100, and prefix 33980, squares 29 and 69 overlapping at 134.
* The independent pipeline B pair generator scanned all 226,734 packings and found 4,264 with a further disjoint small pair, giving 7,040 distinct 18-class prefixes. Each contains sixteen sevens and two eights. The output was byte-identical to the saved file.

## Controls and certificate protocol

For whole-board 19, both encoders use the empty prefix and all 19 residual classes. Their 144 sign changes each are fixed, invertible substitutions of variables by their negations on every occurrence. They aid phase selection without fixing a value. In A's slice there are 216 prefixes, each leaving four classes, including four from shuffled valid classes. A samples the other prefixes from the 20 search. B drops the final team of each of its 7,040 prefixes, adding a known 17-team prefix and leaving two classes in each case. The slices are positive controls only. General 19 feasibility is also tested by both whole-board encodings.

I used the supplied CaDiCaL 2.1.3 with `-q --plain --forcephase --no-phase` for the four positive controls and `-q` with a fresh proof path for the two upper tests. The shell checks solver exit status 10 for SAT or 20 for UNSAT, solver output against the archived output, each control's model against all DIMACS clauses, and the resulting grids against the saved grids and the definition checker. For certification it runs the supplied drat-trim separately on each newly produced proof and each archived proof, requiring status 0 and `s VERIFIED`.

| Regenerated formula | Variables | Clauses | Observed result |
|---|---:|---:|---|
| A tree-whole19 | 4,223 | 91,995 | SAT |
| A tree-slice19 | 55,857 | 521,053 | SAT, prefix 0 |
| A tree-20 | 54,705 | 744,264 | UNSAT, both traces verified |
| B whole19 | 2,737 | 76,829 | SAT |
| B slice19 | 344,993 | 3,213,321 | SAT, prefix 7040 |
| B 20 | 232,320 | 2,647,585 | UNSAT, both traces verified |

All six formulas, all solver outputs, both fresh DRAT files and all four reconstructed boards matched their archived counterparts byte for byte. The seven hashes in `claim/audit/certified-inputs.sha256` matched. The fresh and saved A traces have 12,374,165 bytes and 6,389,239 resolution steps. B has 33,813,339 bytes and 19,733 steps. Both checks report zero RAT lemmas in the core. The verifier warned about ignoring (pseudo) unit deletions during backward checking. It retained these consequences and verified the contradiction in each run. This check uses the named local executables and their ordinary trust boundary. The excluded earlier flat A runs are unnecessary.

## Additional independent checks

My script `panel/reproduction/independent.py` sorted the directly enumerated catalogues and compared every byte with both saved versions. It expanded every A packing, deleting one matching element for each B row and requiring an empty set at the end. From A's independently checked support lists it found 29,623 small options, 1,460 disjoint small pairs, all both eights, and after expansion exactly B's 7,040 eighteen-team sets. Requiring each B prefix to match once compares sets rather than counts.

For each of these 7,040 prefixes I branched on both colors at every remaining square, rejecting only a same-color attack, then checked global domination for each color at every leaf. No branch succeeded. I checked each stored geometry witness in `claim/audit/geometry.jsonl` against its actual free squares. The failures include 5,498 row triples, 1,010 column triples, 194 difference-diagonal triples, 170 sum-diagonal triples and 24 other pairwise attacking triples, all impossible with two colors. Another 140 have fewer than two free squares in a closed neighborhood. The last four records list their free squares and were exhausted by the same two-color test. I looked up every contained size-eight class by its first three squares and checked the forced complement. After removing order duplicates, the eight triples and all their precise remainders match `claim/audit/triples.json`. Four remainders have six attacks and ten missed squares each. The other four have three attacks and eight missed squares each. The older count of five mentioned in the reproduction notes is incomplete.

My `panel/reproduction/models.py` separately parsed all four assignments, checked every variable and every clause, reconstructed the active branches and inverted the sign changes. Each decoded board matched its saved grid and met the definition. The auxiliary `controls.py` also passed small positive, attack-only, domination-failure, malformed-input and altered-board tests. All four verifier transcripts matched the saved transcripts up to the elapsed-time field. No substantive output varied across these checks.

## Replay and verdict

Relative to the parent of `claim/`, see `panel/reproduction/commands.md` for commands and `panel/reproduction/rerun.sh` and `panel/reproduction/extra.sh` for exact serial invocations. I used Apple Clang C++17 and Python 3.12.14 with assertions enabled. Outputs are in `panel/reproduction/clique.log`, `panel/reproduction/rerun.log`, `panel/reproduction/extra.log` and the four `.trim` files beside them. The initial nice request was unavailable in the sandbox. I used taskpolicy background for the main replay and utility for the additional checks including a byte-identical repeat of the initial enumeration. The two replay scripts cap CPU time per command and both exited 0 with COMPLETE.

The supplied material reproduces the mathematical upper bound idom(Q12) ≤ 19 and passes the named solver, proof and k−1 tests. This verdict is limited to reproduction.

pass: true
