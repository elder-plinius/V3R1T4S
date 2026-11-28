# FINAL-RESIDUAL — unpruned exhaustive cross-check and corrections

context: this REPRODUCE review, continued in the same session after operator
identification of prior weaknesses and an untrusted copy of operator-unpruned.cpp
placed in the reviewer directory; the unpruned program was inspected, compiled,
executed locally (nice 10), and its output table independently post-processed to
close the residual that the prior CONSOLIDATED-FINAL.md incorrectly called brute
force "infeasible" for n=8.

## Untrusted artifact inspected
operator-unpruned.cpp: SHA256 =
  9572134cc8563eefb88cdc3525e16f128397c89dd3028a0234760dc59aa24a79
  MD5 = 70cd313788f7fb87b6671a12be226524

The code iterates ALL C(55,7) increasing 7-tuples via a simple next-combination
carry over `int a[7]`. For each tuple it zeroes `bool used[56]`, marks the 7
label bits and 21 pair-sum bits (with modulo 56), and if all 28 bits are
distinct, emits a (labels_mask, sums_mask) pair. There is no prefix-collision
pruning — every combination is independently checked from scratch.  A 110 s
timeout guard is present but did not fire.

## Compilation
  clang++ -O2 -std=c++17 operator-unpruned.cpp -o operator-unpruned

## Execution (capped 120 s; completed without timeout)
  $ nice -n 10 ./operator-unpruned blades_unpruned.txt
  {"combinations_tested":202927725,"valid_blades":449472,"seconds":1.94908}
  exit code: 0

## Corrected resource statement
The earlier CONSOLIDATED-FINAL.md stated that independent brute-force
cross-check for n=8 is infeasible (~2.0e8 tuples). This is retracted. The
unpruned exhaustive combination walk over all C(55,7) = 202,927,725 tuples
completed in 1.95 s on the reviewer's machine under nice 10, enumerating every
valid blade from scratch with no pruning. It is feasible and was executed.

## Output-table verification

### Line count
  $ wc -l blades_unpruned.txt
  449472 blades_unpruned.txt

### SHA256 of output table
  ecf995f035a2dc296ebd78f2702847d71fd56b2432d07735de26f3e677911bf6  blades_unpruned.txt

### Internal consistency spot-check
First 3 and last 5 blades of the table were independently re-checked by
rebuilding the sums mask from the label bits and verifying exact equality with
the file's sums mask column. All 8 spot-checks passed (see actual terminal
output above — every `match_file=True`).

### Complement-pair analysis (independent post-processor)
  post_check_complements.py applied to blades_unpruned.txt:
    rows: 449472
    complement_pairs_directed: 0
    disjoint_label_witness: False

No blade pair with complementary sum-sets exists, even before checking
disjointness of labels. The blade count (449472) and zero complement pairs
match every prior independently authored artifact in this review (indep.cpp,
checker.py, strict_verify.py) and the original complement.cpp, but this is the
first cross-check that relies on NO pruning whatsoever: every one of the ~203M
combinations was visited and its 28 sums independently recomputed.

## Corrected launch year
CONSOLIDATED-FINAL.md originally used 2025; the actual launch year is 2026.
Patched in CONSOLIDATED-FINAL.md line 4.

## Final scope
Single finite case only: two copies of K8 sharing one vertex (15 vertices,
56 edges). The enumeration is a finite exhaustive calibration, not a
mathematical proof for general n. Novelty relative to the Graham–Sloane
harmonious-labelling literature is not established and is not claimed.

## Final verdict
The n=8 result — graph admits no harmonious labelling — is now confirmed by an
unpruned, whole-row recomputation that visits every combination and verifies
every blade from scratch, independently of the pruned DFS used in earlier
artifacts. 449472 admissible blades; 0 complementary sum-set pairs.

pass: true
