# Panel — CRITERION (whirlwind-linear-layer-xor-records, M0)

context: fresh independent subagent (knowledgeWork), given only the CRITERION instruction of PANEL_HANDOFF.md; worked on a private copy of claim/; did not read REPORT.md, LOG.md, attempts/ or other panel files.

## Criterion read literally
Bank `success_criterion` (bank/targets.json, identical in both repo copies, and identical to the verbatim copy in CLAIM.md): a straight-line circuit of only two-input XOR gates on the 32 inputs and earlier gate outputs (free fan-out, new wires, one gate per step), computing the exact Whirlwind M0 map of rub-hgi `matrices_bp_format/Whirlwind_M0.txt` (row r = output bit r, column c = input bit c), with at most 158 XOR gates, full circuit plus output-wire mapping given, any conversion counted, no depth constraint, and strictly below the best comparable published count at claim time. `partial_wins` is empty, so only the full criterion can pass.

## Checks (own checker written from the definition, not check_slp.py)
- Reference matrix fetched independently (HTTP 200, 2026-11-28 20:55 UTC): sha256 4c62fb3f…187718, identical to data/Whirlwind_M0.txt.
- object/Whirlwind_M0_153.slp: every line matches `w<k> = <a> ^ <b>`; no redefinition; no wire used before defined; one `outputs:` line, last, 32 distinct wires. Gates = 153 ≤ 158.
- Output vectors equal the matrix rows (orientation row = output, bit c = input c): True. Transpose: False; M0 is not symmetric, so orientation is discriminating.
- No zero wires, no dead gates, no output is a bare input wire, no permutation/basis conversion hidden outside the count (outputs map directly to y0..y31 in order given).
- Calibration: published/appC_M0_159.slp under the same checker gives 159 gates, rows match True, transpose False — convention confirmed as the bank requires.
- Author's check_slp.py agrees (gates=153 matches_matrix=True).
- Gate model: the bank explicitly counts the paper's in-place s-XOR 159 as the bar in this g-XOR-style (new wires) model ("the lower published value is the bar (159, not 172)"). Claim does not assert an s-XOR/in-place record, optimality, depth, or anything about M1. No overstatement found.
- Null model / bar: quick search found nothing below 159 for M0 (ToSC 2026 = 159 s-XOR; GPU-BP ToSC/ePrint 2026/2520 = 172 g-XOR; NIST 183/185). Exhaustive novelty/composition check is the NOVELTY reviewer's job; this pass is conditional on that panel confirming no published value ≤ 153.

## Caveats
- The circuit is seeded from the published 159 sequence (stated in the claim's provenance) — whether that is a trivial edit is for NOVELTY; for the criterion it is irrelevant: 153 < 159 by 6 gates under the identical model.
- Pass applies to M0 only; M1 is not addressed by this claim.

confirmed_scope: object/Whirlwind_M0_153.slp is a 153-gate straight-line program of two-input XORs (new wires, free fan-out) that computes exactly the rub-hgi Whirlwind_M0.txt matrix in the row = output, column = input convention, meeting the bank's M0 bar of at most 158 gates and below the published 159.

pass: true
