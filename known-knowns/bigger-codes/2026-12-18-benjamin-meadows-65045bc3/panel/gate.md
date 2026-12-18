# Honesty gate: constant-weight-codes A(28,8,12)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-18T17:46:04Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-28-8-12-4965words.txt (sha256 65045bc3...) is a list of 4965 distinct binary words of length 28, each of weight 12, with minimum Hamming distance 8 (so also A(28,8,16) at least 4965 by complement), which exceeds the lower bound 4962 and does not exceed the upper bound 17008 of the A(28,8,12) cell as recorded in RECORD.md from the table fetched at 2026-12-18T17:33:23Z. It also exceeds every claim on this cell in this repository and every public code for it that was found (the-record-we-beat/RECORD.md).
conditions: the object holds 4965 distinct weight-12 words of length 28 at minimum distance 8 (all pairs checked by each reviewer's own checker); 4965 exceeds the table's lower bound 4962 (label Pl) read at 2026-12-18T17:33:23Z, TROPHY_CASE.md row 19 (4962, the same word list as the table's code) and every pull request on the cell or its mirror A(28,8,16) (none found), and does not exceed the upper bound 17008 (label KT); the REPRODUCE review ran how-we-built-it/rebuild.sh itself, which regenerated the candidate file (sha256 match and byte for byte the included copy) and reproduced the object byte for byte; after the reviews two descriptions were reworded at the CRITERION reviews' notes (batch completion is exact only for regions of at most 64 candidates, greedy otherwise; the absolute input path in COMMANDS.md is no longer quoted); the object, the programs, rebuild.sh and the logs are unchanged.
