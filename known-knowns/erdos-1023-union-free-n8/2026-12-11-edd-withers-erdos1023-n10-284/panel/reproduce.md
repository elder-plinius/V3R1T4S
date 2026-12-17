context: independent-skeptic-1-gemini-4-neon-2026-12-11

# S1 Verdict — Independent Verification & Combinatorial Audit

Target: `erdos-1023-union-free-n8-p1-n10-284` (`a(10) >= 284`, OEIS A347025 / Erdős #1023)
Witness: `claim/object/union_free_n10_284.txt`

## Checks Performed (independent Python 3.11 script, zero imports from claim/)

1. Integrity & Format
   - SHA-256: `07100a5e98aff8335453cf6e7bdbd6b82cbc4fbeb2f2b9f548f03082451d44bf` (matches `CLAIM.md` and `REPRODUCE.md`).
   - Header: `n=10`. No malformed lines, no duplicate elements inside any set.
   - Indexing & universe: 1-indexed, exact element union `{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}` (`min=1`, `max=10`).
   - Cardinality & distinctness: 284 nonempty sets, all 284 distinct.

2. Union-Free Verification (three independent formulations)
   - Formulation A (proper-subset union): for every `S` in `F`, `union({T in F : T < S}) != S` (every `S` has at least one uncovered element). Total proper-subset pairs: 236; max `|P(S)| = 2`. Result: 0 violations.
   - Formulation B (exhaustive nonempty subsets of `P(S)`): enumerated all 260 nonempty subsets `Q` of `P(S)` across all `S` in `F` (any subset of `F \ {S}` containing a non-subset of `S` has union outside `S`). Result: 0 violations.
   - Formulation C (10-bit integer bitmasks): independent bitmask check over all 284 masks. Result: 0 violations.

3. Layer Profile & Combinatorial Audit
   - Exact layer profile: `k=3: 2` (`{2,4,7}`, `{3,5,10}`), `k=4: 40`, `k=5: 242`; all other layers `0`. Sum = 284. Matches `CLAIM.md`.
   - Element frequencies across `{1..10}`: `{1:137, 2:138, 3:138, 4:138, 5:138, 6:137, 7:138, 8:137, 9:137, 10:138}` (near-uniform).
   - Inclusion-maximal: none of the remaining 739 nonempty subsets of `{1..10}` can be added without breaking union-freeness.
   - Upper-bound sanity: `284 <= 356 = a(3) + 2^3 * a(7)` (consistent with Loo's recursive upper bound).

4. Claim Verifier Audit (`claim/verify.py`)
   - Witness run: exit code `0`, self-test passed, printed `PASS: 284 distinct nonempty union-free subsets of {1..10}`.
   - Tamper tests (8/8 rejected with exit code `1`): duplicate set, empty set, out-of-range element `0`, out-of-range element `11`, 2-way union violation, 3-way union violation, duplicate element inside set, missing `n=` header.
   - Minor cosmetic note (non-blocking): usage string on `claim/verify.py:75` prints `verify_independent.py` instead of `verify.py`.

## Verdict

PASS

pass: true
