# Honesty gate: constant-weight-codes A(26,6,11)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-23T02:04:17Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-26-6-11-13920words.txt (sha256 1db9969f...) is a list of 13920 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 6 (so also A(26,6,15) at least 13920 by complement), which exceeds the lower bound 13887 and does not exceed the upper bound 42017 of the A(26,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-23T02:03:21Z. It also exceeds every claim on this cell in this repository (the largest being 12750 words) and every public code for it that was found (the-record-we-beat/RECORD.md).
conditions: the object holds 13920 distinct weight-11 words of length 26 at minimum distance 6 (all pairs checked by each reviewer's own checker); 13920 exceeds the table's lower bound 13887 (label Smi, Warren Smith) read at 2026-12-23T02:03:21Z and every claim on the cell in this repository (the largest #1517, 12750 words, closed without merging; #1460, 12741 words, merged), and does not exceed the upper bound 42017 (label Mo); rebuild.sh replays both stages (random seeds 106 and 201 for 991 and 227 rounds) from the hosted 13887-word code, which it downloads and checks by sha256 and does not include, and its one full run (how-we-built-it/logs/rebuild-run.log) matched both intermediate sha256 and reproduced the object byte for byte; the REPRODUCE review made a bounded replay of 400 rounds of stage 1 and did not repeat the full replay.
