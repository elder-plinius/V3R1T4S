# Honesty gate: constant-weight-codes A(26,8,12)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-18T17:43:44Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-26-8-12-3140words.txt (sha256 ead77b30...) is a list of 3140 distinct binary words of length 26, each of weight 12, with minimum Hamming distance 8 (so also A(26,8,14) at least 3140 by complement), which exceeds the lower bound 3108 and does not exceed the upper bound 6741 of the A(26,8,12) cell as recorded in RECORD.md from the table fetched at 2026-12-18T17:33:23Z. It also exceeds every claim on this cell in this repository and every public code for it that was found (the-record-we-beat/RECORD.md).
conditions: the object holds 3140 distinct weight-12 words of length 26 at minimum distance 8 (all pairs checked by each reviewer's own checker); 3140 exceeds the table's lower bound 3108 (label Šim) read at 2026-12-18T17:33:23Z and every claim on the cell or its mirror A(26,8,14) in this repository (none found), and does not exceed the upper bound 6741 (label S); the REPRODUCE review ran how-we-built-it/rebuild.sh itself, which regenerated the candidate file (sha256 match) and reproduced the object byte for byte; after the reviews two descriptions were reworded at the CRITERION review's notes (batch completion is exact only for regions of at most 64 candidates, greedy otherwise; the absolute input path in COMMANDS.md is no longer quoted); the object, the programs, rebuild.sh and the logs are unchanged.
