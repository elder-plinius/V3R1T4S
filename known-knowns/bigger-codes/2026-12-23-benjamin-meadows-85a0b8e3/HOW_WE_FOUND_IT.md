# How we found it (contributor text, unverified)

Method: read the structure of the table's newly listed code, search for codes invariant under groups that fit it, then fill and ruin and recreate from each invariant code, with several settings side by side.

After the table listed Warren Smith's 13887-word code for this cell (Last-Modified 2026-12-21), counts of the words lying in full orbits of permutations of the coordinates showed that coordinate 0 can be set apart and the other 25 read as five blocks of five, with most of the code's words in full orbits of the maps T, L and B and of the per-block shifts by a polynomial of degree at most 2 (how-we-built-it/logs/structure-of-start-code.txt).

The orbit program (how-we-built-it/orb.cpp) then ran for four groups from the full orbits of Smith's code: <T,L,Q,B> (order 625) gave 21 orbits, 13135 words (stage 1 here, how-we-built-it/logs/original-orb-run.log); <T,L,Q> (125) 105 orbits, 13135 words (a different code); <T,B,L> (125) 109 orbits, 13635 words; <T,L> (25) 545 orbits, 13635 words. Each run stalled within its first chunk. An exact solver on the order-625 model made no progress in a few minutes and was stopped.

Eight ruin-and-recreate runs (how-we-built-it/rr.cpp, fill on, 20000 rounds, random seeds 201 to 208) then started side by side from these invariant codes with different settings (`--iters 50000 --fmin 0.005 --fmax 0.03`; `--iters 20000` with the default ruin sizes; larger ruins `--fmin 0.10 --fmax 0.25 --work 5e7`). The run with random seed 202 from the <T,L,Q,B> code is stage 2 here: it reached 13926 words in round 16067, found nothing larger by round 20000 and ended there (how-we-built-it/logs/original-rr-seed202-run.log). Of the other seven, three ended after 20000 rounds at 13909, 13911 and 13923 words, three were still running below 13926 when this package was made (at 13913, 13915 and 13918 words), and one (random seed 208, with the larger ruins) was stopped after round 17 at 13913 words.

This search is separate from the claim of the same contributor in pull request #1544 (13920 words, ruin and recreate only, from the same start code with other seeds and settings); that code is not in the ancestry of this object.

Only the two runs named in how-we-built-it/COMMANDS.md are part of this claim; the logs of the other runs are not included.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether the code is maximal (no further word can be added) was not checked.
- Whether more rounds, other seeds or other groups give larger codes is not part of this claim.
