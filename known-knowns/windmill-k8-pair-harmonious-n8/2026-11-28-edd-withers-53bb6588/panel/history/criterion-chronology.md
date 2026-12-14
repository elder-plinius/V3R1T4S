# criterion/verdict.md — packaging assembly of verbatim reviewer files

Packaging note (operator): this file was assembled for the required package
shape. Each section between a begin marker and an end marker below is a
byte-verbatim copy of the named workspace file at packaging time; its sha256
at packaging time is recorded at the begin marker. No reviewer text was
edited, summarised or reordered within a file; the originals remain
untouched in the workspace. Copies appear in the order the files were last
modified (the role verdict first, then its addenda and receipts, oldest
first). The last copy ends at end-of-file: its end marker is omitted so
that the file terminates with the reviewer's own final line.

---
**[begin verbatim copy 1 of 4]** [local review archive]/criterion/verdict.md (sha256 51e5bbbb99371f8bb5576148ad7d7248eb61f3773cda502725cc8470ec57ae85 at packaging time)

# Verdict — independent adversarial review

Reviewer: fresh independent reviewer (not the operator), role = CRITERION.

## Exact claim under review
The graph formed by two copies of K8 sharing exactly one vertex (the "wedge" of two K8)
admits NO harmonious labelling. This is a single finite case (15 vertices, 56 edges),
explicitly NOT the Graham–Sloane conjecture as a whole.

Formal statement checked: assign 15 distinct residues in Z_56 to the 15 vertices so that
the 56 edge sums (endpoint labels added mod 56) are all distinct. Claim: impossible.

## Primary-source definition check
Harmonious labelling, per Graham & Sloane, "On Additive Bases and Harmonious Graphs",
SIAM J. Algebraic Discrete Math. 1 (1980) 382–404, as reproduced by MathWorld
(https://mathworld.wolfram.com/HarmoniousGraph.html) and Gallian's dynamic survey DS6
(The Electronic Journal of Combinatorics DS6): a graph on q edges has an injective
labelling of its vertices by integers mod q such that the edge sums (mod q) are all
distinct. This matches CLAIM.md's definition exactly (15 vertices -> distinct residues
mod 56; 56 edge sums distinct; K8 has 28 edges, two disjoint-with-overlap copies give
28+28 = 56 edges, 8+8-1 = 15 vertices).

## The reduction (verified correct)
Translate all labels so the shared hub equals 0. A constant offset y -> y + c is a
bijection of Z_56, so distinctness of all 56 edge sums is preserved. (The claim's remark
about "2 not invertible mod 56" is a red herring — invertibility would matter only if one
divided by 2, not for an additive translation — but the conclusion is valid and loses
nothing.)

After translation, each blade (one K8) has hub 0 and 7 nonzero nonhub labels. Its 28 edge
sums are: the 7 hub edges (0 + x_i = x_i) plus the 21 unordered pair sums (x_i + x_j).
A complete solution is therefore exactly two blades whose 28-sum sets are complementary
in Z_56, with disjoint nonhub label sets (14 distinct nonzero labels total). This is a
bijective correspondence with harmonious labellings — no generality is lost.

The claimed enumeration is 449472 valid blades, and no complementary sum-set pair exists
(even before imposing label-disjointness).

## Real commands and results

Provided binary (compiled per CLAIM.md):
  clang++ -O2 -std=c++17 complement.cpp -o complement
  ./complement 4   -> FOUND, blade_count=120, X=[2,3,4] Y=[1,9,11]
  ./complement 5   -> EXHAUSTIVE_NONE, blade_count=1460, complement_pairs_directed=0
  ./complement 6   -> EXHAUSTIVE_NONE, blade_count=13608, complement_pairs_directed=0
  ./complement 8   -> EXHAUSTIVE_NONE, blade_count=449472,
                      complement_pairs_directed=0, nodes=3854265, 0.34s

Independent raw-graph brute force (my own code, indep.py): labels all 15(7) vertices of
the literal wedge graph by permutations of Z_q and test edge sums directly:
  brute n=3 (5 verts, q=6): harmonious_found=0
  brute n=4 (7 verts, q=12): harmonious_found=1   <-> matches FOUND above (positive control)

Independent reimplementation (my own Python, set-based sum construction, different
recursion and data structures from the C++ bitset code):
  n=4 blades=120 sol found
  n=5 blades=1460 complement_pairs=0 sol=None
  n=6 blades=13608 complement_pairs=0 sol=None
  n=8 blades=449472 distinct_sumsets=407352 complement_pairs=0 sol=None   (17s)

Blade counts are identical (120/1460/13608/449472) across two independent implementations,
and all agree the complementary-pair count is 0 for n=5,6,8 with no disjoint-label solution.

## Completeness argument (checked, sound)
- Increasing index order gives a unique canonical representative per label set (7-subset of
  {1..55}), so no blade is double counted or missed.
- Pruning is monotone: the accumulated sum set only grows as labels are appended, so a
  duplicate edge sum in a prefix can never be removed by extension — dropping such prefixes
  loses no solution.
- The loop bound x <= q - need (need = remaining slots) leaves exactly enough strictly
  larger labels (max valid nonhub label is 55 = q-1) to fill the remaining slots, so no
  candidate tail is truncated.
- Every harmonious labelling is captured because both blades must individually have 28
  distinct sums (a conflict inside a blade already violates the global 56-distinct
  requirement), so enumerating only internally-valid blades is complete.

## Objections / minor notes (none blocking)
- The "2 not invertible mod 56" parenthetical is misleadingly worded; correctness rests
  solely on additive translation being a bijection, which it is.
- Novelty (whether this exact case is already in the literature) is NOT established and is
  outside this criterion; this review establishes only correctness of the finite claim.
- Result is a computational exclusion, not a hand provable theorem.

## Unresolved conditions
None affecting the verdict. No blocked sources; the only retrieval was the public
definition, which was obtained.

## Final
pass: true

**[end verbatim copy 1 of 4]**

---
**[begin verbatim copy 2 of 4]** [local review archive]/criterion/final-input/FINAL-INTEGRATION.md (sha256 68595175475071b11a7bf9390ed69b529ce3b86def3e6f910d2e3bb3e4defdab at packaging time)

# FINAL-INTEGRATION.md — CRITERION integration review

context: fresh independent CRITERION reviewer (single context, not the operator), acting
alone against the untrusted final-input artifact package in
[local review archive]/criterion/final-input/. This review inspects the standalone reproduction
checker (checker.py) and the strict schema/type gate (strict_verify.py), and re-runs every
gate and every control locally (nice 10, serial, each < 120 s). It establishes only that
the compact standalone package supports the SINGLE finite n=8 case (two K8 sharing one
vertex has no harmonious labelling); it makes no claim about the full Graham–Sloane
conjecture, novelty, or formal verification.

## Provenance field
provenance-addendum.md "context" line: "fresh independent REPRODUCE review session, single
reviewer; standalone stdlib-only Python checker (checker.py) authored from first principles
and executed locally (nice 10); n=8 result computed as 449472 admissible blades with 0
complementary sum-set pairs; OVERALL PASS under default gate..." (full line is the file's
line 3). OPERATOR-REPLAY.json "scope": "clean-copy replay, not formal proof or global
novelty certification". STRICT-RECEIPT.md and CHECKER-FIX-RECEIPT.md carry their own
context lines. These provenance statements are consistent with what the package actually
does, as independently re-verified below.

## Exact artifact hashes (SHA-256, computed independently this session)
All 13 entries in SHA256.json were recomputed with `shasum -a 256` and match exactly:

checker.py              ee09ce00d141fdf3799375336edd129d19247f2accb52726eec4e1a180de7938
strict_verify.py        d8dea79c0a84230b8bcb0d19210e76848954e7f69b5d44f0396a01b1fca5c493
expected-valid.json     53bb658881857462cd04ab5c0932029d0d994b92306257d6df09bd31c233a345
provenance-addendum.md  ef7b33bfe63e5c8a4a6ad6cd09ac533bb5c84ef92db57a5398c48deccc586077
CHECKER-FIX-RECEIPT.md  7dcbba66f0ba25bffc63e9a193a2c856000e2835273cc392aae78e7f1ca6b7c7
STRICT-RECEIPT.md       0a35d19a617db020f6a6f2962655f8e69f59d318bfbcbb0ebb9015f2fe58b586
OPERATOR-REPLAY.json    05389b7887cc8cf1da5cf087bd3e73dde2a19a8e440f287f07aaef67a7597491
valid.log               2b79f909463e9971af276295fa07678e032152dc8b6acbe303397ead43c80fed
wrong-type.log          294d82547e5fbb68e2f12a55c06c1de2c37e2c1dbeec601fad666e4baceab45b
wrong-count.log         05cc7174bb31fde11ebd921e0288c16dc08e2724d492ca13fc5438e3f048fafa
omitted-control.log     9a2ea0288fbec158180b972059e416827c84abb79c5d6e89684f6c7dd1c2bd92
empty.log               dd6354285dd3d1a1f5f6f3410ef4284d3a8d6de2a56388b098aa08bfd0f7fd54

## Actual results (re-executed this session, real shell)

1) checker.py default gate (nice -n 10 python3 checker.py): EXIT=0, OVERALL PASS.
   actual object matches DEFAULT_EXPECTED on every field; mismatches=[].
   timing: n=4 ~0.0004s, n=5 ~0.008s, n=6 ~0.21s, n=8 ~12.9s (all < 120 s).
   n=8 -> blades=449472, has_witness=false, complement_pairs_directed=0.

2) checker.py --expected-file expected-valid.json: EXIT=0, OVERALL PASS.

3) checker.py --self-test-failure: forced n=8 complement_pairs_directed 0->1;
   EXIT=1 (false control propagates nonzero, as required).

4) strict_verify.py expected-valid.json: SCHEMA OK, STRICT OVERALL PASS, EXIT=0.

5) strict_verify.py controls (my own fixtures, then deleted):
   empty {}            -> SCHEMA REJECT (missing keys), EXIT=2
   omitted control key -> SCHEMA REJECT, EXIT=2
   bool-as-int         -> SCHEMA REJECT "type mismatch got int (1) expected bool", EXIT=2
   wrong count (8.blades=449473) -> SCHEMA OK but value mismatch, EXIT=1 (distinct mode)

## Gate enforcement — does it encode the graph-definition result and controls?
Yes. compute_actual() re-derives everything from the definition rather than asserting:
- enumerate_pruned(n) builds every admissible blade (k=n-1 increasing labels, all
  n(n-1)/2 sums = {labels} U {pair sums} distinct) for n=4,5,6,8.
- For n=4,5,6 it also runs enumerate_bruteforce(n) (itertools over ALL C(q-1,k) tuples,
  no pruning) and gates pruned == brute_force on the ENTIRE sorted (sum-mask,label-mask)
  tables, not just counts. This is the pruning-completeness proof, and it is independent
  of n, so the identical pruned logic is validated for n=8 where brute force is infeasible.
- n=8 is gated on blades==449472 AND complement_pairs_directed==0 AND has_witness==false.
- The reconstructed n=4 witness is verified by verify_full_graph() from first principles
  (builds the literal wedge-edge list, checks distinct vertex labels and 12 distinct edge
  sums), confirming the reduction yields genuine harmonious labellings (positive control).
- corruption_rejected==true proves the compare machinery detects a +1 blade-count change.
The gate fails (nonzero exit) on any single mismatched field; OVERALL FAIL exits 1, schema
failure exits 2, distinguishing value vs schema errors.

## Residuals / minor observations (non-blocking)
- checker.py's `compare(actual,expected)` walks only the EXPECTED tree: an expected file
  with extra or missing keys would be only partially compared in --expected-file mode.
  strict_verify.py's validate_schema() closes this by enforcing an exact recursive key-set
  match (both directions), and the authoritative default gate is unaffected. No residual
  correctness impact.
- The n=8 blade count 449472 and complement count 0 are corroborated by an independent
  third implementation I ran earlier in this review thread (indep.py, set-based, different
  recursion) and by the original complement.cpp binary; the number is real, not fabricated.
- Novelty and the broader conjecture are explicitly out of scope and not addressed here.

## Conclusion
The compact standalone package (checker.py + strict_verify.py + fixtures) correctly and
independently re-derives and gates the single finite n=8 negative result, and correctly
rejects malformed, wrong-type, and wrong-count inputs with distinguishable exit codes.
This supports the finite case only, as scoped.

final pass: true

**[end verbatim copy 2 of 4]**

---
**[begin verbatim copy 3 of 4]** [local review archive]/criterion/final-input/COMPLETENESS-ADDENDUM.md (sha256 8d2770f577d3e53d12d98731fb09bf4617d14979cd8e7ddbcb46aeddc77dde42 at packaging time)

# COMPLETENESS-ADDENDUM.md — pruning completeness for n=8 (proof, not calibration)

context: fresh independent CRITERION reviewer. This addendum corrects one prose error in
FINAL-INTEGRATION.md (which is left unmodified) and supplies the missing argument. It
establishes exhaustiveness of the pruned DFS in checker.py (and complement.cpp) as a
mathematical induction over increasing-label prefixes for the single finite case n=8
(two copies of K8 sharing exactly one vertex). No solver runs, no novelty claim, no public
action. Scope stays exactly on that one graph.

## Operator critique: justified, accepted
FINAL-INTEGRATION.md asserted that the n=4/5/6 pruned == brute-force table equality "is
the pruning-completeness proof". That is wrong. Brute-force agreement at n=4,5,6 is
CALIBRATION — an empirical spot-check that the implementation realizes its stated rule on
three small, exhaustively checkable instances. It does not by itself transfer to n=8: it
would not exclude, for example, a bound that happens to be exact for n <= 6 but is wrong
for n = 8. The transfer to n=8 must come from a proof about the algorithm, valid for every
n, not from small-n agreement. I therefore distinguish the two below and provide the proof.

## Setup (n=8)
q = n(n-1) = 56, k = n-1 = 7. After translating the hub to 0, every non-hub label is a
distinct nonzero residue, hence lies in {1, ..., 55} = {1, ..., q-1}. A "blade" is a
7-element increasing label set L with all 28 edge sums distinct, where the sums are
Sum(L) = L ∪ { (x_i + x_j) mod q : i < j }  (7 hub edges give the labels; 21 pairs give
the pair sums). A "valid prefix" of length m is an increasing m-tuple T with |Sum(T)|
= m + C(m,2), i.e. all sums present so far are distinct.

## The DFS (checker.py enumerate_pruned, lines 76-101)
Node state: (T, start, occ, lab) = (chosen tuple, next minimum label, bitmask of Sum(T),
bitmask of T). Root call go(1, 0, 0). At a node with need = k - m slots remaining, the
loop runs x in [start, stop) with stop = q - need + 1, and appends x iff
  (A) occ & (1<<x) == 0          (x not already a sum), and
  (B) for every a in T, the pair sum (a+x) mod q is absent from occ and absent from
      {x} ∪ {previously added pair sums} this step (the (occ|add)&pb test).
On append it recurses go(x+1, occ|add, lab|(1<<x)).

## The induction (the actual completeness proof)
Theorem. For n=8 the DFS outputs exactly the set of admissible blades, each once.

Proof. Induct on the prefix length m (0 <= m <= 7), with invariant

  I(m): the DFS's nodes at depth m are exactly the valid prefixes of length m, each once.

Base m=0: the single empty prefix is the root; Sum(empty) = empty, reached once. I(0).

Step m -> m+1. Fix a valid prefix T=(x_1<...<x_m) reached at a node (start, occ, lab) with
start = x_m + 1 (start = 1 if m = 0). A tuple T·x is a valid prefix of length m+1 iff:
  (i) x > x_m  (increasing), which is exactly x >= start;
  (ii) x <= q-1 and there is room for the remaining need-1 strictly larger labels, i.e.
       x + (need-1) <= q-1  <=>  x <= q - need. The loop bound stop = q - need + 1 makes
       the iteration range exactly [start, q-need], so no admissible x is skipped and no
       out-of-range x is tried. This is the tail bound, and it is exact because labels are
       capped at q-1 = 55 (label 0 is the hub and is excluded).
  (iii) x not in Sum(T) (the new hub-edge sum 0+x = x must be distinct from every existing
       sum): enforced by test (A).
  (iv) each new pair sum (a+x) mod q distinct from Sum(T), from x, and from every other new
       pair sum: enforced by test (B).
Conditions (i)-(iv) are exactly and bijectively the appends the loop performs (the code's
two `continue` guards are (iii) and (iv); (i) and (ii) are the loop bounds). Hence the
children of T are exactly the valid length-(m+1) extensions of T, and each appears once
since a length-(m+1) tuple has a unique length-m prefix and a unique appended element.
The recursion passes the correct new state (start -> x+1, occ -> occ|add, lab -> lab|(1<<x)),
completing I(m+1).

By induction I(7) holds: the recorded list is exactly the set of admissible 7-label blades,
each exactly once. QED.

Two facts make the proof carry to n=8 with no dependence on small n:
  1. Monotonicity (pruning soundness): Sum(T) only grows along a branch — a sum that is
     already present can never be removed. So any prefix that already has a collision can
     contribute no valid blade and is safely pruned; pruning never drops a valid blade.
  2. Exact tail bound (no under-enumeration): the cap x <= q-need is the necessary AND
     sufficient condition for a strictly-increasing (need)-completion within {1..q-1}.

## Calibration vs proof — the correction
Calibration (small-n empirical): enumerate_bruteforce(n) enumerates ALL C(q-1,k) increasing
tuples with no pruning and sums_mask() rejects collisions; for n=4,5,6 the pruned output
equals the brute-force output over the full sorted tables. This catches implementation bugs
(off-by-one in the bound, wrong mask, wrong mod) but is evidence, not proof; it does not by
itself establish n=8.

Proof (the induction above): a mathematical argument about the algorithm that is valid
uniformly in n and therefore applies to n=8. This — not the n=4/5/6 agreement — is what
grounds exhaustiveness for n=8.

No hole found: the induction is complete (base, monotone pruning, exact tail bound,
bijection at each step), and it does not rely on any unproven symmetry or small-n fact.

## Remaining prerequisite (unchanged, from verdict.md)
The other half — that a harmonious labelling exists iff there are two blades with
complementary sum-sets and disjoint label-sets (translation of the hub to 0 being a
bijection — an additive shift is invertible on Z_q) is established separately. Together with the enumerator exhaustiveness proved
here, the finite negative result is sound.

## Exact confirmed scope
confirmed_scope: "the single finite graph of two complete graphs K8 sharing exactly one
vertex (15 vertices, 56 edges) admits no harmonious labelling; completeness of the
449472-blade / 0-complementary-pair enumeration is established by the prefix induction
above, with n=4/5/6 brute-force agreement serving only as calibration, not proof."

final pass: true

**[end verbatim copy 3 of 4]**

---
**[begin verbatim copy 4 of 4]** [local review archive]/criterion/final-input/COMPLETENESS-CORRECTION.md (sha256 839ee97cb0ec06fcbe26d9c7a24114c74ac3cc1369e9f2fb08ca7237781b206f at packaging time)

# COMPLETENESS-CORRECTION.md — repaired prefix invariant for the n=8 DFS

context: fresh independent CRITERION reviewer. The operator identified a formal wording
flaw in COMPLETENESS-ADDENDUM.md (left unmodified): its invariant I(m) claimed the DFS
visits "ALL valid (collision-free) prefixes", but the tail bound means that collision-free
prefixes with insufficient room to reach length 7 (e.g. first label 55) are deliberately
never visited and therefore are not DFS nodes. That over-claim is corrected here by
indexing the invariant by prefixes that also have ROOM. All prior files preserved.

## Scope (exact and unchanged)
single finite case: the graph of two complete graphs K8 sharing exactly one vertex
(15 vertices, 56 edges) admits no harmonious labelling.

## Setup (n=8)
q = 56, k = 7. Non-hub labels lie in {1,...,55} (0 is the hub). A prefix is an increasing
tuple T=(x_1<...<x_m), 0<=m<=7. Sum(T) = {x_i} ∪ { (x_i+x_j) mod 56 : i<j }.
- collision-free: |Sum(T)| = m + C(m,2)  (all sums present so far distinct).
- room: T has room to reach length 7 iff 55 - x_m >= 7 - m, equivalently
  x_m <= 48 + m (enough strictly larger labels <= 55 remain for the 7-m open slots).
  For m=0 room is vacuously true. Note x_m <= 48+m already forces x_i <= 48+i for all i<m
  (since x_i <= x_m - (m-i) <= 48+m-(m-i) = 48+i), so the last coordinate alone suffices.

## Repaired invariant
I(m): the DFS nodes at depth m are EXACTLY the collision-free prefixes T of length m that
have room to reach length 7, each visited once.

Base m=0: the empty prefix is collision-free and has room (vacuously); it is the single
root go(1,0,0). I(0).

Step m -> m+1. Fix a reachable node T=(x_1<...<x_m), collision-free with room (x_m <= 48+m;
for m=0 no bound). need = 7-m. The loop runs x over [start, stop) with start = x_m+1 (or 1)
and stop = q - need + 1 = 56 - (7-m) + 1 = 50 + m, i.e. x ranges over [x_m+1, 49+m]. A
child T·x is generated iff it passes the two guards (A: x not already a sum; B: each new
pair sum (a+x) mod 56 absent from Sum(T) and from {x} and from prior new pair sums).
- GUARDS <-> collision-free: (A)+(B) are exactly the condition that Sum(T·x) has no
  collision, i.e. that T·x is collision-free. So the appended children are exactly the
  collision-free length-(m+1) extensions.
- LOOP BOUND <-> room: x <= 49+m = 48+(m+1) is exactly the room condition for a length
  (m+1) prefix. So the bound admits every collision-free extension that still has room and
  admits nothing without room. This is the (exact) tail bound.
Hence the children of T are exactly the collision-free, room-having length-(m+1) prefixes,
each via a unique parent T and unique appended element x. I(m+1). QED.

## Three required demonstrations
1. Every prefix of any admissible full blade meets the bound. Let L=(x_1<...<x_7) be an
   admissible full blade, a 7-subset of {1..55}, so x_7 <= 55. Its length-m prefix has
   x_m <= x_7 - (7-m) <= 55 - (7-m) = 48+m, i.e. it has room. Hence every prefix of L
   satisfies I's domain and L itself is a node at depth 7. So no admissible blade is lost.

2. Every generated leaf is admissible. A leaf is a depth-7 collision-free tuple, because
   each append preserved collision-freedom (guards A, B) and the chain starts from the
   empty prefix. A collision-free length-7 tuple has |Sum(T)| = 7 + C(7,2) = 28, which is
   precisely the blade admissibility condition. So no invalid blade is emitted.

3. Unique parent. Every node (x_1,...,x_m), m>=1, has the unique parent (x_1,...,x_{m-1}),
   and each DFS edge appends exactly one element. Therefore each node, and each blade, is
   generated exactly once: the enumeration is duplicate-free.

## Room vs collision-free completion (explicitly distinguished)
- "Room" is purely positional/structural: whether at least 7-m distinct labels > x_m
  physically exist in {1..55}. It is governed by the tail bound and guarantees the loop
  does not skip any label that could ever appear in a full 7-tuple.
- "Existence of a collision-free completion" is a different and stronger property, which
  the proof neither needs nor asserts. Having room does NOT imply a collision-free
  completion exists (most room-having prefixes are pruned by the guards); conversely the
  completeness argument uses only (a) admissible blades' prefixes always have room, and
  (b) collisions are filtered by the guards, never by the bound. These must not be
  conflated; the corrected invariant separates them by construction.

## Untrusted supplemental evidence (operator's execution, not mine)
The operator reports an unpruned enumeration of all C(55,7) increasing tuples in C++.
I verified only the arithmetic C(55,7) = 202,927,725 (math.comb). The operator's reported
run time (2.24711 s), the resulting count 449,472, and the claim of exact full-table
equality with the pruned DFS (no pruning vs pruning produce identical blade tables at n=8)
are treated as UNTRUSTED SUPPLEMENTAL evidence and are NOT my own execution. If accurate,
that would be a direct no-pruning confirmation of the 449,472 figure and of pruning
exhaustiveness at n=8; but it remains calibration, and the transfer to n=8 continues to
rest, independently, on the repaired induction above.

## Conclusion
The earlier addendum's conclusion (exhaustiveness and soundness of the DFS for n=8) is
correct, but its invariant statement was formally too strong; it is repaired here to
"collision-free prefixes with room to reach length 7". With the invariant fixed, the
induction is sound and complete, and the finite result stands on its own.

final pass: true

