# Panel: CRITERION — small-symmetric-function-circuit-size, claimed partial win p1 (MAJ_13, 40 gates)

context: knowledgeWork subagent
work copy: panel-work/criterion/ (copy of claim/); all paths below are relative to claim/.

## What was checked
- Success criterion and p1 read from V3R1T4S/known-unknowns/algorithms/small-symmetric-function-circuit-size.md (same text as repo/ copy and as quoted in CLAIM.md).
- Full success criterion: covers only SUM_n (B2 and AIG). MAJ_13 is not in it, so a full win is impossible here. The only possible match is p1.
- p1, read literally: (a) a B2 circuit, (b) for MAJ_n with n in {7,9,11,13,15}, output [x1+...+xn > n/2], (c) strictly fewer gates than the listed XAIG value (MAJ_13: 45), (d) checked on all inputs, (e) smaller than any MAJ_13 circuit in the circuit_improvement maj/sort folders and in IWLS 2023-2026 contest results.

## Findings
- object/maj13_size40.ckt: sha256 66b3b545...5ada matches CLAIM.md. My own bit-sliced checker (panel-work/criterion/my_verify.py, shares no code with the claim) finds header 40 = 40 gate lines, all 40 gates reachable from output g40, every gate has two distinct inputs that are already defined, no constant or projection truth tables, no constants, no unary gates, and gate types 0110x29, 0111x6, 0001x4, 0010x1. Output equals [popcount >= 7] (= [popcount > 13/2]) on all 8192 inputs. check_maj13.py agrees: 40 gates, 0 mismatches, PASS. Calibration file published/maj13_size46.ckt: 46 gates, PASS.
- Gate basis and counting: every gate is a 4-bit two-input truth table, so it is in B2. Inputs are free and no constants appear. The output is a gate wire, not a negated literal, so there is no hidden free output inverter. B2 size equals XAIG size with free negations, so comparing with the XAIG bar of 45 is the same measure the statement uses. This is not a B2 vs AIG mix-up.
- Function definition: the ">= 7" in check_maj13.py and the "2c > n" in tools/ckt.py both equal [x1+...+x13 > 13/2]. The definition is not stretched.
- Bars: 40 < 45 (listed Cirbo value; the statement says Table 3, CLAIM.md says Table 4, which does not matter), 40 < 46 (circuit_improvement maj13_size46.ckt, per TABLE_RECORD.md), and 40 < 52 (IWLS 2023 best, per TABLE_RECORD.md).
- Null model (trivial edits of published circuits): tools/floor.py prints FLOOR 42. I reran it exhaustively over all zero/one input-fixing combinations (panel-work/criterion/my_null.py, which reuses tools/simp.py but checks every result again against the target). Results: maj15_size48 gives 42, sort15_size73 gives 42, sort16_size83 gives 42 (floor.py sampled 43 here), and sort14_size68 gives 43. The floor stays at 42. So the listed bar of 45 is itself weak: published circuits give a 42-gate MAJ_13 with no new idea. The real baseline is 42, and 40 beats it by 2 gates. The win is real but small. A trivially derived result does not subsume it.

## Residual risks (not resolved from the claim folder)
- The published/*.ckt files and TABLE_RECORD.md come from the claimant. I did not compare them with upstream, because the brief limits this review to claim/ and the criterion.
- p1 asks for IWLS 2023-2026. TABLE_RECORD.md covers only 2023 and 2025 and says nothing about 2024 or 2026. It also dismisses IWLS 2025 as "AIG-only", but an AIG circuit is also a B2 circuit of at most the same size, so AIG tracks matter for p1. A sub-40 IWLS MAJ_13 is very unlikely: the 2023 best was 52, published AIG MAJ_13 is 58, and Cirbo (2025) still lists 45. Still, this part of the check is incomplete and should be confirmed before publication.
- No other MAJ_13 file in circuit_improvement was checked beyond what TABLE_RECORD.md says.

confirmed_scope: object/maj13_size40.ckt is a 40-gate straight-line program of two-input B2 gates (no constants or unary gates) that computes MAJ_13 = [x1+...+x13 > 13/2] exactly on all 8192 inputs, which is fewer than the listed XAIG bar of 45, the circuit_improvement maj13_size46.ckt (46), the IWLS 2023 best (52, as reported in TABLE_RECORD.md), and the 42-gate floor from restricting the published circuits in published/.

pass: true
