# How we found it (contributor text, unverified)

## The discovery (an earlier free-form chat session, outside the kit)

The brief was open-ended: pick an open problem and try to improve on it. The number of stable
matchings was chosen because the record is an explicit object that a short program can check.

An instance is written as a word of rotations (see how-we-built-it/COMMANDS.md), and the
number of stable matchings is the number of down-sets of the partial order of the word, counted
by a memoised recursion. The search moves over words. The same idea is already used by the
order-13 package merged in this repository.

What worked for n = 11. Plain simulated annealing over rotation words (sa2.cpp), seed 12, fourth
restart.

What else was tried there. 1883 came up once in ten restarts; the others ended at 1838 (seven
times) and 1854 (twice). A paired-wire search at n = 11 stayed at or below 1838.

The session compared its result with 1690, the order-11 value of the instance file linked from
OEIS A357271. It did not know the 2025 poster of Haselman, Rockwell, Eilers and Marks, which
gives 1790. The contributor's files of that session are dated 2026-11-27; the record of
T. Atashbar with 1854 at n = 11 (see below) was created on 2026-11-30. These dates are the
contributor's statement and cannot be checked from this package.

## The first kit run (2026-12-14, on the contributor's machine)

The object, its word and the search source were handed to a V3R1T4S kit run as untrusted
input. The run did not find the object and does not say it did.

Two earlier kit runs of the same workspace (2026-11-28 and 2026-11-29) had dealt with the
order-10 instance of the same session (pull request 1288 of this repository). What they left
behind was reused here: two counters written in those runs, an implementation of the
constructions of Thurber (2002) written by a subagent from the paper (the contributor had
opened the paper and the poster in a browser, because both refuse automated requests), and
the instances of the poster rebuilt from the rule printed on it.

What the run did, in order: read the tables once each (OEIS A357271, its b-file and its linked
instance file, A069156, A371810, and the two sequences of the poster's formula); calibrated
the two counters again on the five published instances of the linked file, on the four
instances merged in this repository and on random instances; froze its rule
(how-we-built-it/PREREG.md); only then counted the object (1883 by both counters, 53
rotations), regenerated the instance from the word (identical), counted it a third time by a
pass over all 11! perfect matchings (1883, and the list it wrote is identical to the list of
the package), checked the explicit list, and replayed the search from source (see
how-we-built-it/COMMANDS.md for what came out).

Then it tried to void the claim. It reran the validation of the Thurber implementation against
Table 3 of the paper and counted every construction of order 11 with the parts of 2002 and
with the parts published since (largest: 1253); every restriction to order 11 of the available
instances of orders 12 and 13 (largest: 1232); every single transposition inside one list of
the published order-11 instances (none improves; the poster's instance is a local maximum at
1790); and seven searches over the parts of the compositions (largest: 1297).

What failed or was weak. The searches over the parts are weak: two of the seven stayed below
the known construction of their own layout. The greedy climb from the published instances did
not move at all, which says little about other moves. Nothing in this run tried to improve on
1883.

What the run could not do: say anything about optimality; evaluate every composition of every
published part; read the poster's instances from a file of its authors (none is published).

What it got wrong. Its scout did not search Zenodo again and relied, for the literature, on one
arXiv query and on what the runs of November had read. It took 1790 (the poster) for the
largest published order-11 value. Three skeptics in fresh contexts then examined the claim.
All three reproduced the count, and all three wrote a pass; but the NOVELTY skeptic found
Zenodo record 24671970 (T. Atashbar, created 2026-11-30): an explicit order-11 instance with
1854 stable matchings, built from a word of exchanges like the object here. It made its pass
conditional on a corrected claim. The CRITERION skeptic found that the claim's "largest
construction of Thurber: 1253" was only the largest value evaluated: with H2 chosen
independently of H1 it reached 1328. The gate ended the run unconfirmed. Those files are in
how-we-built-it/first-run-panel/.

## The second kit run (2026-12-14, an hour later)

The second run fetched the Zenodo record and its file, counted its three instances with the
calibrated counters (420, 1008, 1854), froze a new rule with the bar 1854
(how-we-built-it/PREREG.md), and then asked the question a reader would ask first: is 1883 a
small edit of the published 1854 instance? It rebuilt and counted every word at distance one
from the published word (5826 words) and every one-move and two-move transposition edit of the
published lists (18150 instances). None exceeds 1854. It composed the new parts (the order-9
instance with 420, the published order-10 instance with 1008) into order 11: at most 1086. It
reran the first run's evaluation (same result lines) and carried over its scans with H1 and H2
independent (at most 1328).

What was not done: two-event edits of the published word and longer chains; restrictions of
instances of order 14 or more; an exhaustive scan over (H1, H2) for corners of order 5; a
survey of the literature. Nothing in either run tried to improve on 1883.

Three new skeptics in fresh contexts then examined the rebuilt claim; their files are in
panel/, and the scope sentence of the CRITERION skeptic is the scope of this package.
