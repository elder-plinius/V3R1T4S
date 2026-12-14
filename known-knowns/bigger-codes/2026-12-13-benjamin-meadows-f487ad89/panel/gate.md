# Honesty gate: constant-weight-codes A(27,8,12)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-13T19:34:14Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-27-8-12-3401words.txt (sha256 f487ad89...) is a list of 3401 distinct binary words of length 27, each of weight 12, with minimum Hamming distance 8 (so also A(27,8,15) at least 3401 by complement), which exceeds the lower bound 3399 and does not exceed the upper bound 10460 of the A(27,8,12) cell as recorded in RECORD.md from the table fetched at 2026-12-13T17:27:27Z. It also exceeds every claim on this cell in this repository, including the best value known for it: 3400 words in pull request #1347 (merged on 2026-12-13 as known-knowns/bigger-codes/2026-12-03-benjamin-meadows-ffb0a04d; an earlier code of the same contributor, the start of the run that produced this one), and 3387 and 3393 words in pull requests #1262 and #1281 (closed; earlier codes of the same contributor).
conditions: the object holds 3401 distinct weight-12 words of length 27 at minimum distance 8 (all pairs checked by each reviewer's own checker); 3401 exceeds the table's lower bound 3399 (label Fra) read on 2026-12-13 (Last-Modified Sun, 13 Dec 2026 14:23:30 GMT) and every claim on the cell in this repository, including the best value known for it (merged: #1347 3400; closed: #1262 3387, #1281 3393), and does not exceed the upper bound 10460 (label KT); rebuild.sh replays run 14 (random seed 5081) from the included 3400-word code, and its one run (how-we-built-it/logs/rebuild-run.log) reproduced the object byte for byte; runs 1 to 13 are documented and not replayed in this package.
