# How we found it (contributor text, unverified)

Method: read the structure of the table's newly listed code, search for codes invariant under groups that fit it, then fill and ruin and recreate from each invariant code, several side by side.

After the table listed Warren Smith's 8817-word code for this cell (Last-Modified 2026-12-21), how-we-built-it/structure.py showed that most of its words lie in full orbits of the maps T and L and of the per-block shifts by a polynomial of degree at most 2 (how-we-built-it/logs/structure-of-start-code.txt). The same kind of structure had been found in Smith's code for A(26,6,11), where an orbit search followed by ruin and recreate gave a larger code.

The orbit program (how-we-built-it/orb2.cpp) then ran for six groups, each with 3 threads (threads 0 and 2 from the full orbits of Smith's code, thread 1 from the empty set), random seeds 1001 to 1006, 200000 perturbations in chunks of 20000. Words of the best code from Smith's orbits / from the empty set: <T,L,Q,B> (order 625) 8125 / 8125; <T,L,Q> (125) 8375 / 7250; <T,B,L> (125) 7375 / 7250; <T,L,M2> (100) 8050 / 6575; <T,L,Rj> (50) 8100 / 6525; <T,L> (25) 8725 / 7150 (M2: (g, j) -> (g, 2j); Rj: (g, j) -> (g, -j)). The first of these runs is stage 1 here (how-we-built-it/logs/original-orb2-run.log).

From each distinct invariant code a run of the ruin-and-recreate program (how-we-built-it/rr.cpp, fill on, `--iters 50000 --fmin 0.005 --fmax 0.03`, 1500 rounds, random seeds from 5101 on, at most three at a time) followed. The run from the code of stage 1 (random seed 5101) is stage 2 here: it reached 8847 words in round 1310 and nothing larger by round 1500 (how-we-built-it/logs/original-rr-seed5101-run.log); that 8847-word code was filed as pull request #1545. The runs from the other invariant codes ended below 8847 (largest codes: <T,L> 8784, <T,L,Q> 8774, <T,L,Rj> 8738, <T,L,M2> 8731, <T,B,L> 7380 from the incumbent threads; at most 8543 from the empty-set threads). Then a run of 20000 rounds (random seeds 7101 to 7103) followed from each of the three largest results. The one from stage 2's result (random seed 7101) is stage 3 here: it reached 8867 words in round 12654 and nothing larger through round 20000, where it ended (how-we-built-it/logs/original-rr-seed7101-run.log, the full log). The other two ended at 8822 words (from the 8774-word result) and 8792 words (from the 8784-word result). All runs on this cell have ended.

Only the three runs named in how-we-built-it/COMMANDS.md are part of this claim; the logs of the other runs are not included.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether the code is maximal (no further word can be added) was not checked.
- Whether more rounds, other seeds or other groups give larger codes is not part of this claim.
