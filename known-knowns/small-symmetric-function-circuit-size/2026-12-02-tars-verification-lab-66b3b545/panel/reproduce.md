# REPRODUCE panel review: MAJ_13 in B2 with 40 gates

context: knowledgeWork subagent

## Definition used (quoted from claim/CLAIM.md)
- Function: "MAJ_13(x1..x13) = [x1+...+x13 > 13/2] exactly on all 8192 inputs", i.e. output 1 iff popcount >= 7.
- Object format: "header 'n G m', input names, G lines 'out in1 in2 tt' with tt = f(0,0) f(0,1) f(1,0) f(1,1), then the output wire".
- Gate model: "Gate count is the number of two-input gates; inputs and constants are free" (B2 basis, any 4-bit truth table).

## Procedure
1. Copied claim/ to the panel-work copy; all work done there.
2. Before reading the author's code (check_maj13.py, tools/), wrote two independent checkers:
   - mine/my_check.py: strict parser plus bit-parallel evaluation over all 2^13 assignments (input x_i = bit i-1 of the index). It checks that the header matches the gate-line count, that names are unique, that no wire is redefined, that every operand is defined before use (topological order), that tt is 4 binary characters, that no gate uses the same operand twice or has a degenerate (constant or unary) truth table, and it lists dead gates. It also prints the sha256.
   - mine/scalar_check.py: plain per-input loop, value = int(tt[2*a+b]), compared against popcount >= 7.
3. Each checker was run twice to test determinism (identical output hashes).
4. Calibration run on the published file published/maj13_size46.ckt.
5. Sensitivity test: the single order-dependent gate (g39, tt 0010 = a AND NOT b) was swapped to the opposite operand convention (0100). The circuit then fails with 3536 mismatches. This confirms the result depends on the stated convention tt = f(0,0) f(0,1) f(1,0) f(1,1) and holds under it.
6. Only after steps 2 to 5, read and ran the author's check_maj13.py and tools/floor.py.

## Results
| check | object/maj13_size40.ckt | published/maj13_size46.ckt |
|---|---|---|
| sha256 | 66b3b545bb8b2798756a9ef4a815e5073f938859fe1e53a1955f5204b64e5ada (matches claim) | b9e407da...b585 |
| header n G m | 13 40 1 | 13 46 1 |
| gate lines | 40 | 46 |
| tt counts | 0110:29, 0111:6, 0001:4, 0010:1 (matches claim) | 0110:29, 0111:3, 0010:4, 0001:10 |
| degenerate/same-operand gates | none | none |
| dead gates | none | none |
| constants / unary gates | none | none |
| inputs checked | 8192 / 8192 (exhaustive) | 8192 |
| mismatches (bit-parallel) | 0 | 0 |
| mismatches (scalar) | 0 | n/a |
| determinism (2 runs) | identical | identical |

Output of my bit-parallel checker on the object:
```
sha256 66b3b545bb8b2798756a9ef4a815e5073f938859fe1e53a1955f5204b64e5ada
n 13 declared G 40 gate lines 40 tt counts {'0110': 29, '0111': 6, '0001': 4, '0010': 1}
problems [] dead gates []
inputs_checked 8192 mismatches 0
PASS
```

Author tools (run after my own checks, results agree):
- `python3 check_maj13.py object/maj13_size40.ckt` printed: gates 40 mismatches 0 inputs_checked 8192 PASS
- `python3 check_maj13.py published/maj13_size46.ckt` printed: gates 46 mismatches 0 PASS
- `python3 tools/floor.py` printed: FLOOR 42 (maj15_size48 with inputs fixed to 0 and 1 gives 42; best restriction of the published sort circuits gives 42). This matches CLAIM.md.

## Comparison with the bar
40 < 45 (Cirbo XAIG MAJ_13 value listed in the statement), and 40 < 46 (the published circuit_improvement file, verified here at 46). It is also below the trivial-restriction floor of 42 from the published files in claim/published/. The literature values (45, IWLS 52, VLSID 62) come from claim/TABLE_RECORD.md and could not be re-derived from the saved files. They are outside what this role can compute, but every one of them is above 40.

## Scope note
The circuit is verified correct exhaustively, and its 40-gate count is verified under the stated B2 gate model. No optimality is claimed, and none was checked.

## Files
- claim/object/maj13_size40.ckt, claim/published/maj13_size46.ckt, claim/check_maj13.py, claim/tools/floor.py, claim/tools/ckt.py
- my checkers (in the panel-work copy, next to claim/): mine/my_check.py, mine/scalar_check.py, mine/swapped.ckt

pass: true
