*Internal skeptic report; relative paths refer to our run folder, not this package.*

context: independent-skeptic1-glm-5.3-nous-2026-12-15

# S1 Verdict — Independent Encoder & Verification (Skeptic 1)
Claim: erdos-1023-union-free-n8-p2-a8-le-87 — no union-free family of 88 nonempty
subsets of {1..8}, hence a(8) <= 87.

## Route taken
BOTH routes, and they agree:
1. OWN RE-SOLVE + OWN DRAT-TRIM. Wrote my own encoder from PREREG.md "Encoding"
   alone (before opening gen_cnf.py), validated it, re-solved n=8 k=88 with the
   kit-pinned CaDiCaL 3.0.1 and verified my own proof with the kit-pinned
   drat-trim.
2. BYTE-IDENTITY. My encoder's k=88 CNF is byte-identical to the shipped
   n8_k88.cnf (sha256 8a88d32307539a593de10ff5845c9bcda09e62dab9acd111d2c33a5b92393d78,
   both from claim/sha256.txt and regenerated), and the shipped drat log
   (output/n8_k88_drat.log) contains the literal `s VERIFIED` with drat exit 0.

## Independent encoder
Written from the PREREG description alone: x_S vars (var = bitmask), privacy
aux p_{S,e} with p_{S,e} -> not x_T for nonempty proper T subset S containing e,
x_S -> OR_{e in S} p_{S,e}, at-least-k via y_i = not x_i with Sinz sequential
at-most-(N-k). Three genuine bugs surfaced during independent validation, all
fixed before any n=8 work: (i) proper-subset enumeration included T=S and
missed T={e}; (ii) Sinz monotonicity clause inverted (unsound); (iii) Sinz
accumulator clauses (¬y_{i+1} ∨ ¬s_{i,j} ∨ s_{i+1,j+1}) missing entirely —
without them cardinality is unenforced and every instance is SAT.

## Validation
- n=3 exhaustive equivalence: for all 128 x-assignments, my CNF is SAT iff the
  assignment is a union-free family (0 mismatches; brute-force reference).
- Published exacts, both directions: n=5 k=14 UNSAT / k=13 SAT; n=6 k=25 UNSAT /
  k=24 SAT; n=7 k=45 UNSAT / k=44 SAT. All 8 MATCH (CaDiCaL exit 20/10).
- SAT models at k=13, 24, 44 pass my own frozenset union-free checker (no member
  equals the union of any nonempty combination of other members).

## n=8 controls and re-solve
- k=89 known-answer control: my aligned encoder reproduces the shipped artifact
  byte-identically, sha256 0584813f7baeb9c367517219dfb0f114e71ed68a519b5c44b79402e2d3b9083c — PASS.
- k=88: my CNF byte-identical to shipped n8_k88.cnf (8a88d323...).
- My own solve: `s UNSATISFIABLE`, exit 20, 1833.22s, 201.58 MB peak RSS.
- My own proof: 2,798,344,273 bytes, sha256 c9e27b0d9befe8f4ccc88c6df37cd5d39a8f7b1c438b949cec8f7a7cee84c09c —
  byte-identical to the shipped proof hash in the claim.
- My own drat-trim on my own CNF+proof pair: literal `s VERIFIED`, drat exit 0,
  1714.163s, 0 RAT lemmas in core. (Shipped log independently shows the same
  literal on the same hashes.)

## Caveats (scope, not doubt)
- Deterministic reproduction of an identical proof does not add independent
  confirmation beyond the encoder independence established above; the strength
  here is the from-scratch encoder, exact-value validation, and checker-passing
  SAT models.
- UNSAT at k=88 bounds a(8) <= 87 only; says nothing about a(9) or asymptotics.
- a(8) in [80, 87] additionally relies on the external a(8) >= 80 lower bound,
  which I did not re-derive.

Conclusion: the encoding is a faithful model of union-freeness with at-least-k
cardinality, the exact-value behaviour matches published values in all tested
directions, and the k=88 UNSAT is certified by a drat-trim-verified DRAT proof
that I generated and checked myself.

pass: true
