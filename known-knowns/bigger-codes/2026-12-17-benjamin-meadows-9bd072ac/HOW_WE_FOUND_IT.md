# How we found it (contributor text, unverified)

Method: improve the largest public code for this cell with a local search.

On 2026-12-15 the largest public A(28,8,11) code we knew of was VerifyHash's 3879-word code (Zenodo DOI 10.5281/zenodo.25165278), larger than the table's 3842 and than our own 3838-word code of pull request #1369. Our ruin-and-recreate program (how-we-built-it/rr.cpp, an implementation of the method of pull request #1364, used before on A(26,6,11)) was started from it with two random seeds for 20000 rounds each. Seed 1 reached 3887 words in round 18086 and found nothing larger up to round 20000 (how-we-built-it/logs/original-rr-seed1-run.log). Seed 2 reached 3883 words; that code is not used.

Two runs were then started from the 3887-word code with random seeds 5 and 6. Seed 5 reached 3888 words in round 180 and found nothing larger up to round 20000 (how-we-built-it/logs/original-rr-seed5-run.log). Seed 6 also reached 3888 words, in round 1736, and nothing larger up to round 20000; that code is not used. The object is the output of the seed-5 run at round 180, rebuilt with `--rounds 180`; the 3887-word code it started from is the output of the seed-1 run at round 18086, rebuilt with `--rounds 18086` (how-we-built-it/stage1-3887words.txt).

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether the code is maximal (no further word can be added) was not checked.
- No symmetry: no automorphism group is claimed for the code.
- Whether more rounds or other seeds give larger codes is not part of this claim.
