# How we found it (contributor text, unverified)

Method: ruin and recreate from the table's newly listed code, with several settings side by side, then continuing the best result.

A run with `--rounds 0` on the table's 13887-word code (Warren Smith) first tried to add free words and found none (how-we-built-it/logs/original-fill-check-run.log), so the start code is maximal. Eight runs of the same program (how-we-built-it/rr.cpp) then started from it side by side, with random seeds 101 to 108 and different ruin settings (default ruins; smaller and larger ruin fractions; ruins of one kind only), 20000 rounds each (10000 for seed 108). When this package was made they were still running; their largest codes then had 13911 to 13919 words. The run with random seed 106 (`--ruin pattern`) was the first to reach 13918 words, in round 991 (how-we-built-it/logs/original-rr-seed106-run.log); its output file was copied at that size and is stage 1 here. That run reached 13919 words in round 1703.

Four runs then started side by side from that 13918-word code: random seeds 201 and 202 with `--ruin pattern`, and 203 and 204 with larger ruins (`--fmin 0.10 --fmax 0.30 --work 1e8`). The run with random seed 201 reached 13919 words in round 200 and 13920 in round 227 (how-we-built-it/logs/original-rr-seed201-run.log; the object is its output file, rebuilt with `--rounds 227`); seed 202 also reached 13920 words (in round 1307, a different code), and seeds 203 and 204 reached 13919. These runs were still going, with nothing larger than 13920, when this package was made.

Only the two runs named in how-we-built-it/COMMANDS.md are part of this claim; the logs of the other runs are not included.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether the code is maximal (no further word can be added) was not checked.
- Whether more rounds or other seeds give larger codes is not part of this claim.
