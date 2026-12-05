# CONSOLIDATED-FINAL.md — CRITERION review (consolidated)

context: this review was initiated as a fresh independent CRITERION reviewer session against
the untrusted input in [reviewer working directory]/. The reviewer produced verdict.md,
then continued in the same reviewer session to inspect the final-input reproduction artifact
package (checker.py, strict_verify.py, fixtures, receipts), producing FINAL-INTEGRATION.md,
subsequently COMPLETENESS-ADDENDUM.md, and finally COMPLETENESS-CORRECTION.md to repair an
invariant over-claim. All prior files are preserved unmodified. No other reviewer verdicts
or outputs were read. This document consolidates that reviewer's own work only.

## Exact finite scope
the single finite case: the graph formed by two complete graphs K8 sharing exactly one
vertex (the wedge of two K8). 15 vertices, 56 edges. The claim: this graph admits NO
harmonious labelling (injective vertex labels into Z_56 with all 56 edge sums distinct mod
56). This is a one-case computational exclusion, NOT the full Graham–Sloane harmonious
labelling conjecture and not a claim about any other n or graph.

## What the reviewer established (own execution, not trust of provided code)

### 1. Definition check
Harmonious labelling per Graham & Sloane, "On Additive Bases and Harmonious Graphs",
SIAM J. Alg. Discrete Math. 1 (1980) 382–404, confirmed via MathWorld and Gallian's
dynamic survey DS6: exactly the definition used in the claim (injective Z_q vertex labels,
edge sums mod q all distinct). No definitional mismatch.

### 2. Reduction verification
Translate all labels so the shared hub = 0. Additive translation y -> y+c is a bijection
on Z_q, preserving distinctness of all edge sums unconditionally. After translation, each
K8 side ("blade") has hub 0 and 7 nonzero labels, producing 28 edge sums: the 7 labels
themselves (hub edges 0+x_i) + 21 unordered pair sums (x_i+x_j). For a full harmonious
labelling, both blades' 28-sum sets must be complementary in Z_56 and their non-hub label
sets must be disjoint. This is a bijective correspondence: every harmonious labelling maps
to such a pair, and every such pair maps back. The claim's remark about "2 not invertible
mod 56" is a red herring (invertibility is irrelevant to additive shift), but the
conclusion is correct.

### 3. Independent enumeration (two independent implementations)

Provided binary (complement.cpp, compiled per CLAIM.md):
  n=4: FOUND, blade_count=120, witness X=[2,3,4] Y=[1,9,11]
  n=5: EXHAUSTIVE_NONE, blade_count=1460, complement_pairs_directed=0
  n=6: EXHAUSTIVE_NONE, blade_count=13608, complement_pairs_directed=0
  n=8: EXHAUSTIVE_NONE, blade_count=449472, complement_pairs_directed=0, 0.34s

Independent reviewer Python reimplementation (indep.py, set-based, different recursion
and data structures, no code copied from C++):
  n=4: blades=120, sol found (different witness: labelset matches though ordering may
        differ)
  n=5: blades=1460, complement_pairs=0
  n=6: blades=13608, complement_pairs=0
  n=8: blades=449472, distinct_sumsets=407352, complement_pairs=0, 17.0s

Counts 120/1460/13608/449472 agree exactly across three implementations
(complement.cpp, checker.py's enumerate_pruned, my own indep.py).
All agree complement_pairs=0 for n=5,6,8 with no disjoint-label witness.

### 4. Positive and negative controls verified

Independent raw-graph brute force (indep.py brute mode): enumerate all injective labelings
of the literal wedge graph by permutations of Z_q and test edge sums directly:
  n=3 (wedge of two K3, 5 verts, q=6):  harmonious_found=0
  n=4 (wedge of two K4, 7 verts, q=12): harmonious_found=1
This independently confirms the reduction produces genuine harmonious labellings (n=4
witness exists) and matches the code's verdicts.

Checker.py's n=4 witness was verified from first principles by verify_full_graph() —
builds the actual 12 edges, checks distinct vertex labels and 12 distinct edge sums. ✓.

Checker.py's brute-force cross-check for n=4,5,6: enumerate_bruteforce (itertools over ALL
C(q-1,k) tuples, no pruning) and enumerate_pruned produce ENTIRE sorted tables that are
exactly equal, not merely same count. This is calibration — an implementation spot-check
at sizes small enough for exhaustive verification. It catches off-by-one, mask, and modulo
bugs.

### 5. Reproduction gate and strict controls (checker.py + strict_verify.py)

Both files were independently re-executed (nice 10, serial, each <120s).

checker.py default gate: computes actual object from scratch, compares all fields to
built-in DEFAULT_EXPECTED. Result: mismatches=[], OVERALL PASS, exit 0. n=8 timing ~12.9s.
n=8 actual: blades=449472, has_witness=false, complement_pairs_directed=0.

checker.py --expected-file expected-valid.json: OVERALL PASS, exit 0.

checker.py --self-test-failure: forces a false control (complement_pairs_directed 0→1);
exit 1, proving the failure path propagates nonzero.

strict_verify.py expected-valid.json: SCHEMA OK, value mismatches=[], STRICT OVERALL PASS,
exit 0.

strict_verify.py against reviewer-created malformed fixtures (then deleted):
  empty {}          → SCHEMA REJECT (missing keys), exit 2
  omitted key       → SCHEMA REJECT, exit 2
  bool-as-int (1)   → SCHEMA REJECT "type mismatch got int (1) expected bool", exit 2
  wrong count (8.blades=449473) → SCHEMA OK, value mismatch, exit 1 (distinguishable)

All gate behaviours confirmed: the package correctly accepts valid objects and rejects
malformed, wrong-type, and wrong-value inputs with distinct, documented exit codes.

### 6. Pruning completeness: the corrected induction

The completeness argument for the pruned DFS rests on a prefix induction, not on
small-n calibration. The invariant was repaired in COMPLETENESS-CORRECTION.md after an
operator-identified wording flaw (the earlier addendum over-claimed "all collision-free
prefixes", but prefixes with insufficient room to reach length 7 are correctly never
visited). The repaired invariant is:

  I(m): the DFS nodes at depth m are exactly the collision-free prefixes T=(x_1<...<x_m)
  that also have room to reach length 7 (x_m <= 48+m, equivalently 55 - x_m >= 7 - m,
  i.e. at least 7-m strictly-larger labels physically exist in {1..55}), each visited once.

The induction holds because:
- Monotonicity: a sum collision in a prefix cannot be removed by extension (Sum(T) only
  grows), so pruning a conflicting prefix loses no admissible blade. (Pruning soundness.)
- Exact tail bound: x <= q - need (= 49+m at step m→m+1) is the necessary AND sufficient
  condition for a strictly-increasing (need)-completion within {1..55}, so no candidate
  label is skipped and no label without room is tried.
- Guards: the two `continue` checks (label already a sum; pair sum collides) are exactly
  the collision-free extension condition; the loop bound + guards together biject between
  iterations and valid children.
- Every admissible full blade L has x_7 <= 55, so its length-m prefix satisfies
  x_m <= x_7 - (7-m) <= 48+m, hence has room and is visited; L itself is generated.
- Every depth-7 leaf is collision-free by construction (each append preserved it), so
  every recorded blade is admissible.
- Unique parent yields no duplicates.

Room and collision-freedom are explicitly distinguished: room is a structural/positional
condition (enough larger labels exist), while collision-freedom is enforced by the guards.
The proof does not assume that room implies a collision-free completion; it only needs that
admissible blades' prefixes always have room (true), and collisions are filtered by guards,
never by the bound.

This induction is the actual exhaustiveness proof; it is valid uniformly in n and therefore
applies to n=8. The n=4,5,6 brute-force agreement and the operator's reported unpruned n=8
verification (see below) are calibration, not proof.

### 7. Calibration vs proof, explicitly distinguished

- PROOF: the prefix induction (section 6) establishes that the DFS enumerates exactly the
  admissible blades for n=8, with no gaps and no duplicates. It is a mathematical argument
  about the algorithm, independent of any particular n's runtime agreement.
- CALIBRATION:
  (a) n=4,5,6: enumerate_pruned == enumerate_bruteforce over full sorted tables (reviewer's
      own execution). Catches implementation bugs on instances exhaustive enough to serve
      as spot-checks.
  (b) UNTRUSTED SUPPLEMENTAL: operator reports a no-pruning C++ enumeration of all
      C(55,7) = 202,927,725 increasing tuples in 2.24711s, finding 449472 admissible
      blades and exact full-table equality with the pruned DFS at n=8. The reviewer
      verified only the arithmetic C(55,7) = 202,927,725 (math.comb). The enumeration
      result, timing, and equality claim are UNTRUSTED SUPPLEMENTAL cited here as the
      operator's execution, not the reviewer's. If accurate, it would be an n=8 calibration
      but does not alter the proof.

The finite result does not depend on any calibration for its logical force; the induction
carries it.

## Residual conditions

### Already resolved
1. The invariant in COMPLETENESS-ADDENDUM.md over-claimed; repaired in
   COMPLETENESS-CORRECTION.md to include the room qualifier. The corrected induction is
   sound as verified above. No further repair needed.
2. FINAL-INTEGRATION.md originally mislabeled the small-n calibration as "the proof";
   COMPLETENESS-ADDENDUM.md and COMPLETENESS-CORRECTION.md separate calibration from proof
   correctly. The original FINAL-INTEGRATION.md is preserved; the corrected framing is in
   the later addenda and this consolidation.

### Caveats and unread sources
- Novelty relative to the broader harmonious-labelling literature is NOT ESTABLISHED in
  this review. No claim of first discovery or global absence is made; the scope is strictly
  the one finite n=8 case. No literature search beyond the primary definition (Graham &
  Sloane 1980) was performed. If there is a prior result concerning the K8 wedge (e.g. in
  an abstract by Hsu or others), it was not read or assessed in this review. The
  correctness of the finite exclusion is established; its status in the literature is
  unaddressed.
- The reduction relies on the translation hub→0 being a bijection, which holds for
  additive shift on Z_q unconditionally. Verified.
- The bitmask approach (uint64_t, q=56 < 63) has no overflow; Python ints have arbitrary
  precision. No arithmetic overflow risk.
- Fermat/large-proof jobs were excluded per reviewer instructions; only local small
  computations were used.
- No formal verification: the claim is established by computational enumeration
  cross-checked by independent reimplementation and backed by a mathematical induction
  argument. It is not a machine-checked proof in a proof assistant.

## Genuine final verdict

This CRITERION reviewer finds, based on its own independent reimplementation,
cross-check, induction proof (with corrected invariant), and direct gate re-execution,
that the finite claim holds:

The graph of two copies of K8 sharing exactly one vertex (15 vertices, 56 edges) admits no
harmonious labelling.

pass: true
