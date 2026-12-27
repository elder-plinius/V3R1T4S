# Criterion review · p1

context: fresh subagent

confirmed_scope: The explicit partition in `candidates/half19.txt` proves idom(Q₁₂) ≥ 19, raising the lower endpoint of Lauri’s corrected Table 1 by one.

The p1 entry in `sources/target.json` requires one improved pair. Table 1 in `sources/Lauri.txt` gives 18–20 for this pair. The certificate narrows that interval to 19–20. No exact value, optimality proof, general construction or improvement to another invariant follows from this check. The separate live novelty review must still exclude any intervening lower bound of 19 or more.

I read the board as twelve rows of twelve decimal labels, with every label from 0 through 18 present. The resulting eight classes of size seven and eleven of size eight partition all 144 squares. For distinct squares with coordinate differences x and y, adjacency is exactly xy(x+y)(x−y) = 0 over the integers. Among 2,596 edges I found zero equal-label endpoints. At every square the open neighbourhood contained each of the other 18 labels, satisfying all 2,592 exterior obligations. Its own label dominates by membership. This checks all classes on the full board without assuming symmetry.

In `sources/comparison.json`, Figure 3.4c passes at 18. No independent class can split into two dominating sets since each piece would miss the other. Figure 3.2c and PR 1062 have 57 and 45 same-class attacks respectively, which persist under merging. Total domination as in PR 1609 (`sources/pr-screen.json`) requires internal attacks and cannot supply this witness. The supplied OEIS records A292192, A075458 and A075324 concern ordinary domatic number or minimum single-set sizes. None of these comparisons supplies the claimed independent partition bound.

The proof is deterministic. As a control, all 9,820 single swaps of distinct labels preserve class sizes. Four preserved domination alone and 76 preserved independence alone. None preserved both. This tests the distinction between the conditions without inferring statistical significance.

Run `python3 -B ../panel/criterion-files/check.py` from the claim directory. The witness hash and counts are in `../panel/criterion-files/result.txt`.

pass: true
