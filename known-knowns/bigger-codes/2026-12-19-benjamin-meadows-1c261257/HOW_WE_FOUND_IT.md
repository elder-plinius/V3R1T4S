# How we found it (contributor text, unverified)

Method: continue the ruin-and-recreate search of pull request #1460 from its 12741-word code, with new random seeds.

The 12741-word code of #1460 is the output of the sixth stage of a chain that started from the 12504-word code the table hosted for this cell until 2026-12-10 (our own, pull request #1316); its package describes stages 1 to 6. The same program (how-we-built-it/rr.cpp) was then run from that 12741-word code with three random seeds side by side, 20000 rounds each, and the largest result was continued the same way, four times:

- Stage 7, from the 12741-word code: seeds 15, 16 and 17 each reached 12742 words (in rounds 7784, 16684 and 19817). The seed-15 code was continued (how-we-built-it/logs/original-rr-seed15-run.log).
- Stage 8, from that 12742-word code: seed 18 reached 12743, 12744 and 12745 words in rounds 8235, 8920 and 11802; seeds 19 and 20 found nothing larger than 12742. The seed-18 code was continued (how-we-built-it/logs/original-rr-seed18-run.log).
- Stage 9, from that 12745-word code: seed 21 reached 12746 words in round 7117; seeds 22 and 23 found nothing larger than 12745. The seed-21 code was continued (how-we-built-it/logs/original-rr-seed21-run.log).
- Stage 10, from that 12746-word code: seed 26 reached 12747, 12748, 12749 and 12750 words in rounds 13236, 13246, 16813 and 17200; seed 24 reached 12748 words and seed 25 reached 12747 words. The object is the output of the seed-26 run at round 17200, rebuilt with `--rounds 17200` (how-we-built-it/logs/original-rr-seed26-run.log).

Seven further runs of 20000 rounds each (five from the 12750-word code with seeds 27 to 30 and 33, one from the 12748-word code of seed 24 with seed 31, one from the 12747-word code of seed 25 with seed 32) found nothing larger than 12750 words; the largest of them reached 12749. Only the four runs named in how-we-built-it/COMMANDS.md are part of this claim; the logs of the other runs are not included.

## What was not established

- Not optimal: see the table's upper bound in README.md.
- Whether the code is maximal (no further word can be added) was not checked.
- Whether more rounds or other seeds give larger codes is not part of this claim.
