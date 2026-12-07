# How we found it (contributor text, unverified)

The brief was to look over the whole A(n,d,w) table for cells where the hosted record code could be improved
cheaply. Every hosted code was downloaded and checked for maximality: for each one, all weight-w words were
enumerated and tested against the code. All of them were maximal except the 12504-word code for A(26,6,11),
where one word (001F003F) could be added.

Small local moves (swap one or two words) did not get past 12505. Ruin and recreate with large regions did:
removing several hundred words that share a coordinate pattern frees up a few thousand candidate words, and an
iterated local search on that subgraph usually returns the same number of words but sometimes one or two more.
Four one-hour chains reached 12506-12514; four more from the 12514 code reached 12521-12544. The best chain used
the largest regions (15 % of the code). It was still rising slowly when it was stopped.

The same method, run for 30-40 rounds on A(26,6,12), A(26,8,11), A(27,8,12) and A(31,10,14), only moved on
plateaus. An earlier attempt on A(32,12,15) (cosets of linear codes, automorphism-group orbits, exact and
heuristic independent-set solvers) did not beat 646.
