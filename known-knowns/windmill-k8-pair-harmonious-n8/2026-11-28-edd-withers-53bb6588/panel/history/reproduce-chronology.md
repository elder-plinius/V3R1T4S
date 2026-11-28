# reproduce/verdict.md — packaging assembly of verbatim reviewer files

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
**[begin verbatim copy 1 of 6]** [local review archive]/reproduce/verdict.md (sha256 01b4eca66f3e2c02df2aa4b8b34e065aaba028a904955e4cf22eeae9556bb3ea at packaging time)

# Independent adversarial review — REPRODUCE

Fresh independent reviewer (single context). Untrusted inputs read: CLAIM.md, REPRODUCE.md, complement.cpp. No reliance on any prior reviewer output.

## Exact claim under review (scope: ONE finite case)
The graph G = two copies of K8 sharing exactly one vertex (the hub) admits no
harmonious labelling. G has 15 vertices and 56 edges. A harmonious labelling
assigns each vertex a distinct residue mod 56 such that the 56 edge sums
(endpoint-sum mod 56) are all distinct.
Positive control n=4 (two K4 glued at a vertex, 7 vertices, 12 edges) is claimed
to admit a labelling (witness returned). Negative controls n=5, n=6 claimed to admit none.
n is the K-clique size; q = n(n-1) edges.

## Method (independent, not the supplied program)
1. Reduction derived independently, not taken on authority:
   translate all vertex labels by -hub so the shared hub = 0. Each edge sum
   becomes s - 2h (mod 56); a constant shift is a bijection on Z_56, so
   distinctness of sums is preserved (invertibility of 2 is NOT needed — the
   reduction's own remark is correct). Since labels stay injective under
   translation, each non-hub vertex has a distinct nonzero label in {1..55}.
   Each K8 "blade" then has k=n-1=7 nonhub labels; its 28 edges yield sums =
   {7 labels} U {21 unordered pair sums}, all distinct within the blade.
   A complete labelling is exactly two blades with complementary sum-sets (their
   28+28 sums partition Z_56) and disjoint label-sets.
2. Wrote firstprinciples.cpp: builds the full two-Kn graph, checks harmoniousness
   purely from the definition, no hub=0 assumption, and does a FULL brute-force
   search over all injective vertex labellings for n=4.
3. Wrote indep.cpp: independent blade enumerator.
   Method A = brute-force enumeration of ALL C(q-1,k) increasing tuples (no
   pruning) for n<=6; Method B = DFS with only provably-safe pruning (an already
   present sum can never be removed; room must remain for the remaining slots).
   Complement + disjoint-label search over the blade list.
4. verify_witness.cpp: reconstructs and re-checks the n=4 witness.

## Real commands and real outputs

clang++ -O2 -std=c++17 firstprinciples.cpp -o firstprinciples
./firstprinciples 4
  FIRST_WITNESS n=4 labels=[0,1,2,8,5,7,11]
  {"n":4,"checked":3991680,"harmonious":20736}
  => a harmonious labelling EXISTS for n=4 (20736 labellings found by full
     no-reduction brute force over all 3,991,680 injective assignments).

clang++ -O2 -std=c++17 indep.cpp -o indep
./indep 4 -> blade_count_B=120 blade_count_A_bruteforce=120 pairs=1 hits=1
             (witness X={2,3,4} Y={1,9,11})
./indep 5 -> blade_count 1460 = 1460 (A==B), 0 complement pairs
./indep 6 -> blade_count 13608 = 13608 (A==B), 0 complement pairs
./indep 8 -> {"n":8,"blade_count_B":449472,"complement_pairs_directed":0,"disjoint_label_hits":0}

./verify_witness -> edges=12 all_edge_sums_distinct=yes verdict=HARMONIOUS
   (reconstructed hub=0, A={2,3,4}, B={1,9,11}: all 12 sums are {0..11}, distinct)

Supplied program cross-check (run as reference only, not relied upon):
  ./complement 4 -> FOUND blade_count=120 X=[2,3,4] Y=[1,9,11]
  ./complement 5 -> EXHAUSTIVE_NONE 1460
  ./complement 6 -> EXHAUSTIVE_NONE 13608
  ./complement 8 -> EXHAUSTIVE_NONE blade_count=449472 nodes=3854265

## Findings
- Reduction/model is correct. Independently validated: the full n=4 brute force
  (no translation, no blade assumption) finds harmonious labellings, and the
  blade model independently reproduces a witness that verifies from first
  principles. The reduction carries no n-specific assumption, so it transfers to n=8.
- Enumerator correctness is cross-checked: independent DFS (Method B) and
  no-pruning brute force (Method A) agree exactly on n=4,5,6
  (120 / 1460 / 13608), so the DFS pruning introduces no false negatives.
- n=8: my independent enumerator produces exactly 449472 blades and 0
  complementary-sum-set pairs (directed), hence 0 disjoint-label hits. Since any
  harmonious labelling would require a blade pair with complementary sum-sets,
  the graph admits none. This independently matches the supplied program's
  blade_count=449472 and EXHAUSTIVE_NONE.
- Positive/negative controls confirmed independently (n=4 yes; n=5,6 no).

## Objections / limitations
- No independent primary literature was consulted to establish novelty vs. the
  broader Graham--Sloane harmonious-labelling literature; the claim itself flags
  novelty as "unestablished." This review covers only the single finite n=8 case,
  not novelty or the general conjecture.
- "complement_pairs" is a directed count in both programs; as an ordered match it
  is a superset (at least) of what is needed, so 0 is a valid upper-bound argument.
- Both my DFS and the supplied one use the same mathematically forced pruning
  structure; agreement with the no-pruning brute force on n=4,5,6 mitigates but
  cannot fully prove identical pruning on n=8 (n=8 brute force is infeasible,
  ~2.0e8 tuples). The pruning predicates themselves are simple and provably
  completeness-preserving.

## Unresolved conditions
- Novelty/primary-source status not established (out of this role's scope).
- No independent published confirmation of the n=8 negative result sought or found.

## Conclusion
The specific finite claim — two copies of K8 sharing one vertex admit no
harmonious labelling (15 vertices, 56 edges) — is independently reproduced by my
own first-principles implementation and a cross-validated exhaustive search:
449472 blades, zero complementary sum-set pairs. The positive control (n=4) and
negative controls (n=5,6) are also reproduced. The assigned criterion (reproduce
the n=8 result) is established.

pass: true

**[end verbatim copy 1 of 6]**

---
**[begin verbatim copy 2 of 6]** [local review archive]/reproduce/CHECKER-RECEIPT.md (sha256 217efb15ed2bbd5f996e2d1789b9b0bf2981250a79e252908b56429985f25134 at packaging time)

# CHECKER-RECEIPT.md — checker.py actual outputs

Standalone stdlib-only Python reproduction checker (checker.py), authored
independently by the fresh REPRODUCE reviewer from the first-principles definition
(no code copied from complement.cpp). Run: `nice -n 10 python3 checker.py`.

## Command
nice -n 10 python3 checker.py

## Actual output (verbatim)

{"4": {"blades_pruned": 120, "complement_pairs_directed": 48, "has_witness": true, "seconds": 0.0002, "blades_bruteforce": 120, "pruned_equals_bruteforce": true}}
{"5": {"blades_pruned": 1460, "complement_pairs_directed": 0, "has_witness": false, "seconds": 0.0034, "blades_bruteforce": 1460, "pruned_equals_bruteforce": true}}
{"6": {"blades_pruned": 13608, "complement_pairs_directed": 0, "has_witness": false, "seconds": 0.0456, "blades_bruteforce": 13608, "pruned_equals_bruteforce": true}}
{"8": {"blades_pruned": 449472, "complement_pairs_directed": 0, "has_witness": false, "seconds": 12.5122}}
{"A": [1, 2, 8], "B": [5, 7, 11], "reason": "ok", "verified_full_graph": true}
{"correct_expected_accepted": true, "corrupted_expected_rejected": true}
total_seconds 12.753
OVERALL PASS

## What each line establishes
- n=4: 120 admissible blades; pruned DFS exactly equals the no-pruning
  itertools brute force (120 == 120). A witness was found and independently
  verified from first principles (hub=0, blade A {1,2,8}, blade B {5,7,11}:
  all 12 edge sums are distinct, i.e. the full set {0..11}). -> positive control.
- n=5: 1460 blades, pruned == brute force (1460), 0 complementary-sum-set pairs.
  -> negative control.
- n=6: 13608 blades, pruned == brute force (13608), 0 complementary pairs.
  -> negative control.
- n=8: 449472 blades, 0 complementary-sum-set pairs, no witness. Since any
  harmonious labelling would require two blades with complementary sum-sets
  (their 28+28 sums partitioning Z_56) and disjoint non-hub labels, this means
  no harmonious labelling exists. -> reproduces the claim.
- corruption test: the checker ACCEPTS the correct expected result and
  REJECTS a deliberately corrupted expected result (blade count off by one).

## Notes on conventions / non-discrepancies
- "complement_pairs_directed" here counts ALL ordered pairs (a,b) with
  complementary sum-sets, without early termination. This is why n=4 shows 48
  (many complementary pairs share labels; only disjoint-label pairs are actual
  labellings). The C++ programs terminate at the first disjoint-label witness and
  therefore report a truncated count of 1. Both agree on has_witness: true for
  n=4, false for n=5,6,8. The n=4 witness set differs ({1,2,8}/{5,7,11} vs
  {2,3,4}/{1,9,11}) only because multiple harmonious labellings exist; both are
  independently valid.

## Scope / limits
- Single finite case n=8 only. No novelty or prior-literature claim is made, and
  this is not presented as formal verification.
- n=8 uses only the provably completeness-preserving pruned DFS (no-pruning
  C(55,7) enumeration is infeasible at ~2.0e8 tuples); the pruning itself is
  validated exactly against brute force on n=4,5,6.

**[end verbatim copy 2 of 6]**

---
**[begin verbatim copy 3 of 6]** [local review archive]/reproduce/provenance-addendum.md (sha256 ef7b33bfe63e5c8a4a6ad6cd09ac533bb5c84ef92db57a5398c48deccc586077 at packaging time)

# Provenance addendum

context: fresh independent REPRODUCE review session, single reviewer; standalone stdlib-only Python checker (checker.py) authored from first principles and executed locally (nice 10); n=8 result computed as 449472 admissible blades with 0 complementary sum-set pairs; OVERALL PASS under default gate, a valid --expected-file accepted (exit 0), a corrupted n=8 blade count rejected (exit 1), and a forced false control propagating exit code 1.

Fresh, single-context independent REPRODUCE review session (this session), reviewer
acting alone against the untrusted input package in this directory.

Artifacts authored in this session (not modifying any prior reviewer output):
- firstprinciples.cpp  — independent definition-based checker + full n=4 brute force.
- indep.cpp            — independent C++ blade enumerator (pruned DFS + no-pruning
                         brute-force cross-check) and complement search.
- verify_witness.cpp   — first-principles reconstruction check of an n=4 witness.
- checker.py           — standalone stdlib-only Python reproduction checker
                         (this artifact-checker addendum).
- CHECKER-RECEIPT.md   — actual outputs of checker.py.
- this file.

Actual code executed (real shell, no model/published results relied upon):
- clang++ -O2 -std=c++17 firstprinciples.cpp -o firstprinciples && ./firstprinciples 4
    -> 3,991,680 assignments checked, 20736 harmonious labellings (n=4 positive).
- clang++ -O2 -std=c++17 indep.cpp -o indep && ./indep {4,5,6,8}
    -> blade counts 120 / 1460 / 13608 / 449472; n=8 complement-pair count 0.
- clang++ -O2 -std=c++17 verify_witness.cpp -o verify_witness && ./verify_witness
    -> reconstructed n=4 witness HARMONIOUS (12 distinct sums).
- nice -n 10 python3 checker.py
    -> see CHECKER-RECEIPT.md for the full transcript; OVERALL PASS, total 12.75 s.

The earlier verdict.md documents the substantive n=8 reproduction; that decision is
not restated or revised here. This addendum exists solely to provide an inexpensive,
independently authored, standalone (stdlib-only) final artifact checker so the result
can be re-derived from the definition without trusting the C++ implementations.

Novelty relative to the broader Graham--Sloane harmonious-labelling literature remains
unestablished; this work covers only the single finite n=8 case. Nothing here is
claimed as formal verification.

**[end verbatim copy 3 of 6]**

---
**[begin verbatim copy 4 of 6]** [local review archive]/reproduce/CHECKER-FIX-RECEIPT.md (sha256 7dcbba66f0ba25bffc63e9a193a2c856000e2835273cc392aae78e7f1ca6b7c7 at packaging time)

# CHECKER-FIX-RECEIPT.md — gate-repair verification (checker.py)

Operator inspection found six concrete weaknesses in the checker gate. All six were
repaired and exercised with real execution. This receipt records the actual
commands, exit codes and outputs. Earlier CHECKER-RECEIPT.md is preserved unmodified.

## Repairs applied (mapping to the six reported weaknesses)
1. OVERALL gate now requires ALL conditions: per-n blade count and has_witness,
   small-case brute-force equality, the reconstructed n=4 full-graph witness
   verification, AND the corruption rejection. The gate is `compare(actual, expected)`
   over the full canonical object; any mismatched field fails the gate.
2. OVERALL FAIL now returns nonzero via `sys.exit(1)` (previously the script always
   exited 0 because the gate result was only printed).
3. Small-case cross-check now compares the ENTIRE sorted (sum-mask, label-mask)
   tables (`pruned == bf` after sorting both), not just list lengths.
4. The n=8 gate explicitly requires `complement_pairs_directed == 0` (a dedicated
   field in both expected and actual), not merely the absence of a disjoint-label
   witness.
5. Added `--expected-file FILE` (JSON expected object) and `--self-test-failure`.
6. provenance-addendum.md now carries a single-line `context:` field (no local
   session identifiers).

## Command and actual outputs

### (A) default gate
$ nice -n 10 python3 checker.py
... (actual object matches expected on every field) ...
{"mismatches": []}
OVERALL PASS
exit code: 0

Actual object (verbatim, one line):
{"actual": {"4": {"blades": 120, "blades_bruteforce": 120, "has_witness": true, "pruned_equals_bruteforce": true}, "5": {"blades": 1460, "blades_bruteforce": 1460, "has_witness": false, "pruned_equals_bruteforce": true}, "6": {"blades": 13608, "blades_bruteforce": 13608, "has_witness": false, "pruned_equals_bruteforce": true}, "8": {"blades": 449472, "complement_pairs_directed": 0, "has_witness": false}, "corruption_rejected": true, "n4_witness_verified": true}}

### (B) valid expected file accepted
$ nice -n 10 python3 checker.py --expected-file expected-valid.json
{"mismatches": []}
OVERALL PASS
exit code: 0

### (C) corrupted expected file (n=8 blade count changed 449472 -> 449473) rejected
$ nice -n 10 python3 checker.py --expected-file expected-corrupt.json
{"mismatches": ["root.8.blades: got 449472, expected 449473"]}
  MISMATCH: root.8.blades: got 449472, expected 449473
OVERALL FAIL
exit code: 1

### (D) forced false control propagates nonzero exit
$ nice -n 10 python3 checker.py --self-test-failure
SELF-TEST-FAILURE (deliberate control=false): forced n=8 complement_pairs_directed from 0 to 1
{"mismatches": ["root.8.complement_pairs_directed: got 0, expected 1"]}
exit code: 1

## Timing (nice -n 10, well under 120 s each)
n=4 ~0.0005 s, n=5 ~0.01 s, n=6 ~0.22 s, n=8 ~12.5-14 s (enumerates 449472 blades).

## Conclusion of this repair pass
All six operator findings are addressed and verified by actual execution: the gate
requires every listed condition (1,3,4), OVERALL FAIL exits nonzero (2), the
--expected-file mechanism accepts a valid object and rejects a corrupted one with
nonzero exit (5), and a deliberately forced false control propagates exit code 1 (5).
The `context:` line is present in provenance-addendum.md (6).

Not claimed: formal verification or novelty. This covers only the single finite n=8
case and the mechanical soundness of the checker's own gating.

**[end verbatim copy 4 of 6]**

---
**[begin verbatim copy 5 of 6]** [local review archive]/reproduce/schema-addendum.md (sha256 281cdae78297ca7801e95a19dbfdcbceac2155f68a522e9dae64888de1f36eaf at packaging time)

# Schema addendum — limitation found by operator replay

The operator's replay of checker.py confirmed: `compare(actual, {})` accepts an
empty expected object and would report PASS. This is a genuine limitation, not
disputed here.

Root cause: checker.py's `compare(actual, expected)` walks only the keys present in
`expected`. An empty object has no keys to walk, so it produces no mismatches
regardless of what `actual` contains, and the gate passes vacuously. The same class
of issue lets a truncated expected object (fewer fields than the canonical schema)
slip through if it merely omits fields rather than setting wrong values on the kept
ones.

Scope of the limitation: it is a weakness in the gate's validation of the expected
object's completeness, not in the underlying n=8 enumeration (449472 blades,
0 complementary sum-set pairs), which the prior receipts document and which is
unchanged.

Remedy (separate artifact, independently implemented): strict_verify.py closes the
hole by validating, before any value comparison, that the provided object has EXACT
recursive keys AND exact value types against DEFAULT_EXPECTED, including bool-vs-int
strictness (a JSON `1` is an int and will not satisfy a `true` boolean field). Only
after that schema check passes does strict_verify.py run its own recursive
value-equality gate. See STRICT-RECEIPT.md for the exercised exit codes.

This addendum documents the limitation; it does not alter any prior evidence or
verdict.

**[end verbatim copy 5 of 6]**

---
**[begin verbatim copy 6 of 6]** [local review archive]/reproduce/STRICT-RECEIPT.md (sha256 0a35d19a617db020f6a6f2962655f8e69f59d318bfbcbb0ebb9015f2fe58b586 at packaging time)

# STRICT-RECEIPT.md — strict_verify.py integration exercise

context: fresh independent REPRODUCE integration review, single reviewer; strict_verify.py independently implemented and executed locally (nice 10, serial); exact-schema gate accepted a valid object (exit 0), rejected empty {} (exit 2), rejected an omitted control field (exit 2), rejected bool-as-int (exit 2), and rejected a wrong n=8 blade count (exit 1) — no novelty or confirmation claimed, finite-checker integration only.

## Artifact
strict_verify.py — validates the provided expected object against
DEFAULT_EXPECTED (from checker.py) for EXACT recursive keys and EXACT value types
(bool is not int), then computes actual results and runs a strict value-equality
gate. Exit codes: 0 = pass, 1 = value mismatch, 2 = schema rejection.

Fixtures: expected-valid.json (valid), strict-empty.json ({}),
strict-omitted.json (missing `corruption_rejected`), strict-boolint.json
(`n4_witness_verified` = 1, int where bool expected), strict-wrongcount.json
(`8.blades` = 449473).

## Commands and genuine exit statuses

$ nice -n 10 python3 strict_verify.py expected-valid.json
SCHEMA OK expected-valid.json
value mismatches: []
STRICT OVERALL PASS
EXIT=0

$ nice -n 10 python3 strict_verify.py strict-empty.json
SCHEMA REJECT strict-empty.json
   root.4: missing key
   root.5: missing key
   root.6: missing key
   root.8: missing key
   root.corruption_rejected: missing key
   root.n4_witness_verified: missing key
STRICT OVERALL FAIL (schema)
EXIT=2

$ nice -n 10 python3 strict_verify.py strict-omitted.json
SCHEMA REJECT strict-omitted.json
   root.corruption_rejected: missing key
STRICT OVERALL FAIL (schema)
EXIT=2

$ nice -n 10 python3 strict_verify.py strict-boolint.json
SCHEMA REJECT strict-boolint.json
   root.n4_witness_verified: type mismatch got int (1) expected bool
STRICT OVERALL FAIL (schema)
EXIT=2

$ nice -n 10 python3 strict_verify.py strict-wrongcount.json
SCHEMA OK strict-wrongcount.json
value mismatches: ["root.8.blades: got 449472, expected 449473"]
  MISMATCH: root.8.blades: got 449472, expected 449473
STRICT OVERALL FAIL
EXIT=1

## Interpretation
- Empty object and omitted-control cases fail at schema (exit 2) because the exact
  key set must match DEFAULT_EXPECTED — the `compare(actual, {})` hole is closed.
- Bool-as-int fails at schema (exit 2) because type identity is enforced and
  JSON `1` loads as int, not bool.
- Wrong count passes schema (correct keys and types) but fails the value gate
  (exit 1), which is a different, distinguishable failure mode from schema.
- Valid object passes both (exit 0).

## Scope
Finite-checker integration only. No novelty claim, no confirmation of the
underlying n=8 result made here (that result is unchanged and documented in the
prior receipts). Previous artifacts preserved.

