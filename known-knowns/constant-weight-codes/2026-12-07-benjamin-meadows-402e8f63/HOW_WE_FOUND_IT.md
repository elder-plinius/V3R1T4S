# How we found it (contributor text, unverified)

Method: start from a code built from a finite geometry and let a local search add one word. The table page gives A(72,14,8) >= 89 from the lines of AG(2,9) and lists no lower bound for n = 73 to 76. Deleting only five points of one line of AG(2,9) gives an 89-word code of length 76 directly (how-we-built-it/ag29_start.py). An exchange step (remove k words, add k+1 words from the words one swap away from the code) found nothing. A bit-swap tabu search at size 90 (random seed 4, up to 16 conflicting words examined per step) then reached a 90-word code with no pair at distance below 14 after 2,047,637 steps.

The logs of the original run are how-we-built-it/logs/original-exchange.log and how-we-built-it/logs/original-tabu.log. No other runs are reported here.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether 91 or more words are reachable this way was not checked.
- Whether the code is maximal (no further word can be added) was not checked.
