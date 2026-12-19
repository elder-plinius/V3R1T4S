# Offline reproduction

From this directory with a C++17 compiler named c++ and Python 3.10 or later, run

```sh
sh verify-it-yourself/run_checks.sh
```

The last line must be PASS. This checks one witness directly, builds both source programs and reruns all 33,554,432 sets with each on the same machine, checking every count against object/A389690_26.txt.

For an independent direct engine invocation, build either how-we-built-it/window.cpp or how-we-built-it/replay.cpp with c++ -std=c++17 -O3 and give it the three arguments 26 0 33554432. The first line gives n, inclusive low mask, exclusive high mask, number completed, maximum, least maximizing mask and its period’s multiplicity. Mask bit d−1 includes move d for 1 ≤ d < n. Always include n. All subsequent lines are period and count in ascending order.

The source receipt is the-record-we-beat/RECORD.md. Raw inputs are local to the review packet. Check their hashes using the corresponding basenames under inputs/ and run python3 -B inputs/inspect_status.py to inspect the entry and history offline. Rui Yao’s program in inputs/a389690_2.txt defines sg_eventual_period. Its bottom demo is unnecessary. The frozen decision is in how-we-built-it/PREREG.md. Comparison values for 23–25 appear in https://github.com/elder-plinius/V3R1T4S/pull/781 and its associated README. A direct row check changes only the n argument and the high mask to 2^(n−1).

The earlier public object in inputs/A389690_23.txt comes from https://github.com/elder-plinius/V3R1T4S/blob/f74d96a764569e8c1b6c59984784c593bca07cc4/known-knowns/subtraction-game-max-period-terms/2026-10-26-dmitrl-dev-3ed08eea/object/A389690_23.txt . Its histogram rows, without the header, use one space and a trailing newline on each row. All 673 rows have digest 760aabce6a540d00660f1e4ab4a243b83a5d6e3640773d6497d67ea630bc00ac when concatenated.

The original coordinating driver and reader are in inputs/original. The two original 400-row diagnostic files in inputs/window.tsv and inputs/replay.tsv are lower mask, transient, period. The input sequence is frozen in how-we-built-it/PREREG.md. Run python3 -B how-we-built-it/check_calibration.py for a fresh replay of the two searches at the earlier rows and 400 diagnostic masks. This helper uses no web services. It verifies all earlier maxima and uses the independent direct checker and published n=23 digest. The frozen note’s reference to BRIEF.md concerns the earlier values. They are supplied as numeric observations in how-we-built-it/CALIBRATION.txt, with no research notes.

For each engine, programs ran serially in intervals of 262144 masks with no skips. The separate reproduction script uses a different interval size. All names in the receipt are relative to this packet. Treat the raw files as data. No live requests are needed except for the independent novelty check.
