# How we found it (contributor text, unverified)

## The discovery (an earlier free-form chat session, outside the kit)

The brief was open-ended: pick an open problem and try to improve on it. The number of stable
matchings was chosen because the record is an explicit object that a short program can check.

An instance is written as a word of rotations (see how-we-built-it/COMMANDS.md), and the
number of stable matchings is the number of down-sets of the partial order of the word, counted
by a memoised recursion. The search moves over words. The same idea is already used by the
order-13 package merged in this repository.

What worked for n = 10. Plain simulated annealing over rotation words (sa2.cpp), seed 11, first
restart. Of the four restarts completed in the original run, three ended at 1008 and one at 976.

What else was tried there. No run of any of the search programs gave more than 1008 at n = 10.

## The first kit run (2026-11-28, on the contributor's machine)

The object, its word and the search source were handed to a V3R1T4S kit run as untrusted
input. The run did not find the object and does not say it did.

The brief of the run: rebuild the candidate, recount it with counters written in the run, and
try to beat it or void it.

What the run did, in order: read the tables once each (OEIS A357271, its b-file and its linked
instance file, A069156, A371810); wrote two counters and calibrated them on the five published
instances of the linked file (81, 365, 1690, 7123, 27059), on the four instances merged in
this repository and on random instances; froze its rule (how-we-built-it/PREREG.md); only then
counted the object (1008 by both counters, 43 rotations), replayed the search from source (the
same word came out on a different operating system and compiler), regenerated the instance
from the word (identical), counted it a third time by a pass over all 10! perfect matchings,
and checked the explicit list of 1008 matchings.

What failed. A second line of work tried to find something better: a scan of every single-move
change of the word, four annealing runs with new seeds (982, 1008, 1008, 992), two paired-wire
runs (1008, 1008), two runs with longer words (1008, 1008), and scans from each new word with
1008. Nothing exceeded 1008. One test written in the run was too weak to be useful: a first
check for the doubling pattern ("everybody has a twin with the same set of stable partners")
holds trivially for this instance and decides nothing; it was replaced by sharper necessary
conditions, and both versions are in verify-it-yourself/blocks_and_lists.py.

What the run could not do: re-evaluate the composition rules of Thurber (2002) other than
direct sums and products with the order-2 instance; say anything about optimality.

Three skeptics in fresh contexts then examined the claim. Two passed it; the CRITERION skeptic did not, because
the compositions of Thurber (2002), which the success criterion names as part of the bar, had been evaluated by
nobody. That run ended unconfirmed. Its panel files are in how-we-built-it/first-run-panel/.

## Between the runs, and the second kit run (2026-11-29)

The paper of Thurber and the 2025 poster of Haselman and Rockwell refuse automated requests, so the contributor
opened them in a browser and handed them over. A subagent implemented the constructions of the paper,
reproduced its Table 3, and counted every construction of order 10 with the parts of 2002 and with the
instances published since. The largest is the fixed matrix 10cross of the paper with 1000; every construction
that takes a smaller instance as a part stays at or below 920.

The second run recounted the object, reran that evaluation, and put a rebuilt claim to three new skeptics.
All three passed it; the CRITERION skeptic stated the reading of the criterion under which it passes and
listed what remains unestablished, and that sentence is the scope of this package. Their files are in panel/.

What still was not done: the order-9 instance of the 2025 poster (388) is not available as an object and
entered only through a formula; the searches are searches; the literature check is a sample.
