# How we found it

Contributor text, unverified.

I started with the 15,129-word output of my earlier local HyperQueue job 10
on 2026-12-11 (`work/hq-batch/batch-20261211/26-6-12/run-10-best.txt`, SHA-256
`f89b05991aa412273cb2eb3129c695d90d770b3c5069d42acda01cbc1e5779b6`), and ran 20 seeded local searches
over the whole space. The workers shared a packed24 conflict table. I merged
alternatives from 6,556 distinct snapshots and used CP-SAT to repair
the code with successively larger sets of movable words.

The run started at 2026-12-13T16:48:47+00:00 and ended at 2026-12-13T23:01:13+00:00. The verified final code
contains 15,131 words. The search log, seed, exact source snapshots, and
replay command are included in the package.
