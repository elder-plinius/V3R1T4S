# How we found it (contributor text, unverified)

Method: read the structure of table codes near cells with a wide gap between the bounds, search for codes invariant under groups that fit that structure, then fill and ruin and recreate from each invariant code, several side by side.

A scan of the codes hosted on the table for coordinate permutations that keep most of their words found that the 4260-word code of this cell is close to invariant under the in-block shift and the block rotation of five blocks of five points, and under some affine maps of the 5 x 5 grid read as the plane over the field with 5 elements (how-we-built-it/logs/structure-of-start-code.txt for the translations). Structure on five blocks of five had given a larger code for A(25,6,11) by an orbit search followed by ruin and recreate (pull request #1545 of this repository).

The orbit program (how-we-built-it/orb3.cpp) then ran for five groups, each with 3 threads (threads 0 and 2 from the full orbits of the start code, thread 1 from the empty set), random seeds 3001 to 3005, 200000 perturbations in chunks of 20000. Words of the best code of thread 0 / thread 1 / thread 2: an affine group of order 800, 3075 / 2775 / 4200; G with the reversal, order 50, 4000 / 3575 / 4000; G (the 25 translations), 4250 / 3725 / 4200; an affine group of order 10, 4240 / 3515 / 4235; <T>, order 5, 4250 / 3640 / 4250. The run for G is stage 1 here (how-we-built-it/logs/original-orb3-run.log).

From the larger invariant code of the two incumbent threads of each group, and from the code of thread 1, a run of the ruin-and-recreate program (how-we-built-it/rr.cpp, fill on, `--iters 50000 --fmin 0.005 --fmax 0.03`, 1500 rounds, random seeds from 5301 on, at most three at a time) followed. The run from the code of stage 1 (random seed 5305) is stage 2 here: it reached 4299 words in round 1301 and nothing larger by round 1500 (how-we-built-it/logs/original-rr-seed5305-run.log). The other runs ended at or below 4260 words (largest code of each run, from the incumbent-thread code / from the thread-1 code: order 800, 4260 / 3459; order 50, 4010 / 3606; G, 4299 (stage 2) / 3725; order 10, 4260 / 3546; <T>, 4260 / 3640). Then a run of 20000 rounds (random seeds from 7301 on) followed from each of the three largest results; the one from stage 2's result (random seed 7301) is stage 3 here: it reached 4303 words in round 1357 and went on, after the end of this claim's stage 3, to 4304 words in round 3626 and 4305 words in round 5841 (by round 6100, when its log was copied for this package) (how-we-built-it/logs/original-rr-seed7301-run.log); the other two (from 4260-word results) had then found nothing above 4260. These runs were still going when this package was made; a larger code from them would be a separate claim.

Only the three runs named in how-we-built-it/COMMANDS.md are part of this claim; the logs of the other runs are not included.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether the code is maximal (no further word can be added) was not checked.
- Whether more rounds, other seeds or other groups give larger codes is not part of this claim.
