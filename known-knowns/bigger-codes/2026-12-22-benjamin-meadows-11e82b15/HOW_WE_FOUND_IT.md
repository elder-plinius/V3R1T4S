# How we found it (contributor text, unverified)

Method: start from the table's code for the cell and alternate two steps. An exact scan lists every weight-13 word that is at distance below 8 from at most a few words of the current code, together with those words. Then an iterated local search for a maximum independent set (after Andrade, Resende and Werneck) runs in the conflict graph of the code and these candidates, from the current code, with seeded random draws. Its perturbation also inserts batches of pairwise compatible candidates: a batch starts at an anchor candidate, grows by candidates that share a displaced code word, and is then completed within the region of code words it displaces (exactly when that region holds at most 64 candidates). In the later rounds the candidate list is thinned by a deterministic ranking plus a seeded sample, and between rounds the equally large codes found so far are recombined by a second local search, and the next round scans around the result.

What worked: the table's 4094-word code had been checked to be maximal (no word can be added to it), so every gain needs trades. A first search over the candidates in conflict with at most 2 code words gave 4112 words in one lane. Twenty rounds that rescan around the current code (candidates in conflict with at most 2 code words) gave 4119 by their round 5 (rounds counted from 0) and then stayed at 4119. Rounds with candidates in conflict with up to 4 code words, thinned by the ranking, then gave 4120, 4122, 4123 and 4124 (rounds 2, 4, 5 and 6 of that run, counted from 0), and a second run of such rounds from the 4124-word code gave 4125 (round 2), 4126 (round 8) and 4128 (round 14, the round this package replays). By the times in the round drivers' logs, the rounds from 4112 to 4128 (from the start at 4112 words to the 4128-word round) ran within about 20 minutes on 2026-12-22.

What did not (searches on this cell, none part of this claim): many later runs from the 4128-word code (rounds with candidates in conflict with up to 5 code words, exact unions of several 4128-word codes, recombination with independent lineages, exact searches for small trades, fixed-size penalty searches) found no larger code.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- No symmetry: the code has no claimed automorphism group.
- Whether the code is maximal (no further word can be added) was not checked here.
- The rounds before the last one are not replayed by this package; the recombination program between rounds can depend on thread timing.
