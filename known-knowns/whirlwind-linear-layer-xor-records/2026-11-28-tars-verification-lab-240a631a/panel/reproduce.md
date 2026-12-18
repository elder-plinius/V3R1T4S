# Panel — REPRODUCE

context: fresh independent subagent (knowledgeWork), given only the handoff and a copy of claim/; did not read REPORT.md, LOG.md, attempts/ or other panel files.

## Definition used (quoted from CLAIM.md, bank verification method)
"Represent input wire i by the 32-bit vector 1<<i. Propagate XOR coefficient vectors through every gate, reject any wire used before it is defined, and compare the 32 output vectors with the rows of the reference matrix fetched independently (never a claimant-supplied target). Count all XOR gates. Calibrate the convention first on the 159-gate Appendix C sequence of the ToSC paper, which reproduces Whirlwind_M0.txt."
Matrix convention: "row r = output bit r, column c = input bit c".

## What I did
1. Wrote my own checker (my_check.py, in my working copy) before opening check_slp.py: strict line grammar `w<k> = <a> ^ <b>`, rejects redefinition, use-before-definition, a==b, content after `outputs:`, requires 32 defined output wires.
2. Fetched the reference independently: https://raw.githubusercontent.com/rub-hgi/shorter_linear_slps_for_mds_matrices/master/matrices_bp_format/Whirlwind_M0.txt — HTTP 200 at 2026-11-28T20:55:05Z (21:55 Europe/Zurich), sha256 4c62fb3f3f27cc3c385545c5cc50a991ba46b226169437280eea0ba143187718, byte-identical to data/Whirlwind_M0.txt.
3. object/Whirlwind_M0_153.slp sha256 240a631a2e7c0ef5fcf08a8d086b4f115b6d1b3b476698f1af5e396ed280eb55 (matches REPRODUCE.md).
4. Result on the object vs the fetched matrix: 153 gates, all 32 output rows match (0 mismatching rows); wires w1..w153 defined consecutively, each exactly once; 32 distinct output wires; no zero wires; the transposed matrix does NOT match (convention is discriminating).
5. Calibration, independent of the author's .slp expansion: simulated published/appC_M0_159_inplace.txt (159 in-place ops) under all four operand/output-map conventions; exactly one (pair (a,b) means x_b ^= x_a, y_r = state[outputs[r]]) reproduces the matrix. The author's expanded published/appC_M0_159.slp also checks: 159 gates, match True.
6. Author's check_slp.py (read afterwards) agrees: gates=153 matches_matrix=True; gates=159 matches_matrix=True.
7. Determinism: three repeated runs give identical output (hash-identical).

No proof steps or exhaustive search are claimed; nothing to re-derive beyond the direct circuit evaluation, which is complete (not sampled).
Scope of this review: correctness and gate count only. Novelty/bar (159 published -> <=158) is for the NOVELTY reviewer.

verdict: PASS — the 153-XOR SLP computes exactly Whirlwind M0 under the calibrated convention.
pass: true
