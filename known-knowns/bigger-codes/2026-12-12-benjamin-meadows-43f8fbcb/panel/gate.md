# Honesty gate: constant-weight-codes A(26,6,11)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-12T22:16:53Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-26-6-11-12728words.txt (sha256 43f8fbcb...) is a list of 12728 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 6 (so also A(26,6,15) at least 12728 by complement), which exceeds the lower bound 12724 and does not exceed the upper bound 42017 of the A(26,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-12T21:58:55Z. It also exceeds the open claims on this cell in this repository: 12724 words in pull request #1396, 12726 words in pull request #1425 (an earlier code of the same contributor, from the same search run) and 12727 words in pull request #1439.
conditions: the object holds 12728 distinct weight-11 words of length 26 at minimum distance 6 (all pairs checked by each reviewer's own checker); 12728 exceeds the table's lower bound 12724 (label Ali) read on 2026-12-12 and every claim on the cell in this repository (open: #1396 12724, #1425 12726, #1439 12727), and does not exceed the upper bound 42017 (label Mo); rebuild.sh replays stage 3 (random seed 4, 18662 rounds) from the included 12717-word code, and its one run (how-we-built-it/logs/rebuild-run.log) reproduced the object byte for byte; stages 1 and 2 are documented and not replayed in this package; the REPRODUCE review made a bounded replay of 400 rounds and did not repeat the full replay.
