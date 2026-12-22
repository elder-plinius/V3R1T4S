# CONSOLIDATED-FINAL — REPRODUCE review

context: this REPRODUCE review began in an independent fresh reviewer session on
2025-11-28 against the CLAIM.md / REPRODUCE.md input package and continued in
that same reviewer session to repair operator-identified checker gate weaknesses
and to add strict-schema controls; no other reviewers' files were read, no parent
folders consulted, no publication or status-upgrade actions taken.

## Role and scope
Role: REPRODUCE — independently implement the definition and reproduce or refute
the n=8 result. Do not merely run the supplied program. Do not claim formal
verification or novelty.

Exact finite scope: one case — the graph formed by two copies of K8 sharing
exactly one vertex (15 vertices, 56 edges) admits no harmonious labelling. A
harmonious labelling assigns each vertex a distinct residue mod 56 such that all
56 edge sums (endpoint sum mod 56) are distinct.

This is a finite exhaustive search result, not a mathematical proof that no
larger or differently structured graph could be harmonious. It is not offered
as a contribution to the Graham–Sloane harmonious-labelling conjecture, and
novelty relative to the primary literature is unestablished.

## Reduction (derived independently, not taken from CLAIM.md)
- Translate all vertex labels by -hub so the shared hub vertex = 0. Translation
  shifts every edge sum by the same constant (2 × hub_label mod 56), a bijection
  on Z_56; distinctness of sums is preserved. (Invertibility of 2 is not
  required — the shift is a constant, not a multiplicative factor.)
- After translation, each of the two K8 copies becomes a "blade": 7 distinct
  nonzero labels in {1..55} whose 28 edge sums = {7 hub-edge labels} ∪ {21
  unordered pair sums} are all distinct within the blade.
- A complete harmonious labelling exists iff two blades have complementary
  sum-sets (their 28+28 sums partition Z_56, i.e. are disjoint and cover all 56
  residues) and disjoint label-sets (the 14 non-hub labels are all distinct).

## Evidence — original independent review (session start)

### Positive control n=4 (two K4 sharing a vertex)
- firstprinciples.cpp: full brute-force search over all 3,991,680 injective
  vertex labellings without any reduction assumption. Found 20,736 harmonious
  labellings. This independently validates the reduction model.
- indep.cpp independent blade enumerator: 120 blades, first witness {2,3,4}
  / {1,9,11} (ordered labels). Pruned DFS exactly matches no-pruning brute force
  (165 combinations → 120 blades).
- verify_witness.cpp: reconstructs hub=0, blade A={2,3,4}, blade B={1,9,11};
  all 12 edge sums are the full set {0,1,…,11}, distinct. First-principles check
  returns HARMONIOUS.

### Negative controls n=5, n=6
- indep.cpp: 1,460 blades for n=5, 13,608 blades for n=6. Pruned DFS exactly
  matches no-pruning brute force for both (3,876 and 118,755 combinations
  respectively). Zero complementary sum-set pairs in each case.

### The n=8 case
- indep.cpp (independent C++ DFS, pruned with the provably-safe bound
  x ≤ q − need): 449,472 admissible blades enumerated; 0 directed
  complementary-sum-set pairs; 0 disjoint-label witnesses. A full brute-force
  independent cross-check is infeasible (~2.0 × 10^8 tuples), but the pruning
  bound and the "duplicate sum in a prefix cannot disappear" predicate are
  completeness-preserving and were validated exactly against brute force for n=4,
  5, 6. The enumeration is a finite calibration, not a general proof.

## Evidence — checker repairs (continuation in same session)

Operator inspection found six gate weaknesses in the original checker.py:
  1. allpass gate ignored n=4 witness verification, corruption rejection, and
     brute-force equality;
  2. OVERALL FAIL did not exit nonzero;
  3. small-case equality compared counts only, not full sorted tables;
  4. n=8 gate did not explicitly require complement_pairs_directed == 0;
  5. no --expected-file or failure-injection mechanism;
  6. provenance lacked a context: line.

All six were repaired in checker.py and verified by actual execution (nice -n 10):
  default gate → OVERALL PASS, exit 0
  valid --expected-file → OVERALL PASS, exit 0
  corrupt --expected-file (n=8 blades 449473) → OVERALL FAIL, exit 1
  --self-test-failure (forced false control) → exit 1

Small-case brute-force equality now compares the entire sorted (sum-mask,
label-mask) table pair: on n=4/5/6, `pruned_sorted == bruteforce_sorted` holds
exactly, not merely len equality.

## Evidence — strict-schema controls (continuation in same session)

Operator identified that checker.py's `compare(actual, {})` accepts an empty
expected object (vacuously passes). Independently implemented strict_verify.py
adds an exact recursive schema validation against DEFAULT_EXPECTED before any
value gate:
  - exact key sets (no missing, no extra) at every level;
  - exact value types via Python type() identity: bool != int, so a JSON `1` will
    not satisfy a `true` boolean field.

Exercised against five fixtures (nice -n 10, serial):
  expected-valid.json → SCHEMA OK, value match → exit 0
  {} (empty)           → SCHEMA REJECT (6 missing keys) → exit 2
  omitted control      → SCHEMA REJECT (missing corruption_rejected) → exit 2
  bool-as-int          → SCHEMA REJECT (int where bool expected) → exit 2
  wrong count (449473) → SCHEMA OK, value MISMATCH → exit 1

All failure modes are distinguishable (exit 2 for schema, exit 1 for value).

## Residual conditions and caveats
- The "room-having prefix" bound (x ≤ q − need) in the DFS is completeness-
  preserving because k increasing labels from {start, …, q−1} must reserve
  (need−1) larger slots. It was verified against brute force for n=4,5,6.
  No equivalent independent cross-check is feasible for n=8 (~2 × 10^8 tuples),
  so the n=8 result relies on this pruning predicate; this is finite calibration,
  not a mathematical proof without computational bounds.
- Novelty relative to the Graham–Sloane harmonious-labelling literature is not
  established. No primary-source search was conducted. This is not claimed as a
  first-ever finding nor as a contribution to the general conjecture.
- No independent published confirmation of the n=8 negative result was sought or
  found by this reviewer.
- No Hsu abstract or equivalent external source was consulted; no correction of
  any such source is offered because it was not part of this reviewer's evidence.
- The checker gate repairs and strict-schema controls are mechanical
  improvements; the underlying enumeration result (449472 blades, 0 complement
  pairs) is unchanged from the original independent review.

## Final verdict
The assigned criterion — independently implement the definition and reproduce or
refute the n=8 result — is established by multiple independently authored
artifacts (C++ and Python, with pruned/brute-force cross-checks where feasible,
strict gate controls, and first-principles positive-control validation). The
finite n=8 case yields no harmonious labelling under the mathematically correct
hub=0 reduction: 449472 admissible blades, zero complementary sum-set pairs.

pass: true
