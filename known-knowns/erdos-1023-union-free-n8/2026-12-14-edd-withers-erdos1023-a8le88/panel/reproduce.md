*Internal skeptic report; relative paths refer to our run folder, not this package.*

context: independent-skeptic1-glm-5.3-nous-2026-12-14

# S1 VERDICT — Independent Encoder & Verification
Claim: erdos-1023-union-free-n8-p2-a8-le-88 (no union-free family of 89 subsets of {1..8}; a(8) <= 88)

## Route taken
FULL RE-SOLVE (route A), not route B: I re-implemented the encoder from
PREREG.md alone, validated it, generated my own n=8 k=89 CNF (different
variable layout than the shipped one: 43,698 vars / 101,488 clauses vs
29,914 / 73,920), solved it myself with CaDiCaL, and checked MY proof with
drat-trim. Nothing about my pipeline depends on the shipped CNF or proof.
Additionally confirmed the shipped n8_k89.cnf regenerates byte-identically
from the shipped gen_cnf.py (sha256 0584813f...e2d3b9083c = claim/sha256.txt).

## 1. Independent encoder (panel/s1_work/s1_gen_cnf.py)
Written from PREREG.md "Encoding" alone, before opening gen_cnf.py.
My first version had a Sinz carry-clause polarity bug (missing negation on
s_{i-1,j-1}); MY calibration battery caught it (frozen impossible-result
control n=3,k=5 returned SAT, and the k-threshold UNSAT controls returned
SAT with all-x-false models). Fixed; every calibration re-run from scratch.
Diff vs gen_cnf.py (details in panel/s1_work/ENCODER_DIFF.md): union-free
half logically identical clause-for-clause; cardinality half differs only
in presentation (fresh y_i + equivalence clauses vs direct -x_i literals;
rectangular vs triangular s-counter; edge-case handling). Same constraint.

## 2. Calibration against published exacts (my encoder, my checker)
Checker: panel/s1_work/s1_check.py (own frozenset union-free checker;
self-test brute-forces a(1)=1, a(2)=2, a(3)=4 over all subfamilies plus
negative controls — PASS).
- n=3 k=5 (impossible control, a(3)=4): UNSAT — correct.
- n=5: k=14 UNSAT; k=13 SAT, 13-family union-free PASS.
- n=6: k=25 UNSAT; k=24 SAT, 24-family union-free PASS.
- n=7: k=45 UNSAT, AND drat-trim on my n7_k45.cnf + my proof: literal
  `s VERIFIED` (31.5s, exit 0); k=44 SAT, 44-family union-free PASS.
- n=8 k=80 (extra): SAT, 80-family union-free PASS (independently
  re-confirms a(8) >= 80).

## 3. The real run (my artifacts, all under panel/s1_work/)
- CNF: cnf_n8_k89.cnf, 43,698 vars / 101,488 clauses,
  sha256 8e1233c37aab8e91efbff1cb641d881802da2d3402dec57ab78c62ff776d29f1
- Solver: CaDiCaL 3.0.1 (tools/cadical/build/cadical), nice 10, -t 5400.
- Verdict: s UNSATISFIABLE, exit 20, 1,313.03s real, 215.23 MB peak RSS.
  No timeout (cap 5400s not approached).
- Proof: n8_k89_s1.proof, 2,459,350,437 bytes binary DRAT,
  sha256 06decb370fa36817ed5b0a18b417bbbcf37ed985a2c8218a56309f50bd822eca
- Proof check: drat-trim (repo/tools/drat-trim/drat-trim, kit-pinned) on
  cnf_n8_k89.cnf + n8_k89_s1.proof: literal `s VERIFIED`, 0 RAT lemmas in
  core, verification time 1453.294s, exit 0
  (n8_k89_s1_drat.log, 2026-12-14T13:44:55Z).
- My n8_k89_s1.sol is byte-identical to the shipped n8_k89.sol (both are
  the 16-byte "s UNSATISFIABLE" witness), sha256 bde6e1eede96772c07c8ce29fd18088863815bd043aa59a06f11f5838cf8a162.

## Conclusion
A second, independently written encoder reproduces the result end-to-end:
all six published exact calibration points, the a(8)>=80 witness, UNSAT at
n=8 k=89 under a fresh solve, and a drat-trim-verified DRAT proof of that
UNSAT on my own CNF+proof pair. The claim's central computation is
confirmed. The encoding is single-family (privacy variables + Sinz) but the
union-free core is identical in both implementations, which the PREREG
fully specifies — I found no ambiguity that could mask a wrong constraint.
Scope note: DRAT/drat-trim (not LRAT) is the certificate format, as the
claim itself flags for the panel; I verified the same relation the claim
verified, independently.

pass: true
