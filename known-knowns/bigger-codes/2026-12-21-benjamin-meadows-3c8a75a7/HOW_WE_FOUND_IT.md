# How we found it (contributor text, unverified)

Method: start from the table's code for the cell and alternate two steps. An exact scan lists every weight-12 word that is at distance below 8 from at most 8 words of the current code, together with those words. Then an iterated local search for a maximum independent set (after Andrade, Resende and Werneck) runs in the conflict graph of the code and these candidates, from the current code, with seeded random draws. Its perturbation also inserts batches of pairwise compatible candidates: a batch starts at an anchor candidate, grows by candidates that share a displaced code word, and is then completed within the region of code words it displaces (exactly when that region holds at most 64 candidates). Between rounds the equally large codes found so far are recombined, by a second local search or by an exact maximum independent set over their union, and the next round scans around the result.

What worked: the first rounds, from the table's 4962-word code, gave our 4965-word code of pull request #1511. An exact maximum independent set over the union of the codes of those rounds and arity-1 candidate words of their scans gave 4966. Rounds from the 4966-word code whose search favoured candidates outside a fixed list of earlier code words gave 4967 (a single lane, at its iteration 3858 by the search's notes). Many rounds at 4967 followed. The last stage ran three separate lineages ("branches") side by side, one search lane each per round, each scanning around its own current code; the scoring bonus went to candidates outside the union of every code kept so far (the list how-we-built-it/novelty-6913words.txt in the round replayed), which pushes the three lineages apart. Branch 2 started from a 4967-word lane output of the earlier rounds, stayed at 4967 for 18 rounds, and in its 19th round the lane with seed 970342 reached 4968 words at its iteration 3714 (on 2026-12-19, by the search's notes, about 09:16 UTC).

What did not (searches on this cell, none part of this claim): exact maximum independent sets over the union of all kept codes at 4967 words, exact integer programs that force one high-conflict candidate into a trade on scans of 4967-word codes, and further rounds of all three branches found no larger code; searches after the 4968-word code was found have not given a 4969-word code.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- No symmetry: the code has no claimed automorphism group.
- Whether the code is maximal (no further word can be added) was not checked here.
- The rounds before the last one are not replayed by this package; the recombination programs between rounds can depend on thread timing.
