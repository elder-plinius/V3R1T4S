# Commands that produced the object

All commands run from the package root. Python 3; the SAT search needs `python-sat` (Glucose 4), pinned in
how-we-built-it/requirements.txt; the floor script and the checkers are standard library only.

## 1. Seed and trivial-edit floor (published/ and tools/floor.py)

The seed is the published 48-gate MAJ_15 circuit published/maj15_size48.ckt (circuit_improvement, equal to the Cirbo
XAIG MAJ_15 value of Table 4). Fixing one input to 0 and one to 1 and then propagating constants and equivalent
wires gives a correct 42-gate MAJ_13 circuit: how-we-built-it/maj13_42_from_restriction.ckt.

    python3 tools/floor.py

This script is EXHAUSTIVE: for every published circuit with m >= 13 inputs it tries every choice of which inputs are
fixed to 0 and which to 1, and every output wire (plain and negated). It prints the number of combinations tried per
file (maj13: 1, maj15: 420, sort13: 1, sort14: 28, sort15: 420, sort16: 4480) and `FLOOR 42`; output saved in
logs/floor/floor_exhaustive_output.txt. The first version of the script (claim/tools/floor.py, the one the reviewers
received) sampled the sort files (150 to 999 permutations); its output is logs/floor/floor_sampled_original_output.txt
and it also ended at FLOOR 42.

## 2. SAT window resynthesis (the search that went from 42 to 40)

how-we-built-it/run_maj13.py START.ckt SEED MINUTES OUT.ckt PLATEAU runs random 4-to-8-gate windows (at most 7 window
inputs) through exact SAT resynthesis (how-we-built-it/satwin.py), with the care set taken from the 8192 inputs, and
accepts a replacement that is smaller, or equal in size when PLATEAU > 0 (probability PLATEAU of asking for an equal-size
replacement). Environment variables KMIN, KMAX, MAXIN and BUDGET override the window sizes, the maximal number of window
inputs and the SAT conflict budget. Example (one of the runs that reached 40):

    python3 -m venv .venv && .venv/bin/pip install -r how-we-built-it/requirements.txt
    .venv/bin/python how-we-built-it/run_maj13.py how-we-built-it/maj13_42_from_restriction.ckt 68 25 out.ckt 0.3

The runs are limited by wall time, not by a fixed number of iterations, so a rerun does not give the same result. The
claim is the saved file object/maj13_size40.ckt (the search wires were renamed x1..x13 and g1..g40; sha256 unchanged by
anything done after the claim was made).

What was actually run (logs in logs/satwin/, one file per process; "it N: a -> b" lines are accepted reductions):

| processes | start | seeds | minutes | plateau | windows | log files | result |
|---|---|---|---|---|---|---|---|
| s1, s2, s3 | 42-gate file | 17, 34, 51 | 25 planned, stopped by hand after about 5 | 0.0 | 4-7 gates, 7 inputs | log_s1.txt, log_s2.txt, log_s3.txt | 41 (s1-s3 stopped early; no END line) |
| s4, s5, s6, s7 | 42-gate file | 68, 85, 102, 119 | 25 | 0.3 | 4-7 gates, 7 inputs | log_s4.txt, log_s5.txt, log_s6.txt, log_s7.txt | s4, s5, s6: 40; s7: 41 |
| big1..big3 | 41-gate file (s1) | 101, 202, 303 | 22 planned, stopped by hand after about 4 | 0.2 | 7-10 gates, 8 inputs, budget 60000 | log_big_s1.txt, log_big_s2.txt, log_big_s3.txt | no reduction; no END line |
| p5_1..p5_3 | 40-gate file (s4) | 211, 422, 633 | 18 | 0.5 | 4-8 gates, 7 inputs, budget 30000 | log_p5_s1.txt, log_p5_s2.txt, log_p5_s3.txt | stayed at 40 |

The seed of the s4 run that produced the object is 68 (the object is the circuit that run saved as best_s4, renamed).
