> Copy of the claim/CLAIM.md that the three reviewers received (paths in the text are relative to claim/). See ERRATA.md for the corrections made after the external audit.

# Claim: small-symmetric-function-circuit-size, partial win p1, MAJ_13 in B2 with 40 gates

claim: The straight-line program object/maj13_size40.ckt (sha256 66b3b545bb8b2798756a9ef4a815e5073f938859fe1e53a1955f5204b64e5ada) has 40 two-input gates and computes MAJ_13(x1..x13) = [x1+...+x13 > 13/2] exactly on all 8192 inputs; the listed bar is 45 (Cirbo, AAAI 2025, Table 4, XAIG MAJ_13).
target_id: small-symmetric-function-circuit-size
partial win named: p1 (MAJ_n, n = 13)
object: object/maj13_size40.ckt (circuit_improvement .ckt format: header 'n G m', input names, G lines 'out in1 in2 tt' with tt = f(0,0) f(0,1) f(1,0) f(1,1), then the output wire)
gate types used: 0110 XOR (29), 0111 OR (6), 0001 AND (4), 0010 a AND NOT b (1). No constants, no unary gates.
bar: 45 (Cirbo Table 4); circuit_improvement maj13_size46.ckt = 46; IWLS 2023 best 52. Values found in other sources: TABLE_RECORD.md.
status_source: https://arxiv.org/abs/2509.13966

## Success criterion and partial win (bank, verbatim)
Success means an explicit circuit, as a straight-line program over two-input gates with each gate's 4-bit truth table, that computes the stated multi-output function exactly on all 2^n inputs and has STRICTLY FEWER gates (direction: min) than the value listed in the statement for that function and basis: SUM_n in B2 for n in {6, 7, 8, 9, 10, 11, 15, 16, 31}, or in the AIG basis for n in {5, 7, 9, 11, 15}. For SUM_n the outputs are the ceil(log2(n+1)) bits of x1+...+xn. Gate count is the number of two-input gates; inputs and constants are free; in the AIG basis only AND gates count and negations are free. A candidate must also beat every smaller circuit for the same function and basis published at claim time: re-check the three primary papers, the circuit_improvement circuits folder, what the current Cirbo generators produce, and any IWLS 2023-2026 contest circuit whose truth table equals the function.

p1: A B2 circuit with strictly fewer gates than listed for XAIG MAJ_n (n in {7, 9, 11, 13, 15}; output [x1+...+xn > n/2]) or SORT_n (n in 12..16; outputs the sorted input bits), verified exhaustively, and also smaller than any circuit for the same function in the circuit_improvement maj/sort folders and the IWLS 2023-2026 contest results.

Listed values in the statement: Cirbo lists XAIG MAJ_7, 9, 11, 13, 15 <= 17, 24, 31, 45, 48.

## Provenance
Seeded from a published object: published/maj15_size48.ckt (circuit_improvement, = Cirbo MAJ_15 48) with one input fixed to 0 and one to 1, followed by constant and functional propagation: 42 gates. Restricting the other published circuits in published/ gives at best 42 as well (tools/floor.py, prints FLOOR 42). The 42-gate circuit was then reduced to 40 by SAT-based exact resynthesis of windows of 4 to 8 gates (care set = input patterns of the window that occur on the 8192 inputs), with equal-size replacement moves allowed. So the object beats the trivial-edit floor (42) by 2 gates and the listed bar (45) by 5.

## Not claimed
Nothing about optimality of 40; no other n, no SORT, no SUM, no AIG-basis claim; no depth claim.
