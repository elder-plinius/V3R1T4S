*Internal skeptic report; relative paths refer to our run folder, not this package.*

context: independent-skeptic2-glm-5.3-nous-2026-12-15

# S2 verdict — Mathematical Definition & Certificate Audit
Claim: erdos-1023-union-free-n8-p2-a8-le-87 (no union-free family of 88 nonempty subsets of {1..8}; a(8) <= 87, OEIS A347025)

## 1. Chain soundness — PASS
The k=88 encoding asserts "at least 88 family members" (Sinz at-most-(N-k) on complements, N=255, k=88). UNSAT therefore rules out every family of size >= 88, giving a(8) <= 87 directly. Monotonicity is the trivial direction the claim needs: a union-free family of 89 contains an 88-subfamily, so k=89 UNSAT is implied and serves only as a consistency/control run (already panelled 3/3 on 2026-12-14). The README does not lean on the k=89 run for the claim's force; no overreach in the chain itself.

## 2. Solver/verifier chain — PASS (one citation nit)
Verified on disk:
- attempts/l1-sat-k88/output/n8_k88.sol, line 1: `s UNSATISFIABLE` (CaDiCaL -w writes the verdict there).
- attempts/l1-sat-k88/output/n8_k88.log, final lines: `c total process time since initialization:      1724.52    seconds` and `c exit 20`; `c maximum resident set size of process: 225.88 MB`. 1724.52s < 7200s cap — not a timeout. EXIT file: `cadical exit 20`.
- attempts/l1-sat-k88/output/n8_k88_drat.log: `c parsing input formula with 30003 variables and 74096 clauses` (matches `p cnf 30003 74096` in n8_k88.cnf — exact-pair check), `c read 2798344273 bytes from proof file` (matches proof file size), `c 0 RAT lemmas in core`, `s VERIFIED`, `c verification time: 1751.166 seconds`. DRAT-EXIT file: `drat exit 0`.
- Hashes recomputed independently: n8_k88.cnf = 8a88d323...93d78 and n8_k88.proof = c9e27b0d...84c09c, both matching claim/sha256.txt and the README. Encoder reproduction control verified: attempts/l1-sat-k88/output/repro_k89.cnf sha256 = 0584813f...3b9083c, byte-identical to the shipped 2026-12-14 k=89 claim CNF.
Nit: README line 13 attributes `s UNSATISFIABLE` to n8_k88.log; the literal sits in n8_k88.sol (log carries exit 20). Cosmetic — both files shipped and hashed. Fix wording.

## 3. Certificate form — PASS
DRAT + drat-trim, not LRAT. Disclosed in README "Do NOT infer" line 26, including that the bank p2 wording says LRAT — same honest-scope disclosure as the k=89 claim. The criterion's "how a win is checked" names cake_lpr/VIPR as alternatives, not exclusions; drat-trim `s VERIFIED` with 0 RAT lemmas is a complete refutation certificate. Disclosure adequate.

## 4. Overreach — PASS
"Do NOT infer" correctly fences off a(9), a(10), asymptotics, and single-context status. Claim states [80, 87] with a(8) >= 80 attributed to open PR #1047 upstream (target doc's 79 lower bound is Schoenfield; the 80 is newer — noted as stated, not independently re-verified here). No claim of exactness of 87; the next-step section explicitly treats k=87 as a separate solve. No overreach found.

## 5. Attribution honesty — FAIL
README line 6: "strictly below Loo's published a(8) <= 89 (arXiv:1511.00170)". Wrong provenance. Loo's published table predates a(6)/a(7) and lists a(8) <= 119; the 89 is OUR evaluation of Loo's recursion a(8) <= a(h) + 2^h·a(n-h) with Blair's a(7) = 44 (June 2026). The target criterion's Traps section says this explicitly, and this exact mis-framing was the lesson logged at the k=89 gate. The number 89 is right; "Loo's published" is not. This is the one substantive failure: the README repeats a known, previously-corrected attribution error on the headline line.

Required fix (one line): change to "strictly below the best known bound a(8) <= 89 (Loo's 2015 recursion, arXiv:1511.00170, evaluated with Blair's a(7)=44, June 2026; Loo's own table lists 119) and below our own 2026-12-14 a(8) <= 88." Then re-gate this point only; items 1-4 need no re-work.

## Verdict
Certificates, chain, and scope discipline: sound and independently verified on disk. Fails solely on the k=89 gate's attribution lesson being repeated on the headline line. Fix line 6 and this passes.

pass: false

## Re-gate (after the one-line attribution fix to the claim README)
The single attribution failure above was fixed in the claim README and re-gated `pass: true`; the full re-gate report is shipped as `panel/S2_REGATE.md`.

pass: true
