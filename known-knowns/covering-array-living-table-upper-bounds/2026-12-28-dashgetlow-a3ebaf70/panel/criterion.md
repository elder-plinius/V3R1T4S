# CRITERION review

context: fresh subagent

confirmed_scope: The supplied array proves CAN(3,102,9) ≤ 2168, one row below the minimum of 2169 in both the supplied ca_table.csv and the November 2024 Colbourn series for strength 3 and nine symbols at widths of at least 102.

## Evidence

I wrote and ran independent checks from the review directory.

```
cc -std=c11 -O2 -Wall -Wextra -o panel/criterion-check panel/criterion-check.c
panel/criterion-check
python3 -B panel/criterion-compare.py
python3 -B panel/criterion-frozen.py
```

- `claim/array.txt` SHA-256 `a3ebaf7073c4adf36a8a4bc18b2c4f24fda1a4590edb403d1bca0fc589ffe7f7`. The strict parser accepted 2168 rows of 102 digits from 0 to 8 and no extra data. For each i < j < h it counted codes 81a[h]+9a[i]+a[j]. Every one of 171700 column triples realized every one of 729 codes, giving 125169300 positive counts. Even the least essential row uniquely realizes 157 requirements. The dimensions meet all range conditions and 2168 ≥ 729. This proves an upper bound only.
- `claim/ca_table.csv` SHA-256 `0b01d63e24c3b8a4533a76cb248dac086b997c9f62f4278a6d98d587b6e56f48`. Of 20316 records, 69 CITED and 17 VERIFIED rows have t=3, v=9 and k≥102. I retained every citation regardless of any disputes. Both minima are 2169, at widths 134 and 140 respectively. No other tier has a qualifying row. Width 101 permits 2106 but cannot cover 102 columns by projection. The supplied Bergeron list stops at width 101 for these parameters. The 40 Numaro entries have no matching t,v. The supplied derived slice has minimum 5697.
- I also tested a simple consequence of stronger or larger-alphabet rows, including every tier. Fixing t−3 columns to a least frequent pattern leaves at most floor(N/v^(t−3)) rows covering triples on the other columns. Mapping a larger alphabet onto nine symbols preserves coverage. Among 6077 records with enough remaining columns and different (t,v), the least bound from this argument was 2640.
- A direct deletion argument from Jack Yuan's supplied width-140 array fails for **every** choice of 102 retained columns. The file SHA-256 `bd0122f338a2d08c4e31fb7f84282b7d525daa31300a2a79902d2044f232b78e` matches the VERIFIED record. I checked all 447580 triples, greedily retaining for each row a disjoint collection of triples where only that row supplies its tuple. Each row has at least 41 such pairwise column-disjoint triples. Removing 38 columns can hit at most 38 of them, so deleting that row loses coverage. This excludes pure projection and row deletion, including under relabeling. It does not exclude other constructions.

## Frozen comparison and rule 5

I verified all four hashes in `supplement.sha256` and read the [source account](../supplement/source.md), [verbatim confirmation](../supplement/human.md) and [table transcription](../supplement/colbourn.txt). The source account traces the visible t3v9 link in Grömping’s November 2024 index to the rendered table headed t=3 and v=9. The user personally confirmed 134 → 2169 and 140 → 2185 from that display. The first pair is the decisive original rung, and the second distinguishes the historical entry at width 140 from the later VERIFIED value of 2169. This meets the human check required for the previously blocked source. I did not request it again.

The user confirmed two rows. The assistant transcribed the full table. I checked that the 89 widths are unique and strictly increasing, and every one of the 74 C pairs matches the imported `colbourn-2024-11-ug` series exactly in both directions. All 15 extra e entries agree with the stair-step value from the C entries. Of the 79 qualifying widths, 67 are C and 12 are e. The minimum for C alone is 2169 at 134. Including e adds ties at 113, 120 and 133. Neither reading gives a smaller value. This resolves the missing source evidence in the first vote.

## Literal decision

I vote for the **full numerical upper-bound improvement** under the criterion review. One fewer row is sufficient and the witness satisfies the universal coverage condition. No supplied comparator subsumes the result. This vote concerns the evidence above. Verification-time live retrieval and the 2024–2026 publication search remain separate mandatory novelty checks. I did not perform or attest to those checks. Any qualifying prior bound of 2168 or less defeats the overall win.

Neither enumerated partial applies. For p1 the supplied table contains no row with t=3, v=9 and N=2168 at any width. The 2169 citation at width 134 is also dominated by a VERIFIED witness of width 140. For p2 the three named rungs use v=6, 20 and 21.

pass: true
