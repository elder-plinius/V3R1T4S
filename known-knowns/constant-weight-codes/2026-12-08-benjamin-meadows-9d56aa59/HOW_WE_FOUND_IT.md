# How we found it (contributor text, unverified)

Method: start from a code built from a finite geometry and let a local search add one word. The table page gives A(72,14,8) >= 89 from the lines of AG(2,9) and lists no lower bound for n = 73 to 76. That 89-word code with three zero coordinates appended is an 89-word code of length 75 (how-we-built-it/w8starts.py). A bit-swap tabu search at size 90 (random seed 51, up to 16 conflicting words examined per step, no random-walk moves) then reached a 90-word code with no pair at distance below 14 at the start of step 272,231.

The logs in how-we-built-it/logs/ are two replays of this search with how-we-built-it/rebuild.sh. No other runs are reported here.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether 91 or more words are reachable this way was not checked.
- Whether the code is maximal (no further word can be added) was not checked.
