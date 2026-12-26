# Novelty review of the Q12 total domatic upper bound

context: fresh subagent

I found a strict upper-bound improvement from 20 to 19 for total domination on the 12 × 12 queens graph. This verdict concerns priority of the p2 result only. The proof checks belong to the other reviews. The 19-team control is outside the priority claim.

## Current record

I fetched [Juho Lauri’s corrigendum](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf) at 2026-12-22T17:58:26Z UTC. HTTP 200 returned 274739 bytes, SHA-256 `b4eb41f90a01eb7af70ff6b8428bf9fa67d0f7b7aff37b48b7865acc2956d154`. Table 1 on p. 34 gives **tdom(Q12) = 18–20** and minimum total dominating set size 7. [The 2025 paper](https://www.dmlett.com/archive/v16/DML25_v16_pp94-99.pdf) gives the same total interval and Figure 3.3(c) gives 18 teams. The [journal archive](https://www.dmlett.com/journal-archive/v18/) and literature searches disclosed no later correction changing this cell.

| Board | Ordinary domatic | Independent domatic | Total domatic |
|---|---:|---:|---:|
| 9 | 15 | 15 | 14 |
| 10 | 17 | 16 | 15–16 |
| 11 | 18–20 | 18 | 16–17 |
| 12 | 20–21 | 18–20 | 18–20 |

These are the corrected table values. The public repository now also has a 16-team construction for Q10.

Each live entry below returned HTTP 200 on 2026-12-22 with a single direct request. Times are UTC. All raw responses and full hashes are in [novelty-files](novelty-files/) with one `.http.json` receipt per response.

| OEIS | Fetched | Scope and result |
|---|---|---|
| [A292192](https://oeis.org/A292192) | 17:58:27 | Ordinary domatic only. Stops at n = 10 with the superseded values 13 and 16 for 9 and 10. |
| [A075458](https://oeis.org/A075458) | 17:58:27 | Minimum ordinary dominating set size 6 at 12. |
| [A075324](https://oeis.org/A075324) | 17:58:27 | Minimum independent dominating set size 7 at 12. |
| [A303003](https://oeis.org/A303003) | 17:59:58 | Minimum total dominating set size 7 at 12. |
| [A002566](https://oeis.org/A002566) | 18:01:47 | 72 minimum total dominating sets. The entry credits Eric W. Weisstein for a(12) on 5 April 2025. |
| [A002565](https://oeis.org/A002565) | 18:02:02 | Count up to isomorphism stops at n = 11 with 681. |

## Prior work and public submissions

The search window was 22 December 2024 through 22 December 2026, supplemented by undated searches. [Queries and UTC save times](novelty-files/searches.txt) index the web, preprint and GitHub response files. I searched the title, DOI, later errata, total domatic and coupon colouring terms, Q12 variants, disjoint minimum teams, OEIS, the target identifier, code, release and archival sites. The recent arXiv hits 2612.30243 and 2612.30278 concern asymptotic ordinary domination and two-colour surface graphs respectively. [Hedetniemi et al.](https://combinatorialpress.com/article/cn/volume%20235/on-the-domatic-numbers-of-queens-graphs.pdf) discuss an ordinary Q12 bound of 21. The [Stackruns report of 12 October 2026](https://stackruns.com/blog/2026-10-12-coherent-the-domatic-number-of-the-queens-graph/) gives ordinary domatic values 19 and 21 for Q11 and Q12. It deserves credit for a related weighted argument on Q11. Priority here excludes the general technique and the earlier count of 72.

I inspected [TROPHY_CASE.md](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), [known-knowns](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns/queens-graph-domatic-numbers), the untruncated main tree at `f74d96a764569e8c1b6c59984784c593bca07cc4`, and the [release inventory](https://api.github.com/repos/elder-plinius/V3R1T4S/releases?per_page=100). No trophy entry matched. There were zero published releases and hence zero attached release assets. The sole target object was closed [#1063](https://github.com/elder-plinius/V3R1T4S/pull/1063), Q10 total ≥16. Searches of open and closed PRs plus discussion checks found four relevant open claims. [#1358](https://github.com/elder-plinius/V3R1T4S/pull/1358) gives Q11 total ≥17. [#954](https://github.com/elder-plinius/V3R1T4S/pull/954) and [#1069](https://github.com/elder-plinius/V3R1T4S/pull/1069) give ordinary Q11 ≥19 and ≤19. [#1062](https://github.com/elder-plinius/V3R1T4S/pull/1062) gives ordinary Q12 ≥21. None supplies this upper bound.

## Tests for immediate consequences

[Comparison code](novelty-files/compare.py) runs offline from its own directory with Python 3. [Results](novelty-files/comparison.txt) use the live sources and claim data. No solver was run.

* The ordinary Q12 upper bound transfers only as ≤21. Total domination requires a different attacker even for team members, which rules out using independent classes directly. The size bound gives floor(144/7) = 20. Sixteen sevens and four eights exactly fill 144 squares. The count of 72 alone gives no intersection information. As a check, an abstract family of 72 seven-subsets closed under board symmetries can contain 16 disjoint sets. The code constructs such a family solely to test counts and symmetry, without imposing attacks.
* I checked that the 72 supplied sets are distinct seven-square total dominators. Forty miss every corner, defeating direct use of the ordinary Q12 corner argument. Across all eight board symmetries and 144 choices of an inserted row and column, the 16-square Stackruns Q11 pattern has 720 distinct images. Even the best touches only 64 of the 72 sets. A 16-square pattern hitting all of them would itself give only floor(160/8) = 20. The claim’s 12 marks hit all 72, giving floor(156/8) = 19 if the list is complete and no smaller team exists. This new incidence information is essential to that calculation.
* For each possible row and column deletion, some verified seven loses even ordinary domination under compression to Q11. There is no automatic restriction of teams. The 19-team control retains at most three total classes under any such deletion. Combining separate lower-bound constructions cannot by itself exclude a larger partition.
* Reading the original Q12 figures, I counted 2, 0 and 18 total classes in the ordinary, independent and total constructions. PR #1062 has one total class. Testing all 210 one-pair mergers to reduce 21 labels to 20 gives at most two total classes. Rotations, reflections and label permutations preserve that test. Under all eight symmetries and arbitrary team renaming the earlier figures and PR board share at most three whole teams with the 19-team control, which I separately checked for total domination.

Search coverage depends on public indexing and visible submissions. I found no earlier result that rules out 20 total teams on Q12 and no direct propagation from the nearby results. The novelty verdict is confined to this upper bound as of the recorded checks.

pass: true
