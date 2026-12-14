*Internal skeptic report; relative paths refer to our run folder, not this package.*

context: independent-skeptic2-glm-5.3-nous-2026-12-14

# S2 verdict — Mathematical Definition & Certificate Audit
Claim: erdos-1023-union-free-n8-p2-a8-le-88 (no union-free family of 89 nonempty subsets of {1..8}; a(8) <= 88)
Skeptic 2, independent audit, 2026-12-14. Everything below was checked by me directly, not taken from the claim.

## 1. Does the result satisfy p2 as worded (DRAT vs LRAT)?

p2 (bank targets.json, id erdos-1023-union-free-n8): "A certified upper bound a(8) <= 88 or lower, i.e. an LRAT-checked UNSAT proof (or VIPR certificate) that no union-free family of size 89 on {1..8} exists, on a CNF/ILP the skeptic regenerates from the published encoding."

The artifact is a 4.0 GB binary DRAT proof checked by kit-pinned drat-trim. Literal verdict line from attempts/l1-sat-upperbound/output/n8_k89_drat.log:

    s VERIFIED
    ...
    drat exit 0 Mon Dec 14 05:14:46 UTC 2026

Decision: DRAT + drat-trim 's VERIFIED' SATISFIES the criterion's intent; an LRAT re-issue is NOT required. Justification:
- The criterion itself is a disjunction ("LRAT-checked ... (or VIPR certificate)"), so the operative requirement is a recognised machine-checked refutation certificate, not one specific format.
- DRAT checked by drat-trim is the field-standard UNSAT certificate route (the same proof relation LRAT certifies: every added clause is a propagational/rational consequence, ending in the empty clause). drat-trim is the canonical DRAT checker.
- The chain is fully pinned: I verified the sha256s in claim/sha256.txt against the on-disk n8_k89.cnf, n8_k89.sol and n8_k89.proof — all OK; drat-trim's log states it parsed 29914 variables / 73920 clauses (matches the CNF header 'p cnf 29914 73920') and read 3994170348 bytes of proof (matches the proof file's exact byte size on disk).
- The "skeptic regenerates from the published encoding" clause is the substantive part, and I performed it (section 2).

Recommendation only: if this is later dressed for external submission, an LRAT re-issue (e.g. drat-trim's LRAT output mode) would remove the letter-vs-artifact mismatch. Not a gate for p2.

## 2. Does the encoding provably capture A347025?

I re-implemented the encoder from PREREG.md "Encoding" alone (no reference to gen_cnf.py) and diffed against the pinned CNF: byte-identical for n8_k89.cnf AND the n7_k45 control. Variable arithmetic independently confirms 255 + 1024 + 28635 = 29914 vars.

Mathematical audit of the encoding (x_S true = S in family; per S and e in S an aux p_{S,e}):

- Soundness (CNF-satisfiable => union-free): x_S true forces some p_{S,e} true, which forces x_T false for every nonempty proper subset T of S containing e. If S were the union of other members, each such member is a nonempty proper subset of S (a union equal to S can only use subsets of S; none equals S), so none contains e and the union misses e. Contradiction. Distinctness is free (one variable per set); the empty set has no variable (A347025 convention).
- Completeness (union-free family of size >= k => CNF-satisfiable): if for some S in F every e in S were covered by some proper-subset member T_e of F, then the T_e (a nonempty set of OTHER members) would union to S, violating union-freeness. So every S in F has a private element e; set p_{S,e} true, all other p's false. All (a)-clauses hold since no proper subset containing e is in F; (b)-clauses hold; non-members have x_S false. Cardinality: the Sinz sequential at-most-(N-k) encoding on complements is a correct standard at-most constraint (I checked all four clause families; the "at least k members" reading is right: N = 255, m = 166).
- Any-cardinality unions are covered: the private-element condition is equivalent to "S is not the union of any nonempty subcollection of other members" (the union of ALL proper-subset members equals S iff some subcollection does). This is not the pairs-only (Erdos #447) weakening — the bank's first trap is avoided.

Empirical cross-checks, all consistent with published exacts: n7_k45 UNSAT, n7_k44 SAT, n8_k80 SAT; my own fresh checker (target's verifier semantics: union of all other proper-subset members != S, plus distinctness/nonemptiness/range) confirms the saved 44-set and 80-set witnesses are valid union-free families. The 80-set witness independently establishes a(8) >= 80, so the claim's [80, 88] interval statement stands even without PR #1047. Cosmetic only: gen_cnf.py line 60's comment says "literal -i" where the code (correctly) emits +i; comment bug, not a code bug.

## 3. Solver/verifier chain

- output/n8_k89.sol: exactly "s UNSATISFIABLE". CaDiCaL 3.0.1 (version line in log), exit 20 (UNSAT) in both the log's final line and output/n8_k89.done.
- No timeout: log line "total real time since initialization: 2869.63 seconds" vs the -t 5400 cap set in the log's limit banner. 2869.63 < 5400.
- drat-trim: "s VERIFIED", exit 0, 3196.727s, on the hash-pinned CNF+proof pair (see section 1). 0 RAT lemmas in core — the proof is RUP-checkable throughout, the strongest case.

## 4. Overreach

None. The claim states only a(8) <= 88 and the resulting interval [80, 88]. README "Do NOT infer" explicitly bars a(9)/a(10)/asymptotic inference and treats timeout as UNKNOWN. Nothing in the claim asserts exactness of 88 (p3 is untouched). Loo's a(8) <= 89 is cut strictly; the comparison with arXiv:1511.00170 is fair.

## Verdict

Encoding: sound and complete for the A347025 definition, regenerated byte-identically by this skeptic from PREREG.md alone. Certificate: drat-trim 's VERIFIED' on a hash-pinned CNF+proof pair satisfies p2's intent; LRAT re-issue optional. Solver chain: UNSAT, exit 20, within the time cap, proof verified. No overreach.

pass: true
