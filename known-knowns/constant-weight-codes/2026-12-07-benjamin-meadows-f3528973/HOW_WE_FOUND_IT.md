# How we found it (contributor text, unverified)

Method: take a code the table hosts and add as many compatible words as possible. The free words (weight-11 words at distance at least 8 from every code word) were listed exactly and a large set of pairwise compatible free words was chosen by an iterated local search for a maximum independent set (how-we-built-it/maxcheck.cpp, described in how-we-built-it/COMMANDS.md).

What worked: for A(28,8,11), the start was the hosted group code i28.11 (2688 words), which the table page names as the code that "yielded the entries for (n,w)=(28,11), (27,11)". It has 33348 free words; the search with random seed 1 chose 1150 of them, giving 3838 words. The log of that run is how-we-built-it/logs/original-run.log.

No other runs are reported here.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether more than 1150 free words of i28.11 can be chosen was not checked by an exact method.
- Whether the object itself is maximal (no further word can be added) was not checked.
