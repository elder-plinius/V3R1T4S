# How we found it (contributor text, unverified)

Our earlier packages (2026-12-08) covered the main tables, n <= 28 or so. Brouwer's page also has lists for longer
codes of small weight (A(n,4,5), A(n,6,5), A(n,6,6), A(n,8,5) to A(n,8,8) and more, n up to 81), and the search
engine of those packages stored a word in 32 bits. A new version (`hunt3.c`) stores a word in 64 bits and keeps
every word outside the code that has one to six conflicts in a bucket by its conflict count, so that a forced
insertion draws from the cheapest words of the whole space instead of probing next to a random code word.

It then ran quietly (4 processes at background priority) over the 127 cells of those lists that fit in memory and
have a downloadable record code, 300 seconds per cell per round, each round from the best code so far. In the
first ten hours 9 cells moved above the table; this package is one of them. Most cells did not move.

For this cell, the start code was the table's record code (label Di) (115322 words), and the search raised it to 115336.
