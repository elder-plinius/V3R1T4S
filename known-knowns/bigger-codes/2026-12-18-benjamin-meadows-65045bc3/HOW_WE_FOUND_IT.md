# How we found it (contributor text, unverified)

Method: start from the table's code for the cell and alternate two steps. An exact scan lists every weight-12 word that is at distance below 8 from at most k words of the current code (k = 4 or 8), together with those words. Then an iterated local search for a maximum independent set (after Andrade, Resende and Werneck) runs in the conflict graph of the code and these candidates, from the current code, in 3 lanes with different random seeds. Its perturbation also inserts batches of pairwise compatible candidates: a batch starts at a candidate in conflict with only one code word (or at a random candidate in conflict with one or two), grows by candidates that share a displaced code word, and is then completed within the region of code words it displaces (exactly when that region holds at most 64 candidates). Between rounds a second local search recombines all equally large codes found so far (lane outputs are kept even when they do not grow) into one code of the same size that has as many candidates in conflict with a single code word as it can find, and the next round scans around that code.

What worked: The search started from the table's 4962-word code by Pliny the Liberator (https://aeb.win.tue.nl/codes/cwc/d8/a28.8.12.4962H; the same words, in the same order, as this repository's file known-knowns/bigger-codes/codes/A28_8_12_4962.txt, row 19 of TROPHY_CASE.md), its only start code for this cell. One run of the round driver went from 4962 words to 4963 (round 2), 4964 (round 3) and, after three rounds at 4964, 4965 (round 7, the round this package replays). In the last round the lane with seed 14020 reached 4965 words at its iteration 8175; its file was written, at the end of the lane (iteration 48000), at 2026-12-15T08:34:39Z (file time in the search folder). The lanes with seeds 14018 and 14019 ended at 4964 words.

What did not (searches on this cell after the code was found, from it and from other codes of the same size, none part of this claim): further rounds of the same kind, longer rounds, rounds whose batches start at candidates of high arity, exact searches for small trades (remove k code words and add k + 1, for small k, inside the scan), and a bit-swap tabu search with one word more found no larger code.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- No symmetry: the code has no claimed automorphism group.
- Whether the code is maximal (no further word can be added) was not checked here.
- The rounds before the last one are not replayed by this package; the recombination program between rounds can depend on thread timing.
