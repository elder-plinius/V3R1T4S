# REPRODUCE — whirlwind-linear-layer-xor-records (Whirlwind M1, 158 gates)

context: fresh independent subagent reviewer (knowledgeWork), started with only the claim/ copy and the REPRODUCE role brief from PANEL_HANDOFF.md; worked on a private copy in panel-work/reproduce/

## Definition used (quoted from claim/CLAIM.md, bank verification method)
"Represent input wire i by the 32-bit vector 1<<i. Propagate XOR coefficient vectors through every gate, reject any wire used before it is defined, and compare the 32 output vectors with the rows of the reference matrix fetched independently (never a claimant-supplied target). Count all XOR gates."
Criterion: "only two-input XOR gates on the 32 input wires and earlier gate outputs (free fan-out and wire renaming ...) ... row r = output bit r, column c = input bit c ... M1 with at most 168".

## Independent checker
I wrote my own checker (panel-work/reproduce/my_check.py) before opening claim/check_slp.py. It is strict: each line must match `w<k> = <a> ^ <b>` exactly; it rejects redefinition, any operand not defined yet, a ^ a, unparsable lines and anything after `outputs:`; it needs exactly 32 defined output wires; it compares output r with matrix row r (bit c = column c).

## Independent reference
Fetched again at 2026-11-28T21:10:34Z (22:10 UTC+1), HTTP 200:
https://raw.githubusercontent.com/rub-hgi/shorter_linear_slps_for_mds_matrices/master/matrices_bp_format/Whirlwind_M1.txt
sha256 d638403f3bef4606cdb323c285101cc2a2cf6146b128e6f40c81d3e64666140a, byte-identical to data/Whirlwind_M1.txt.
Also fetched Whirlwind_M0.txt (sha256 4c62fb3f...7718) for the negative control.

## Results
- object/Whirlwind_M1_158.slp (sha256 6b56b0bc...2ccab, matches REPRODUCE.md): gates=158, all 32 outputs equal the freshly fetched M1 rows, 32 distinct output wires, no dead gates, gate names w1..w158 in order, no stray characters. Same result on 3 repeat runs (deterministic).
- Negative control vs freshly fetched M0: all 32 rows differ, so the check fails as it should.
- Calibration: published/repo_M1_169.slp gives gates=169 and matches M1. I also fetched the original sequence myself (DerryAlex/circulant_synth @73ff05008ae1d9445a69bc792653726cdccdca5b, results/size/Whirlwind_M1.txt, sha256 64575f58...be9d). Read as (src,dst) pairs x_dst ^= x_src, it has 169 operations. Its final registers equal the M1 rows up to an output relabelling, which the criterion allows as wire renaming. Checked gate by gate, repo_M1_169.slp is a faithful expansion of it. So the convention is calibrated.
- The author's check_slp.py, run on the freshly fetched matrices, agrees: 158/True, 169/True, and 158/False on M0.
- My copy of the claim files has the same hashes as the originals. I edited no author files.

## Scope note
This file only checks that the circuit is correct and has 158 gates (158 <= 168). Whether it is new and beats everything known is outside REPRODUCE. That is for the novelty and criterion reviews.

pass: true
